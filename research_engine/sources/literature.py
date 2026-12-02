"""Literature search: OpenAlex, arXiv, Semantic Scholar -> deduplicated, ranked references + BibTeX."""
from __future__ import annotations

import json
import logging
import re
import xml.etree.ElementTree as ET

from . import http_get

log = logging.getLogger(__name__)


def _key(authors: list[str], year, title: str) -> str:
    last = re.sub(r"[^a-z]", "", (authors[0].split()[-1] if authors else "anon").lower()) or "anon"
    word = next((w for w in re.findall(r"[a-z]+", title.lower()) if len(w) > 3), "work")
    return f"{last}{year or 'nd'}{word}"


def _norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def search_openalex(query: str, n: int = 15) -> list[dict]:
    js = json.loads(http_get("https://api.openalex.org/works",
                             {"search": query, "per-page": n, "filter": "has_abstract:true",
                              "mailto": "research-engine@users.noreply.github.com"}))
    out = []
    for w in js.get("results", []):
        inv = w.get("abstract_inverted_index") or {}
        pos = sorted((p, word) for word, ps in inv.items() for p in ps)
        authors = [a["author"]["display_name"] for a in w.get("authorships", [])[:6]]
        src = ((w.get("primary_location") or {}).get("source") or {})
        out.append({"title": w.get("title") or "", "authors": authors, "year": w.get("publication_year"),
                    "venue": src.get("display_name", ""), "doi": (w.get("doi") or "").replace("https://doi.org/", ""),
                    "url": w.get("doi") or w.get("id"), "abstract": " ".join(x for _, x in pos),
                    "cited_by": w.get("cited_by_count", 0), "type": "article", "via": "OpenAlex"})
    return out


def search_arxiv(query: str, n: int = 8) -> list[dict]:
    xml = http_get("https://export.arxiv.org/api/query",
                   {"search_query": f"all:{query}", "max_results": n, "sortBy": "relevance"})
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for e in ET.fromstring(xml).findall("a:entry", ns):
        out.append({"title": " ".join(e.findtext("a:title", "", ns).split()),
                    "authors": [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)][:6],
                    "year": int(e.findtext("a:published", "0000", ns)[:4]), "venue": "arXiv preprint",
                    "doi": "", "url": e.findtext("a:id", "", ns),
                    "abstract": " ".join(e.findtext("a:summary", "", ns).split()),
                    "cited_by": 0, "type": "misc", "via": "arXiv"})
    return out


def search_semantic_scholar(query: str, n: int = 10, api_key: str | None = None) -> list[dict]:
    js = json.loads(http_get("https://api.semanticscholar.org/graph/v1/paper/search",
                             {"query": query, "limit": n,
                              "fields": "title,authors,year,venue,externalIds,abstract,citationCount,url"},
                             headers={"x-api-key": api_key} if api_key else None))
    out = []
    for p in js.get("data", []):
        out.append({"title": p.get("title") or "", "authors": [a["name"] for a in p.get("authors", [])][:6],
                    "year": p.get("year"), "venue": p.get("venue") or "",
                    "doi": (p.get("externalIds") or {}).get("DOI", ""), "url": p.get("url"),
                    "abstract": p.get("abstract") or "", "cited_by": p.get("citationCount") or 0,
                    "type": "article", "via": "Semantic Scholar"})
    return out


def gather(plan: dict, max_refs: int = 25, s2_key: str | None = None) -> list[dict]:
    """Seed references first (curated, verified), then live search results ranked by citations."""
    refs: list[dict] = []
    for s in plan.get("seed_references", []):
        refs.append({"key": s["key"], "seed": True, "bib": s, "title": s["title"], "abstract": s.get("abstract", ""),
                     "year": s.get("year"), "authors": s.get("author", "").split(" and "), "via": "curated"})
    found: list[dict] = []
    for q in plan.get("literature_queries", []):
        for fn in (search_openalex, search_semantic_scholar, search_arxiv):
            try:
                found += fn(q, api_key=s2_key) if fn is search_semantic_scholar else fn(q)
            except Exception as e:
                log.warning("%s unavailable for '%s' (%s)", fn.__name__.replace("search_", ""), q, type(e).__name__)
    seen = {_norm_title(r["title"]) for r in refs}
    found.sort(key=lambda r: (-(r.get("cited_by") or 0), -(r.get("year") or 0)))
    for r in found:
        nt = _norm_title(r["title"])
        if not nt or nt in seen or not r["authors"]:
            continue
        seen.add(nt)
        r["key"] = _key(r["authors"], r["year"], r["title"])
        while any(x["key"] == r["key"] for x in refs):
            r["key"] += "b"
        refs.append(r)
        if len(refs) >= max_refs:
            break
    return refs


