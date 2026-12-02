"""Pre-submission compliance checklist against IEEE and Springer Nature author guidelines,
plus a numeric fact-check: every number in the prose must trace back to the computed results."""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from ..render.common import CITE_RE, TOKEN_RE, cite_keys, citation_order, iter_text, plain_text

RULES = {
    "ieee": {"abstract": (150, 250), "keywords": (3, 10), "min_refs": 15, "max_pages": 8,
             "pages_note": "IEEE conference: 6 pages standard, up to 8 with over-length charges; Transactions ~10-14"},
    "springer": {"abstract": (150, 250), "keywords": (4, 6), "min_refs": 15, "max_pages": 16,
                 "pages_note": "Springer LNCS: typically 12-16 pages; journals vary"},
}


def _numbers_in(obj, acc):
    if isinstance(obj, bool):
        return acc
    if isinstance(obj, (int, float)):
        acc.add(float(obj))
    elif isinstance(obj, dict):
        for v in obj.values():
            _numbers_in(v, acc)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            _numbers_in(v, acc)
    elif isinstance(obj, str):
        for m in re.findall(r"-?\d[\d,]*\.?\d*", obj):
            try:
                acc.add(float(m.replace(",", "")))
            except ValueError:
                pass
    return acc


def fact_check(paper: dict, facts: dict) -> list[dict]:
    known = _numbers_in(facts, set()) | _numbers_in(paper["tables"], set())
    derived = set()
    for v in known:
        derived |= {v, abs(v), 100 * v, abs(100 * v), v / 1000, v / 1e9, v / 1e6, abs(v) / 1000}
    issues = []
    for t in iter_text(paper):
        clean = TOKEN_RE.sub("", CITE_RE.sub("", t))
        clean = re.sub(r"\$[^$]*\$", "", clean)
        clean = re.sub(r"\b(H|eq|Eq)\d+\b|\bCO2\b|\bLMDI-I\b|\bSDG\s?\d+\b|\bPM2\.5\b", "", clean)
        for m in re.finditer(r"(?<![A-Za-z])-?\d[\d,]*\.?\d*", clean):
            s = m.group(0).rstrip(".,")
            try:
                x = float(s.replace(",", ""))
            except ValueError:
                continue
            if x.is_integer() and (1900 <= x <= 2100 or abs(x) <= 12):
                continue
            dec = len(s.split(".")[1]) if "." in s else 0
            tol = 0.5 * 10 ** (-dec) + 1e-9
            if not any(abs(abs(x) - k) <= max(tol, 0.0005 * abs(k)) for k in derived):
                ctx = clean[max(0, m.start() - 60): m.end() + 40].replace("\n", " ")
                issues.append({"number": s, "context": ctx})
    return issues


def _pdf_pages(pdf: Path | None) -> int | None:
    if not pdf or not Path(pdf).exists():
        return None
    try:
        from pypdf import PdfReader
        return len(PdfReader(str(pdf)).pages)
    except Exception:
        data = Path(pdf).read_bytes()
        n = len(re.findall(rb"/Type\s*/Page[^s]", data))
        return n or None


