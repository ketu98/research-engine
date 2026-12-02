"""Offline end-to-end test: synthetic panel, template writer, all renderers and checks."""
import numpy as np
import pandas as pd

from research_engine import analysis, figures, writer
from research_engine.analysis import tapio_class
from research_engine.config import DEFAULTS
from research_engine.llm import TemplateLLM
from research_engine.planner import load_catalog, normalise
from research_engine.quality import similarity, standards
from research_engine.render import docx_writer
from research_engine.render.common import plain_text
from research_engine.storage import new_run_dir


def synthetic_long(plan):
    rng = np.random.default_rng(0)
    rows = []
    for k, iso in enumerate([plan["focus_country"]] + plan["comparators"]):
        for y in range(1990, 2024):
            t = y - 1990
            pop = 1e8 * (1 + k) * 1.01 ** t
            gdp = 1e12 * (1 + k) * 1.05 ** t * (1 + rng.normal(0, .01))
            energy = gdp / 1e9 * 0.9 ** (t / 10)
            co2 = energy * 0.25 * 0.995 ** t
            vals = {"co2": co2, "gdp": gdp, "population": pop, "energy": energy, "coal_co2": co2 * .6,
                    "co2_per_capita": co2 * 1e6 / pop, "renew_share": 5 + t * .3, "coal_share": 50 - t * .2,
                    "lowcarbon_elec": 20 + t * .5}
            rows += [{"iso3": iso, "country": iso, "year": y, "indicator": i, "value": v} for i, v in vals.items()]
    return pd.DataFrame(rows)


def test_tapio_classes():
    assert tapio_class(0.5, -0.1) == "strong decoupling"
    assert tapio_class(0.5, 0.2) == "weak decoupling"
    assert tapio_class(0.5, 0.5) == "expansive coupling"
    assert tapio_class(0.5, 0.9) == "expansive negative decoupling"


def test_lmdi_has_no_residual(tmp_path):
    plan = normalise(load_catalog()[0])
    run = new_run_dir(tmp_path, plan)
    res, panel, _ = analysis.run_all(synthetic_long(plan), plan, run)
    for r in res["kaya_lmdi"]["by_country"]:
        assert abs(r["residual"]) < 1e-3


def test_full_offline_paper(tmp_path):
    plan = normalise(load_catalog()[0])
    run = new_run_dir(tmp_path, plan)
    res, panel, _ = analysis.run_all(synthetic_long(plan), plan, run)
    figs = figures.make_all(panel, res, plan, run)
    assert len(figs) >= 6
    prov = [{"indicator": i["id"], "label": i["label"], "unit": i["unit"], "status": "ok", "source": "synthetic"}
            for i in plan["indicators"]]
    refs = [{"key": s["key"], "seed": True, "bib": s, "title": s["title"], "abstract": "", "year": s["year"],
             "authors": [s["author"]]} for s in plan["seed_references"]]
    cfg = {**DEFAULTS}
    paper = writer.write_paper(plan, res, prov, refs, figs, cfg, TemplateLLM(cfg))
    out = docx_writer.render(paper, run)
    assert out.exists()
    sim = similarity.check(plain_text(paper), similarity.build_corpus(refs, tmp_path, run))
    assert sim["verdict"] in {"PASS", "REVIEW", "FAIL"}
    comp = standards.check(paper, writer.build_facts(plan, res, prov), None, figs)
    assert comp["items"]
