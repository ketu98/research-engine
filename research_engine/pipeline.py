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


class InsufficientData(Exception):
    pass


def run_research(cfg: dict, topic: str | None = None, auto: bool = False, run: Path | None = None) -> Path:
    if cfg["llm"].get("require_real") and run is None:
        probe = get_llm(cfg)
        if probe.is_template or probe.name == "manual":
            raise SystemExit(
                "No AI model is reachable, and this configuration requires one (llm.require_real), so no paper is "
                "published. Add a free GEMINI_API_KEY or GROQ_API_KEY repository secret (Settings -> Secrets and "
                "variables -> Actions), or run locally with Ollama.")
    skipped = []
    for attempt in range(4 if (auto or not topic) and run is None else 1):
        try:
            return _run_once(cfg, topic, auto, run, skip=set(skipped))
        except InsufficientData as e:
            skipped.append(str(e))
            log.warning("Skipping topic '%s': its data could not be downloaded or is too short", e)
            if not (auto or not topic) or run is not None:
                raise SystemExit(f"Could not get enough data for '{e}' (source down or series too short). "
                                 f"Try again later or choose another topic.")
    raise SystemExit("No catalog topic had enough data in this run.")


def _run_once(cfg, topic, auto, run, skip) -> Path:
    root = Path(cfg["output_root"])
    root.mkdir(parents=True, exist_ok=True)
    if run is None:
        plan = make_plan(topic, get_llm(cfg), auto=auto, done_slugs=storage.done_slugs(root) | skip,
                         done_titles=storage.done_titles(root), last_run=storage.last_run_dates(root))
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
        from .sources import NoData
        try:
            long, provenance = fetch_all(plan, run, cfg)
        except NoData:
            import shutil
            shutil.rmtree(run, ignore_errors=True)
            raise InsufficientData(plan["slug"])
        storage.write_json(prov_path, provenance)
    tgt = next(i["id"] for i in plan["indicators"] if i.get("role") == "target")
    n_obs = int(((long["indicator"] == tgt) & (long["iso3"] == plan["focus_country"])).sum())
    min_obs = int(cfg.get("paper", {}).get("min_target_years", 15))
    if n_obs < min_obs:
        storage.update_manifest(run, status="skipped_insufficient_data", target_years=n_obs)
        storage.rebuild_index(root)
        import shutil
        shutil.rmtree(run, ignore_errors=True)  # do not keep an empty study
        raise InsufficientData(plan["slug"])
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
    analysis.attach_previous(res, previous_study(root, plan, run))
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
    failed = paper.get("template_sections", [])
    if cfg["llm"].get("require_real") and len(failed) >= 2:
        storage.update_manifest(run, status="failed_llm", llm_failed_calls=failed)
        raise SystemExit(f"The AI model failed for {len(failed)} sections ({', '.join(failed)}); not publishing a "
                         f"paper with template text. Check the provider keys and rate limits.")
    facts_for_check = writer.build_facts(plan, res, provenance)
    removed_claims = standards.remove_unverified(paper, facts_for_check)
    if removed_claims:
        log.warning("Removed %d sentence(s) with unsupported numbers", len(removed_claims))
    storage.update_manifest(run, title=paper["title"], working_title=plan["title"])
    plan = {**plan, "title": paper["title"]}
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
    prev_comp = storage.read_json(run / "quality" / "compliance.json", {}) or {}
    comp = standards.check(paper, facts, pdf, figs, tex=tex["tex"], docx=docx, previous_links=prev_comp.get("links"))
    comp["removed_claims"] = removed_claims
    (run / "quality" / "compliance_report.md").write_text(standards.report_md(comp), encoding="utf-8")
    comp.pop("removed_claims", None)
    storage.write_json(run / "quality" / "compliance.json", comp)
    # 7 bookkeeping ----------------------------------------------------------
    fb = sorted({k for x in [llm] for k in getattr(x, "failed_calls", [])})
    m = storage.update_manifest(run, status="complete", pdf=bool(pdf), llm=llm.name, llm_model=llm.model,
                                llm_failed_calls=fb,
                                similarity_index=sim["similarity_index_pct"], similarity_verdict=sim["verdict"],
                                compliance_score=comp["score"], pages=comp["pages"], words=comp["words"],
                                headline=_headline(res), accuracy=res.get("accuracy"))
    from . import notebook
    nb = notebook.build(run, plan)
    executed = notebook.execute(nb)
    _cleanup_scratch(run)
    m = storage.update_manifest(run, notebook="notebook/reproduce.ipynb", notebook_executed=executed)
    m = storage.update_manifest(run, summary=paper.get("summary"),
                                llm_label=cfg["llm"].get("label") or f"{llm.name} ({llm.model})" if llm.name not in ("template", "manual")
                                else cfg["llm"].get("label") or llm.name)
    # 8 plain-language explainer video ------------------------------------------
    from . import explainer
    try:
        if explainer.make(run, cfg, llm):
            m = storage.read_json(run / "manifest.json", m)
    except Exception as e:  # noqa: BLE001 - the study itself is complete; `research explain` can retry
        log.warning("Explainer video failed (%s); run `research explain %s` to retry", e, run)
    (run / "README.md").write_text(_readme(plan, m, sim, comp, figs, paper.get("summary"), res), encoding="utf-8")
    update_root_readme(root)
    storage.rebuild_index(root)
    log.info("Done: %s", run)
    return run


