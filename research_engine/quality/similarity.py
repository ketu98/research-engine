"""Plagiarism / similarity check, modelled on the "similarity index" editors see in iThenticate (Crossref
Similarity Check), but limited to the corpus this engine can see:
  * abstracts and titles of every retrieved reference (OpenAlex / Semantic Scholar / arXiv),
  * every earlier paper produced by this engine (self-plagiarism / text recycling),
  * optional extra .txt/.md files you drop into research/_corpus/.
Methods: 8-word shingle overlap (verbatim copying) and TF-IDF sentence cosine (close paraphrase).
It is a screening tool, not a substitute for the publisher's own check."""
from __future__ import annotations

import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

N = 8
SENT_THRESHOLD = 0.80


def _words(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def _shingles(words, n=N):
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def _sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if len(s.split()) >= 8]


def build_corpus(refs: list[dict], root: Path, exclude: Path) -> list[dict]:
    docs = [{"name": f"ref:{r['key']} — {r['title'][:80]}", "text": f"{r['title']}. {r.get('abstract', '')}"}
            for r in refs if r.get("title")]
    for txt in Path(root).glob("*/*/*/paper/paper_text.txt"):
        if exclude in txt.parents:
            continue
        docs.append({"name": f"own-paper:{txt.parent.parent.relative_to(root).as_posix()}",
                     "text": txt.read_text(encoding="utf-8")})
    for f in list(Path(root, "_corpus").glob("*.txt")) + list(Path(root, "_corpus").glob("*.md")):
        docs.append({"name": f"corpus:{f.name}", "text": f.read_text(encoding="utf-8", errors="ignore")})
    return docs


def check(paper_text: str, corpus: list[dict]) -> dict:
    pw = _words(paper_text)
    p_sh = [" ".join(pw[i:i + N]) for i in range(len(pw) - N + 1)]
    matched_pos = set()
    per_source = []
    for d in corpus:
        dsh = _shingles(_words(d["text"]))
        if not dsh:
            continue
        hits = [i for i, s in enumerate(p_sh) if s in dsh]
        cover = set()
        for i in hits:
            cover.update(range(i, i + N))
        if cover:
            per_source.append({"source": d["name"], "matched_words": len(cover),
                               "pct": round(100 * len(cover) / max(1, len(pw)), 2)})
            matched_pos |= cover
    per_source.sort(key=lambda x: -x["matched_words"])
    # close paraphrase at sentence level
    sents = _sentences(paper_text)
    corp_sents = [(d["name"], s) for d in corpus for s in _sentences(d["text"])]
    flagged = []
    if sents and corp_sents:
        vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english").fit([s for s in sents] + [s for _, s in corp_sents])
        sim = cosine_similarity(vec.transform(sents), vec.transform([s for _, s in corp_sents]))
        for i, row in enumerate(sim):
            j = row.argmax()
            if row[j] >= SENT_THRESHOLD:
                flagged.append({"sentence": sents[i], "source": corp_sents[j][0], "match": corp_sents[j][1],
                                "cosine": round(float(row[j]), 3)})
    index = round(100 * len(matched_pos) / max(1, len(pw)), 2)
    top = per_source[0]["pct"] if per_source else 0.0
    verdict = "PASS" if index < 15 and top < 5 and len(flagged) <= 2 else ("REVIEW" if index < 25 else "FAIL")
    return {"similarity_index_pct": index, "largest_single_source_pct": top, "words_checked": len(pw),
            "sources_checked": len(corpus), "per_source": per_source[:15], "paraphrase_flags": flagged,
            "verdict": verdict,
            "thresholds": "PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences "
                          "(common editorial screening levels; each journal sets its own)."}


def report_md(r: dict) -> str:
    L = ["# Similarity (plagiarism) report", "",
         f"**Verdict: {r['verdict']}** — similarity index **{r['similarity_index_pct']}%**, "
         f"largest single source {r['largest_single_source_pct']}%, {len(r['paraphrase_flags'])} close-paraphrase flag(s).",
         "", f"Words checked: {r['words_checked']} · Sources compared: {r['sources_checked']}", "",
         f"Thresholds: {r['thresholds']}", "",
         "> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in "
         "`research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; "
         "run that before submission.", ""]
    if r["per_source"]:
        L += ["## Verbatim overlap by source (8-word shingles)", "", "| Source | Matched words | % of paper |", "|---|---|---|"]
        L += [f"| {s['source']} | {s['matched_words']} | {s['pct']} |" for s in r["per_source"]]
        L.append("")
    if r["paraphrase_flags"]:
        L += ["## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)", ""]
        for f in r["paraphrase_flags"]:
            L += [f"- **Paper:** {f['sentence']}", f"  - **{f['source']}** ({f['cosine']}): {f['match']}"]
    return "\n".join(L) + "\n"
