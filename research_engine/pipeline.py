"""End-to-end research pipeline with resumable stages."""
from __future__ import annotations

import datetime as dt
import json
import logging
from pathlib import Path

import pandas as pd

from . import analysis, figures, storage, writer
from .config import secret
from .llm import ManualLLM, get_llm
from .planner import make_plan
from .quality import similarity, standards
from .render import docx_writer, latex
from .render.common import plain_text
from .sources import fetch_all
from .sources.literature import gather, to_bibtex

log = logging.getLogger("research_engine")


def _attach_log(run: Path):
    h = logging.FileHandler(run / "logs" / "run.log", encoding="utf-8")
    h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    logging.getLogger().addHandler(h)
    return h


def run_research(cfg: dict, topic: str | None = None, auto: bool = False, run: Path | None = None) -> Path:
    root = Path(cfg["output_root"])
    root.mkdir(parents=True, exist_ok=True)
    if run is None:
        plan = make_plan(topic, get_llm(cfg), auto=auto, done_slugs=storage.done_slugs(root))
        run = storage.new_run_dir(root, plan)
        storage.write_json(run / "plan.json", plan)
        storage.update_manifest(run, slug=plan["slug"], domain=plan["domain"], title=plan["title"],
                                created=dt.datetime.now().isoformat(timespec="seconds"), status="running",
                                topic_input=topic, style=cfg["paper"]["style"],
                                llm_provider=cfg["llm"]["provider"])
    else:
        run = Path(run)
        plan = storage.read_json(run / "plan.json")
        m = storage.read_json(run / "manifest.json", {}) or {}
        if not cfg.get("_provider_overridden") and m.get("llm_provider"):
            cfg["llm"]["provider"] = m["llm_provider"]  # resume with the provider the run started with
        cfg["paper"]["style"] = m.get("style", cfg["paper"]["style"]) if not cfg.get("_style_overridden") else cfg["paper"]["style"]
    handler = _attach_log(run)
    try:
        return _stages(cfg, plan, run, root)
    finally:
        logging.getLogger().removeHandler(handler)


def _stages(cfg, plan, run, root) -> Path:
    llm = get_llm(cfg, run)
    log.info("Study: %s", plan["title"])
    # 1 data -----------------------------------------------------------------
    prov_path = run / "data" / "sources.json"
    raw = list((run / "data" / "raw").glob("*.csv"))
    if prov_path.exists() and raw:
        long = pd.concat([pd.read_csv(f) for f in raw], ignore_index=True)
        provenance = storage.read_json(prov_path)
        log.info("Resumed with %d cached raw files", len(raw))
    else:
        long, provenance = fetch_all(plan, run, cfg)
        storage.write_json(prov_path, provenance)
    # 2 literature -----------------------------------------------------------
    lit_path = run / "literature" / "references.json"
    refs = storage.read_json(lit_path)
    if refs is None:
        refs = gather(plan, cfg["paper"]["max_references"], secret(cfg, "semantic_scholar"))
        storage.write_json(lit_path, refs)
        (run / "literature" / "references.bib").write_text(to_bibtex(refs), encoding="utf-8")
        with open(run / "literature" / "corpus.jsonl", "w", encoding="utf-8") as f:
            for r in refs:
                f.write(json.dumps({"key": r["key"], "title": r["title"], "abstract": r.get("abstract", ""),
                                    "via": r.get("via")}, ensure_ascii=False) + "\n")
    log.info("References: %d (%d curated)", len(refs), sum(1 for r in refs if r.get("seed")))
    # 3 analysis + figures ---------------------------------------------------
    res, panel, names = analysis.run_all(long, plan, run, cfg["paper"]["forecast_horizon"])
    storage.write_json(run / "analysis" / "results.json", res)
    figs = figures.make_all(panel, res, plan, run)
    log.info("Figures: %d", len(figs))
    # 4 writing --------------------------------------------------------------
    paper = writer.write_paper(plan, res, provenance, refs, figs, cfg, llm)
    if paper["pending_manual"]:
        storage.update_manifest(run, status="awaiting_manual_answers")
        storage.rebuild_index(root)
        pending = sorted((run / "llm" / "manual").glob("*.prompt.md"))
        print(f"\nManual mode: {len(pending)} prompt(s) are in {run / 'llm' / 'manual'}\n"
              "Paste each *.prompt.md into a free AI chat (ChatGPT, Claude, Gemini), save the reply into the\n"
              f"matching *.answer.md file, then run:\n    research resume \"{run}\"\n")
        return run
    storage.write_json(run / "paper" / "paper.json", {k: v for k, v in paper.items() if k != "references"})
    # 5 rendering ------------------------------------------------------------
    tex = latex.render(paper, run)
    docx = docx_writer.render(paper, run)
    pdf = tex["pdf"] or docx_writer.docx_to_pdf(docx)
    text = plain_text(paper)
    (run / "paper" / "paper_text.txt").write_text(text, encoding="utf-8")
    # 6 quality --------------------------------------------------------------
    sim = similarity.check(text, similarity.build_corpus(refs, root, run))
    (run / "quality" / "similarity_report.md").write_text(similarity.report_md(sim), encoding="utf-8")
    storage.write_json(run / "quality" / "similarity.json", sim)
    facts = writer.build_facts(plan, res, provenance)
    comp = standards.check(paper, facts, pdf, figs)
    (run / "quality" / "compliance_report.md").write_text(standards.report_md(comp), encoding="utf-8")
    storage.write_json(run / "quality" / "compliance.json", comp)
    # 7 bookkeeping ----------------------------------------------------------
    m = storage.update_manifest(run, status="complete", pdf=bool(pdf), llm=llm.name,
                                similarity_index=sim["similarity_index_pct"], similarity_verdict=sim["verdict"],
                                compliance_score=comp["score"], pages=comp["pages"], words=comp["words"],
                                headline=_headline(res))
    (run / "README.md").write_text(_readme(plan, m, sim, comp, figs), encoding="utf-8")
    storage.rebuild_index(root)
    log.info("Done: %s", run)
    return run


def _headline(res) -> dict:
    out = {}
    if res.get("forecast"):
        out["forecast_end"] = res["forecast"]["horizon_end"]
    if res.get("goal_gap"):
        out["goals"] = [{k: g[k] for k in ("goal_year", "reduction_achieved_pct", "projected_reduction_pct", "on_track")}
                        for g in res["goal_gap"]["goals"]]
    return out


def _readme(plan, m, sim, comp, figs) -> str:
    L = [f"# {plan['title']}", "", f"*Domain:* {plan['domain']} · *Created:* {m.get('created', '')[:10]} · "
         f"*Writer:* {m.get('llm')} · *Status:* {m['status']}", "", "## Research question", "", plan["question"], "",
         "## Files", "", "- `paper/paper.pdf`: the paper (PDF)", "- `paper/paper.docx`: editable Word version",
         "- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)",
         "- `figures/`: all figures (PNG 300 dpi + vector PDF)", "- `analysis/results.json`, `analysis/tables/`: every number",
         "- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance",
         "- `literature/`: references (BibTeX) and abstracts corpus",
         "- `quality/similarity_report.md`, `quality/compliance_report.md`: checks", "",
         "## Quality", "", f"- Similarity index: **{sim['similarity_index_pct']}%** ({sim['verdict']})",
         f"- Standards checklist: **{comp['score']}** passed, {comp['pages']} pages", "", "## Figures", ""]
    L += [f"![{f['id']}](figures/{Path(f['png']).name})" for f in figs]
    return "\n".join(L) + "\n"