def previous_study(root: Path, plan: dict, run: Path) -> dict | None:
    """Latest earlier completed study of the same topic (or a previous.json record kept in the run folder)."""
    rec = storage.read_json(run / "previous.json")
    if rec:
        return rec
    runs = [r for r in storage.all_runs(root) if r.get("slug") == plan["slug"] and r.get("status") == "complete"
            and (Path(root) / r["_path"]).resolve() != run.resolve()]
    if not runs:
        return None
    last = sorted(runs, key=lambda r: r.get("created", ""))[-1]
    pres = storage.read_json(Path(root) / last["_path"] / "analysis" / "results.json", {}) or {}
    acc = (pres.get("accuracy") or {}).get("forecast") or {}
    f = pres.get("forecast") or {}
    return {"date": last.get("created", "")[:10], "model": acc.get("model_id") or f.get("model"),
            "accuracy_reported_pct": acc.get("accuracy_pct"), "path": last["_path"],
            "reported_method": "rolling-origin cross-validation"}


def update_root_readme(root: Path):
    """Refresh the auto-generated studies block in the repository README."""
    readme = Path(root).resolve().parent / "README.md"
    if not readme.exists():
        return
    txt = readme.read_text(encoding="utf-8")
    a, b = "<!-- STUDIES:START -->", "<!-- STUDIES:END -->"
    if a not in txt or b not in txt:
        return
    rel = Path(root).resolve().relative_to(readme.parent).as_posix()
    runs = [r for r in storage.all_runs(root) if r.get("status") == "complete"]
    runs.sort(key=lambda r: r.get("created", ""), reverse=True)
    L = [a, "", f"_{len(runs)} completed studies. Auto-updated after every run; full list in [research/INDEX.md]({rel}/INDEX.md)._", ""]
    for r in runs[:20]:
        s_ = r.get("summary") or {}
        p = f"{rel}/{r['_path']}"
        L += [f"### [{r.get('title')}]({p})", "",
              f"`{r.get('domain')}` · {r.get('created', '')[:10]} · [PDF]({p}/paper/paper.pdf) · [Word]({p}/paper/paper.docx) · "
              f"[Notebook]({p}/notebook/reproduce.ipynb) · "
              + (f"[Explainer video]({r['explainer']}/README.md) · " if r.get("explainer") else "")
              + f"standards {r.get('compliance_score', '-')} · "
              f"similarity {r.get('similarity_index', '-')}%", ""]
        if s_:
            mods = s_.get("models", {})
            L += [f"- **Problem:** {s_.get('problem_statement', '')}",
                  f"- **What it does:** {s_.get('what_we_did', '')}",
                  f"- **Answer:** {s_.get('one_line', '')}",
                  "- **Proposed solutions:** " + " ".join(f"({i}) {x}" for i, x in enumerate(s_.get('proposed_solutions', []), 1)),
                  f"- **Models:** forecasting = {mods.get('forecasting_selected')} (best of {len(mods.get('forecasting_candidates') or [])}); "
                  f"explanation = {mods.get('explanatory_selected')} (best of {len(mods.get('explanatory_candidates') or [])}); "
                  f"writer = {r.get('llm_label') or r.get('llm')}"]
            ac = r.get("accuracy") or {}
            if ac.get("forecast"):
                pv = ac.get("previous_study") or {}
                prev_txt = (f"; previous study {pv['reported_accuracy_pct']:.2f}% as reported"
                            + (f", {pv['same_test_accuracy_pct']:.2f}% on the same test" if pv.get("same_test_accuracy_pct") is not None else "")
                            ) if pv.get("reported_accuracy_pct") is not None else "; first study of this topic"
                L.append(f"- **Accuracy:** forecasting {ac['forecast']['accuracy_pct']:.2f}%"
                         + (f", explanatory {ac['explanatory']['accuracy_pct']:.2f}%" if ac.get("explanatory") else "")
                         + prev_txt)
            L.append("")
    L.append(b)
    readme.write_text(txt.split(a)[0] + "\n".join(L) + txt.split(b)[1], encoding="utf-8")