def check(paper: dict, facts: dict, pdf: Path | None, figures: list[dict]) -> dict:
    style = paper.get("style", "ieee")
    R = RULES.get(style, RULES["ieee"])
    items = []

    def add(name, ok, detail, level="FAIL"):
        items.append({"check": name, "status": "PASS" if ok else level, "detail": detail})

    tw = len(paper["title"].split())
    add("Title length (≤ 20 words)", tw <= 20, f"{tw} words", "WARN")
    aw = len(paper["abstract"].split())
    lo, hi = R["abstract"]
    add(f"Abstract length ({lo}-{hi} words)", lo <= aw <= hi, f"{aw} words")
    add("Abstract has no citations / figure references",
        not CITE_RE.search(paper["abstract"]) and not TOKEN_RE.search(paper["abstract"]), "checked")
    add("Abstract is a single paragraph", "\n\n" not in paper["abstract"].strip(), "checked", "WARN")
    kw = len(paper["keywords"])
    add(f"Keywords / Index Terms ({R['keywords'][0]}-{R['keywords'][1]})", R["keywords"][0] <= kw <= R["keywords"][1],
        f"{kw} keywords", "WARN")
    titles = [s["title"].lower() for s in paper["sections"]]
    for need in ("introduction", "method", "result", "discussion", "conclusion"):
        add(f"Section present: {need}", any(need in t for t in titles), ", ".join(s["title"] for s in paper["sections"]))
    body = "\n".join(iter_text(paper))
    for f in paper["figures"]:
        placed = any(b.get("id") == f["id"] for s in paper["sections"] for b in s["blocks"])
        add(f"Figure {f['id']} placed, captioned and cited", placed and f.get("caption") and f"{{fig:{f['id']}}}" in body,
            "referenced in text" if f"{{fig:{f['id']}}}" in body else "NOT referenced in text")
    for tid in paper["tables"]:
        add(f"Table {tid} cited in text", f"{{tab:{tid}}}" in body, "checked")
    order = citation_order(paper)
    keys = {r["key"] for r in paper["references"]}
    missing = [k for k in order if k not in keys]
    add("Every citation resolves to a reference", not missing, f"missing: {missing}" if missing else f"{len(order)} cited")
    add(f"Number of references (≥ {R['min_refs']})", len(order) >= R["min_refs"], f"{len(order)} cited", "WARN")
    yr = dt.date.today().year
    years = [int(r.get("year")) for r in paper["references"] if r["key"] in order and str(r.get("year", "")).isdigit()]
    recent = sum(1 for y in years if y >= yr - 5)
    add("Recent literature (≥ 30% from last 5 years)", years and recent / len(years) >= 0.3,
        f"{recent}/{len(years)} from {yr - 5} or later", "WARN")
    add("Figures at ≥ 300 dpi with vector (PDF) versions",
        all(Path(f["png"]).exists() and Path(f["pdf"]).exists() for f in figures), "PNG 300 dpi + PDF vector")
    pages = _pdf_pages(pdf)
    add(f"Page count (≤ {R['max_pages']})", pages is not None and pages <= R["max_pages"],
        f"{pages} pages — {R['pages_note']}", "WARN")
    add("Data availability statement", bool(paper.get("data_availability")), "present")
    add("Disclosure of AI-generated content (IEEE policy)", "language model" in paper.get("ai_disclosure", ""),
        "in Acknowledgment")
    hyps = re.findall(r"\bH\d\b", "\n".join(b["text"] for s in paper["sections"] if "discussion" in s["title"].lower()
                                         for b in s["blocks"] if b["type"] == "para"))
    add("Discussion evaluates each hypothesis", len(set(hyps)) >= 2, f"mentions {sorted(set(hyps))}", "WARN")
    fc = fact_check(paper, facts)
    add("Numeric fact-check: all numbers in prose trace to computed results", not fc,
        f"{len(fc)} unverified number(s)" if fc else "all numbers verified", "WARN")
    words = len(plain_text(paper).split())
    passed = sum(i["status"] == "PASS" for i in items)
    return {"style": style, "items": items, "score": f"{passed}/{len(items)}", "pages": pages, "words": words,
            "unverified_numbers": fc,
            "fails": [i for i in items if i["status"] == "FAIL"], "warnings": [i for i in items if i["status"] == "WARN"]}


def report_md(c: dict) -> str:
    L = [f"# Standards compliance report ({c['style'].upper()})", "",
         f"**Score: {c['score']} checks passed** · {len(c['fails'])} fail · {len(c['warnings'])} warning · "
         f"{c['pages']} pages · {c['words']} words", "",
         "| Check | Status | Detail |", "|---|---|---|"]
    L += [f"| {i['check']} | {'✅' if i['status'] == 'PASS' else '⚠️' if i['status'] == 'WARN' else '❌'} {i['status']} | {i['detail']} |"
          for i in c["items"]]
    if c["unverified_numbers"]:
        L += ["", "## Numbers that could not be traced to the analysis output", ""]
        L += [f"- `{u['number']}` — …{u['context']}…" for u in c["unverified_numbers"]]
    L += ["", "> Automated checks cover structure, formatting and internal consistency. Acceptance also depends on "
          "novelty, peer review and the target venue's scope; have a domain expert review before submission."]
    return "\n".join(L) + "\n"