def _esc(s: str) -> str:
    return (str(s).replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#"))


def ref_link(r: dict) -> str | None:
    """Best resolvable link for a reference: DOI first, then URL."""
    b = r.get("bib") if r.get("seed") else r
    doi = (b.get("doi") or "").strip()
    if doi:
        return "https://doi.org/" + doi
    url = (b.get("url") or "").strip()
    return url or None


def to_bibtex(refs: list[dict]) -> str:
    entries = []
    for r in refs:
        link = ref_link(r)
        if r.get("seed"):
            b = dict(r["bib"])
            typ, key = b.pop("type"), b.pop("key")
            b.pop("abstract", None)
            b.pop("url", None)
            if link:
                b["note"] = f"\\url{{{link}}}"
        else:
            typ, key = r.get("type", "article"), r["key"]
            b = {"author": " and ".join(r["authors"]), "title": r["title"], "year": str(r.get("year") or "")}
            if typ == "article":
                b["journal"] = r.get("venue") or "n.p."
            else:
                b["howpublished"] = r.get("venue") or ""
            if r.get("doi"):
                b["doi"] = r["doi"]
            if link:
                b["note"] = f"\\url{{{link}}}"
        def val(k, v):
            if k == "note" or k == "author":
                return v
            v = _esc(v) if "\\" not in v else v
            return "{" + v + "}" if k == "title" else v  # protect title capitalisation (CO2, GDP, India)
        fields = ",\n".join(f"  {k} = {{{val(k, v)}}}" for k, v in b.items() if v)
        entries.append(f"@{typ}{{{key},\n{fields}\n}}")
    return "\n\n".join(entries) + "\n"


def format_reference(r: dict) -> str:
    """IEEE-style plain-text reference (used in the Word document)."""
    b = r["bib"] if r.get("seed") else {
        "author": " and ".join(r["authors"]), "title": r["title"], "journal": r.get("venue", ""),
        "year": r.get("year", ""), "doi": r.get("doi", "")}
    authors = [a.strip().strip("{}") for a in b.get("author", "").split(" and ") if a.strip()]

    def short(a):
        if "," in a:
            last, first = [x.strip() for x in a.split(",", 1)]
        else:
            parts = a.split()
            last, first = parts[-1], " ".join(parts[:-1])
        initials = " ".join(p[0] + "." for p in re.split(r"[\s\-]+", first) if p and p[0].isalpha())
        return f"{initials} {last}".strip() if last.lower() != "others" else "et al."
    names = [short(a) for a in authors]
    if len(names) > 3 or (names and names[-1] == "et al."):
        names = [names[0], "et al."]
    auth = ", ".join(names[:-1]) + (" and " if len(names) > 1 and names[-1] != "et al." else ", " if len(names) > 1 else "") + names[-1] if names else ""
    auth = auth.replace(", et al.", " et al.")
    title = re.sub(r"[{}\\']", "", b.get("title", ""))
    venue = b.get("journal") or b.get("publisher") or b.get("howpublished") or ""
    parts = [f"{auth}, “{title},”" if auth else f"“{title},”", f"{venue}," if venue else ""]
    if b.get("volume"):
        parts.append(f"vol. {b['volume']},")
    if b.get("number"):
        parts.append(f"no. {b['number']},")
    if b.get("pages"):
        parts.append(f"pp. {b['pages'].replace('--', '–')},")
    parts.append(f"{b.get('year', '')}.")
    return " ".join(p for p in parts if p).replace(",.", ".")