def _cleanup_scratch(run: Path):
    import shutil
    shutil.rmtree(run / "notebook" / "_rerun", ignore_errors=True)
    shutil.rmtree(run / "notebook" / "_live", ignore_errors=True)


def _headline(res) -> dict:
    out = {}
    if res.get("forecast"):
        out["forecast_end"] = res["forecast"]["horizon_end"]
    if res.get("goal_gap"):
        out["goals"] = [{k: g[k] for k in ("goal_year", "reduction_achieved_pct", "projected_reduction_pct", "on_track")}
                        for g in res["goal_gap"]["goals"]]
    return out


def _readme(plan, m, sim, comp, figs, summary=None, res=None) -> str:
    summary = summary or {}
    mods = summary.get("models", {})
    L = [f"# {plan['title']}", "",
         f"*Domain:* {plan['domain']} · *Created:* {m.get('created', '')[:10]} · *Status:* {m['status']} · "
         f"*Writer model:* {m.get('llm_label') or m.get('llm')}", "",
         f"> **In one line:** {summary.get('one_line', '')}", "",
         "## Problem statement", "", summary.get("problem_statement", plan["question"]), "",
         "**Research question.** " + plan["question"], ""]
    if plan.get("hypotheses"):
        L += ["**Hypotheses.**", ""] + [f"- {h}" for h in plan["hypotheses"]] + [""]
    L += ["## What this research does", "", summary.get("what_we_did", ""), "",
          "1. Downloads the data automatically (see `data/sources.json` for URLs and licences).",
          "2. Builds a country-year panel and computes descriptive statistics and trends.",
          "3. Measures decoupling and decomposes drivers (when applicable).",
          "4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.",
          "5. Compares projections with official targets (when applicable).",
          "6. Writes the paper, then checks similarity, standards compliance, numbers and links.", "",
          "## Key findings", ""] + [f"- {x}" for x in summary.get("key_findings", [])] + [
          "", "## Proposed solutions", ""] + [f"{i}. {x}" for i, x in enumerate(summary.get("proposed_solutions", []), 1)] + [
          "", "## Models and algorithms", "", "| Task | Selected | Also tried |", "|---|---|---|"]
    if mods.get("forecasting_selected"):
        L.append(f"| Forecasting | **{mods['forecasting_selected']}** | "
                 + ", ".join(x for x in mods["forecasting_candidates"] if x != mods["forecasting_selected"]) + " |")
    if mods.get("explanatory_selected"):
        L.append(f"| Explanatory model | **{mods['explanatory_selected']}** | "
                 + ", ".join(x for x in mods["explanatory_candidates"] if x != mods["explanatory_selected"]) + " |")
    for k, lab in (("inference", "Inference"), ("decomposition", "Decomposition"), ("decoupling", "Decoupling")):
        if mods.get(k):
            L.append(f"| {lab} | {mods[k]} | — |")
    L.append(f"| Paper writing (LLM) | {m.get('llm_label') or m.get('llm')} | — |")
    if res and res.get("forecast"):
        from .model_selection import pretty
        L += ["", "<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>", "",
              "| Rank | Model | MAPE % | RMSE | MASE |", "|---|---|---|---|---|"]
        L += [f"| {r['rank']} | {pretty(r['model'])} | {r['mape']} | {r['rmse']} | {r['mase']} |" for r in res["forecast"]["leaderboard"]]
        L += ["", "</details>"]
    if res and res.get("regression_models"):
        from .model_selection import pretty
        L += ["", "<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>", "",
              "| Rank | Model | RMSE (log) | MAPE % |", "|---|---|---|---|"]
        L += [f"| {r['rank']} | {pretty(r['model'])} | {r['rmse_log']} | {r['mape']} |" for r in res["regression_models"]["leaderboard"]]
        L += ["", "</details>"]
    acc = (res or {}).get("accuracy") or {}
    if acc:
        L += ["", "## Accuracy", "", f"_{acc['definition']}._", "", "| Model | Accuracy | Notes |", "|---|---|---|"]
        if acc.get("forecast"):
            L.append(f"| Forecasting: **{acc['forecast']['model']}** (selected) | **{acc['forecast']['accuracy_pct']:.2f}%** | CV MAPE {acc['forecast']['mape_pct']:.2f}% |")
        if acc.get("forecast_benchmark"):
            L.append(f"| Forecasting baseline: {acc['forecast_benchmark']['model']} | {acc['forecast_benchmark']['accuracy_pct']:.2f}% | "
                     f"selected model is {acc.get('forecast_gain_over_benchmark_pp', 0):+.2f} pp better |")
        if acc.get("explanatory"):
            L.append(f"| Explanatory: **{acc['explanatory']['model']}** (selected) | **{acc['explanatory']['accuracy_pct']:.2f}%** | held-out years |")
        if acc.get("explanatory_benchmark"):
            L.append(f"| Explanatory baseline: {acc['explanatory_benchmark']['model']} | {acc['explanatory_benchmark']['accuracy_pct']:.2f}% | |")
        pv = acc.get("previous_study")
        if pv:
            if pv.get("reported_accuracy_pct") is not None:
                L.append(f"| Previous study ({pv.get('date')}): {pv['model']}, as reported | {pv['reported_accuracy_pct']:.2f}% | "
                         f"{pv.get('reported_method') or ''}; change {pv.get('improvement_vs_reported_pp', 0):+.2f} pp |")
            if pv.get("same_test_accuracy_pct") is not None:
                L.append(f"| Previous study's model, re-scored on today's identical test | {pv['same_test_accuracy_pct']:.2f}% | "
                         f"like-for-like change {pv.get('improvement_same_test_pp', 0):+.2f} pp |")
        else:
            L.append("| Previous study | — | first study of this topic; compared with baselines instead |")
    L += ["", "All scores: [`analysis/model_selection.json`](analysis/model_selection.json).", ""]
    return "\n".join(L) + "\n" + _readme_files(plan, m, sim, comp, figs)


def _readme_files(plan, m, sim, comp, figs) -> str:
    L = ["## Outputs", "", "- `paper/paper.pdf`: the paper (PDF)", "- `paper/paper.docx`: editable Word version"]
    if m.get("explainer"):
        L.append(f"- [Plain-language explainer video]({'../' * 4}{m['explainer']}/README.md): "
                 "a narrated video for non-specialists, with captions")
    L += [
         "- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)",
         "- `figures/`: all figures (PNG 300 dpi + vector PDF)", "- `analysis/results.json`, `analysis/tables/`: every number",
         "- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance",
         "- `literature/`: references (BibTeX) and abstracts corpus",
         "- `quality/similarity_report.md`, `quality/compliance_report.md`: checks",
         "- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure", "",
         "## Quality", "", f"- Similarity index: **{sim['similarity_index_pct']}%** ({sim['verdict']})",
         f"- Standards checklist: **{comp['score']}** passed, {comp['pages']} pages", "", "## Figures", ""]
    L += [f"![{f['id']}](figures/{Path(f['png']).name})" for f in figs]
    return "\n".join(L) + "\n"
