"""Explainer video: script facts come from the results, AI framing with unverified numbers is dropped."""
import json

from research_engine import analysis, figures, storage, writer
from research_engine.config import DEFAULTS
from research_engine.explainer import script as S
from research_engine.explainer import motion
from research_engine.explainer.voice import speakable
from research_engine.llm import TemplateLLM
from research_engine.planner import load_catalog, normalise
from research_engine.quality.standards import _known_numbers
from research_engine.storage import new_run_dir

from test_pipeline_offline import synthetic_long


def _study(tmp_path):
    plan = normalise(load_catalog()[0])
    run = new_run_dir(tmp_path, plan)
    res, panel, _ = analysis.run_all(synthetic_long(plan), plan, run)
    figs = figures.make_all(panel, res, plan, run)
    prov = [{"indicator": i["id"], "label": i["label"], "unit": i["unit"], "status": "ok", "source": "World Bank WDI"}
            for i in plan["indicators"]]
    refs = [{"key": s["key"], "seed": True, "bib": s, "title": s["title"], "abstract": "", "year": s["year"],
             "authors": [s["author"]]} for s in plan["seed_references"]]
    cfg = {**DEFAULTS}
    paper = writer.write_paper(plan, res, prov, refs, figs, cfg, TemplateLLM(cfg))
    storage.write_json(run / "plan.json", plan)
    storage.write_json(run / "analysis" / "results.json", res)
    storage.write_json(run / "data" / "sources.json", prov)
    storage.write_json(run / "paper" / "paper.json", {k: v for k, v in paper.items() if k != "references"})
    return run, plan, res, prov, paper


def test_script_is_built_from_results(tmp_path):
    run, plan, res, prov, paper = _study(tmp_path)
    sc = S.build(run, TemplateLLM(DEFAULTS, run))
    kinds = [s["kind"] for s in sc["scenes"]]
    assert kinds[0] == "title" and kinds[-1] == "end" and "chart" in kinds
    d = next(x for x in res["descriptive"]["focus"] if x["indicator"] == res["target"])
    trend = next(s for s in sc["scenes"] if s.get("chart") == "trend")
    assert str(d["first_year"]) in " ".join(trend["say"])
    for s in sc["scenes"]:
        assert s["say"] and all(isinstance(x, str) and x for x in s["say"])
        if s.get("reveal") is not None:
            assert len(s["reveal"]) == len(s["say"]) and s["reveal"][-1] == len(s["points"])
    # every scene renders in both formats (timeline faked: no voice needed)
    t0, scenes = 0.0, []
    for x in sc["scenes"]:
        scenes.append({"start": t0, "dur": 2.0 * len(x["say"]) + 1, "beats": [(0.5 + 2 * j, 2.3 + 2 * j) for j in range(len(x["say"]))]})
        t0 += scenes[-1]["dur"]
    tl = {"scenes": scenes, "cues": [(s["start"] + .5, s["start"] + 2.3, "A caption") for s in scenes], "duration": t0}
    for fmt, size in (("landscape", (1920, 1080)), ("portrait", (1080, 1920))):
        for s_ in scenes:
            out = tmp_path / f"{fmt}.png"
            motion.still(sc, tl, s_["start"] + s_["dur"] - .6, out, fmt)
            from PIL import Image
            assert Image.open(out).size == size


def test_ai_framing_with_invented_numbers_is_dropped(tmp_path):
    run, plan, res, prov, paper = _study(tmp_path)
    facts = writer.build_facts(plan, res, prov)
    derived = _known_numbers({"tables": paper["tables"]}, facts)
    raw = {"plain_title": "A plain title", "takeaway": "Emissions will fall by 73.21% next year.",
           "hook": ["A fine sentence.", "Another one with 98765 tonnes."],
           "why": {"say": ["It matters."], "points": ["Point"]},
           "solutions": [{"short": "Do a thing", "say": "Doing it helps."}]}
    out = S._clean_story(raw, derived)
    assert out["plain_title"] == "A plain title"
    assert "takeaway" not in out
    assert out["hook"] == ["A fine sentence."]
    cache = run / "llm" / "cache" / "explainer_story.md"
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(raw))
    sc = S.build(run, TemplateLLM(DEFAULTS, run))
    assert sc["title"] == "A plain title" and sc["framing_by_ai"]
    assert "73.21" not in json.dumps(sc["scenes"])


def test_speakable():
    t = speakable("GDP reached $10.5 trillion (2022); 3,203 Mt of CO2 in 1990–2022")
    assert "10.5 trillion dollars" in t and "million tonnes" in t and "C O 2" in t and "1990 to 2022" in t
