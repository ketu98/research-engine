"""Structured, topic-wise storage of every research run, plus a browsable index.

research/
  INDEX.md                 <- all studies grouped by domain (auto-generated)
  catalog.json             <- machine-readable index
  <domain>/<topic-slug>/<YYYY-MM-DD>_<run-id>/
      README.md            <- summary + links
      manifest.json        <- metadata, status, key results
      plan.json
      data/raw/            <- data exactly as downloaded (filtered to the study)
      data/processed/      <- tidy panel used for analysis
      data/sources.json    <- provenance: URL, retrieval time, licence
      literature/          <- references.bib, corpus.jsonl (titles+abstracts)
      analysis/            <- results.json, tables/*.csv|.tex
      figures/             <- *.png (300 dpi) + *.pdf (vector)
      paper/               <- main.tex, paper.pdf, paper.docx
      quality/             <- similarity_report.md, compliance_report.md
      llm/                 <- prompts and replies (audit trail)
      logs/run.log
"""
from __future__ import annotations

import datetime as dt
import json
import uuid
from pathlib import Path

SUBDIRS = ["data/raw", "data/processed", "literature", "analysis/tables", "figures", "paper",
           "quality", "llm", "logs"]


def new_run_dir(root: Path, plan: dict) -> Path:
    stamp = dt.date.today().isoformat()
    run = Path(root) / plan["domain"] / plan["slug"] / f"{stamp}_{uuid.uuid4().hex[:6]}"
    for s in SUBDIRS:
        (run / s).mkdir(parents=True, exist_ok=True)
    return run


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=str, ensure_ascii=False), encoding="utf-8")


def read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def update_manifest(run: Path, **fields) -> dict:
    m = read_json(run / "manifest.json", {}) or {}
    m.update(fields)
    m["updated"] = dt.datetime.now().isoformat(timespec="seconds")
    write_json(run / "manifest.json", m)
    return m


def all_runs(root: Path) -> list[dict]:
    runs = []
    for mf in sorted(Path(root).glob("*/*/*/manifest.json")):
        m = read_json(mf, {}) or {}
        m["_path"] = mf.parent.relative_to(root).as_posix()
        runs.append(m)
    return runs


def last_run_dates(root: Path) -> dict:
    out = {}
    for r in all_runs(root):
        if r.get("status") == "complete":
            out[r.get("slug")] = max(out.get(r.get("slug"), ""), r.get("created", ""))
    return out


def done_titles(root: Path) -> list[str]:
    return sorted({r.get("title") for r in all_runs(root) if r.get("status") == "complete" and r.get("title")})


def done_slugs(root: Path) -> set[str]:
    return {r.get("slug") for r in all_runs(root) if r.get("status") == "complete"}  # set, supports |


def rebuild_index(root: Path) -> Path:
    root = Path(root)
    runs = all_runs(root)
    write_json(root / "catalog.json", runs)
    lines = ["# Research index", "",
             "Every study produced by research-engine, grouped by domain. Regenerated after each run.", ""]
    by_domain: dict[str, list[dict]] = {}
    for r in runs:
        by_domain.setdefault(r.get("domain", "general"), []).append(r)
    for domain in sorted(by_domain):
        lines += [f"## {domain.replace('-', ' ').title()}", "",
                  "| Date | Title | Status | Similarity | Standards | Files |", "|---|---|---|---|---|---|"]
        for r in sorted(by_domain[domain], key=lambda x: x.get("created", ""), reverse=True):
            p = r["_path"]
            sim = r.get("similarity_index")
            sim_s = f"{sim:.1f}%" if isinstance(sim, (int, float)) else "-"
            files = f"[PDF]({p}/paper/paper.pdf) · [Word]({p}/paper/paper.docx) · [folder]({p})"
            lines.append(f"| {r.get('created', '')[:10]} | {r.get('title', r.get('slug'))} | {r.get('status', '?')} "
                         f"| {sim_s} | {r.get('compliance_score', '-')} | {files} |")
        lines.append("")
    (root / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    return root / "INDEX.md"
