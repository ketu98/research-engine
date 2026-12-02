"""Generate (and execute) a reproducibility notebook for a study: notebook/reproduce.ipynb."""
from __future__ import annotations

import json
import logging
from pathlib import Path

import nbformat as nbf

log = logging.getLogger(__name__)


def _md(s):
    return nbf.v4.new_markdown_cell(s)


def _code(s):
    return nbf.v4.new_code_cell(s)


def _guard(cond: str, code: str, what: str) -> str:
    body = "\n".join("    " + l for l in code.splitlines())
    return f"if {cond}:\n{body}\nelse:\n    print('{what} was skipped for this study (not enough data or not applicable).')"


def build(run: Path, plan: dict, summary: dict | None = None) -> Path:
    t = next(i for i in plan["indicators"] if i.get("role") == "target")
    cells = [
        _md(f"# Reproducing: {plan['title']}\n\n"
            f"**Domain:** {plan['domain']}  \n**Research question:** {plan['question']}\n\n"
            "This notebook re-runs the complete analysis behind the paper in this folder (`../paper/paper.pdf`). "
            "It reads the raw data archived in `../data/raw/` (exactly what the paper used), rebuilds the panel, "
            "recomputes every statistic, runs every model that was tried, redraws the figures, and checks the "
            "result against `../analysis/results.json`.\n\n"
            "**Run it:** `pip install -e .` in the repository root, then open this notebook with Jupyter "
            "(`jupyter lab`) and choose *Run All*. Set `LIVE_DATA = True` to download fresh data instead."),
        _code("import sys, json, warnings\nfrom pathlib import Path\nwarnings.filterwarnings('ignore')\n"
              "RUN = Path.cwd().parent if Path.cwd().name == 'notebook' else Path.cwd()\n"
              "REPO = RUN.parents[3]\nif str(REPO) not in sys.path:\n    sys.path.insert(0, str(REPO))\n"
              "import numpy as np, pandas as pd, matplotlib.pyplot as plt\n"
              "from IPython.display import display, Image, Markdown\n"
              "from research_engine import analysis, figures, model_selection as ms\n"
              "from research_engine.model_selection import pretty\n"
              "pd.set_option('display.width', 160); pd.set_option('display.max_columns', 20)\n"
              "LIVE_DATA = False\nplan = json.loads((RUN / 'plan.json').read_text())\n"
              "print(plan['title'])"),
        _md("## 1. Data\nEach indicator, its source and its provenance record (URL, licence, retrieval time)."),
        _code("prov = json.loads((RUN / 'data' / 'sources.json').read_text())\n"
              "display(pd.DataFrame(prov)[[c for c in ['indicator','label','unit','source','rows','years','url','licence','retrieved'] if c in pd.DataFrame(prov)]])\n"
              "if LIVE_DATA:\n    from research_engine.sources import fetch_all\n    from research_engine.config import load_config\n"
              "    long, _ = fetch_all(plan, RUN / 'notebook' / '_live', load_config())\nelse:\n"
              "    long = pd.concat([pd.read_csv(f) for f in sorted((RUN / 'data' / 'raw').glob('*.csv'))], ignore_index=True)\n"
              "panel, names = analysis.to_panel(long)\nprint(panel.shape, 'country-year rows x indicators')\npanel.head()"),
        _md("## 2. Re-run the full analysis\nAll statistics, both model competitions and all figures are recomputed into a scratch folder."),
        _code("scratch = RUN / 'notebook' / '_rerun'\nfor sub in ['analysis/tables', 'figures', 'data/processed']:\n"
              "    (scratch / sub).mkdir(parents=True, exist_ok=True)\n"
              "res, panel, names = analysis.run_all(long, plan, scratch, horizon=10)\n"
              "figs = figures.make_all(panel, res, plan, scratch)\nprint(len(figs), 'figures redrawn')\n"
              "def show(name, width=520):\n    f = scratch / 'figures' / f'{name}.png'\n"
              "    display(Image(filename=str(f), width=width)) if f.exists() else print(f'({name} not produced for this study)')"),
        _md("## 3. Descriptive statistics and trends"),
        _code(_guard("res.get('descriptive')", "display(pd.DataFrame(res['descriptive']['focus']))\n"
              "display(pd.DataFrame(res.get('trend') or {}).T)\n"
              "show('fig_target_trends', 520)", "Descriptive analysis")),
    ]
    if "decoupling" in plan["analyses"]:
        cells += [_md("## 4. Decoupling (Tapio elasticity), computed by hand and by the engine"),
                  _code(_guard("res.get('decoupling')", "t, g = res['target'], 'gdp'\nd = panel.loc[plan['focus_country'], [t, g]].dropna()\n"
                        "a, b = int(d.index.min()), int(d.index.max())\n"
                        "e = (d.loc[b, t]/d.loc[a, t]-1)/(d.loc[b, g]/d.loc[a, g]-1)\n"
                        "print(f'Hand-computed elasticity {a}-{b}: {e:.3f} ->', analysis.tapio_class(d.loc[b,g]/d.loc[a,g]-1, d.loc[b,t]/d.loc[a,t]-1))\n"
                        "display(pd.DataFrame(res['decoupling']['rows']).query('whole_window'))\n"
                        "show('fig_decoupling', 520)", "Decoupling"))]
    if "kaya_lmdi" in plan["analyses"]:
        cells += [_md("## 5. Kaya-LMDI decomposition\nThe additive LMDI-I effects sum exactly to the total change (residual ≈ 0)."),
                  _code(_guard("res.get('kaya_lmdi')", "k = pd.DataFrame(res['kaya_lmdi']['by_country'])\ndisplay(k)\n"
                        "assert (k['residual'].abs() < 1e-3).all(), 'LMDI must be residual-free'\n"
                        "display(pd.DataFrame(res['kaya_lmdi']['focus_periods']))\n"
                        "show('fig_kaya_lmdi', 760)", "Decomposition"))]
    cells += [
        _md("## 6. Correlations (Pearson and Spearman on growth rates)"),
        _code("c = res.get('correlation') or {}\ndisplay(pd.DataFrame({'pearson': c['pooled_with_target'], "
              "'spearman': c.get('spearman_pooled_with_target', {})}))"),
        _md("## 7. Explanatory models: every model tried\n"
            "Pooled OLS, country fixed effects, country FE with trends, first-difference OLS, ridge, random forest "
            "and gradient boosting, ranked by blocked time-series cross-validation. The two-way fixed-effects model "
            "is kept for inference on elasticities."),
        _code("rm = res.get('regression_models')\nif rm:\n    lb = pd.DataFrame(rm['leaderboard']); lb['model'] = lb['model'].map(pretty)\n"
              "    display(lb)\n    print('Selected:', pretty(rm['best']))\n"
              "    display(pd.DataFrame(rm['permutation_importance']))\n"
              "pr = res.get('panel_regression')\nif pr:\n    display(pd.DataFrame(pr['coefficients']))\n"
              "    print('within R2 =', pr['r2_within'], '| n =', pr['n_obs'])"),
        _md("## 8. Forecasting models: every model tried\n"
            "Naive drift, log-linear trend, Holt ETS, damped ETS, auto-ARIMA, Theta, ridge autoregression, "
            "gradient-boosting autoregression and an ensemble of the top three, ranked by rolling-origin "
            "cross-validation. Below, every candidate's forecast is drawn on one chart."),
        _code(_guard("res.get('forecast')", "f = res['forecast']\nlb = pd.DataFrame(f['leaderboard']); lb['model'] = lb['model'].map(pretty)\ndisplay(lb)\n"
              "print('Selected:', pretty(f['model']), '| CV MAPE', f['best_cv_mape_pct'], '% | intervals:', f['pi_method'])\n"
              f"s = panel.loc[plan['focus_country'], '{t['id']}'].dropna(); s = s[s > 0]\n"
              "y = np.log(s.values); start = int(s.index.min()); H = 10\n"
              "yrs = np.arange(int(s.index.max()) + 1, int(s.index.max()) + 1 + H)\n"
              "fig, ax = plt.subplots(figsize=(8, 4)); ax.plot(s.index, s.values, color='k', lw=2, label='Observed')\n"
              "for m in ms.FORECASTERS:\n    try:\n        ax.plot(yrs, np.exp(m.forecast(y, H, start)), lw=1.2, "
              "ls='-' if m.name == f['model'] else '--', label=pretty(m.name))\n    except Exception as e:\n"
              "        print(m.name, 'failed:', e)\n"
              "ax.legend(fontsize=7, ncol=2); ax.set_title('All forecasting candidates'); plt.show()\n"
              "show('fig_model_competition', 760)\n"
              "show('fig_forecast', 520)", "Forecasting")),
    ]
    if "goal_gap" in plan["analyses"]:
        cells += [_md("## 9. Target-gap analysis"),
                  _code("for g in (res.get('goal_gap') or {}).get('goals', []):\n"
                        "    display(pd.Series({k: v for k, v in g.items() if k != 'projection_leaderboard'}))\n"
                        "show('fig_goal_gap', 520)")]
    cells += [
        _md("## 10. Reproducibility check\nThe recomputed headline numbers must equal those in the paper's `results.json`."),
        _code("orig = json.loads((RUN / 'analysis' / 'results.json').read_text())\nchecks = []\n"
              "def cmp(name, a, b):\n    ok = a is not None and b is not None and abs(float(a) - float(b)) <= 1e-6 * max(1, abs(float(b)))\n"
              "    checks.append({'quantity': name, 'paper': b, 'notebook': a, 'match': ok})\n"
              "for x, y in zip((res.get('descriptive') or {}).get('focus', []), (orig.get('descriptive') or {}).get('focus', [])):\n"
              "    cmp(x['label'] + ' latest', x['last_value'], y['last_value'])\n"
              "if res.get('forecast') and orig.get('forecast'):\n    cmp('forecast end (mean)', res['forecast']['horizon_end']['mean'], orig['forecast']['horizon_end']['mean'])\n"
              "if res.get('kaya_lmdi') and orig.get('kaya_lmdi'):\n    for x, y in zip(res['kaya_lmdi']['by_country'], orig['kaya_lmdi']['by_country']):\n"
              "        cmp(x['country'] + ' LMDI total', x['total_change'], y['total_change'])\n"
              "if res.get('panel_regression') and orig.get('panel_regression'):\n    for x, y in zip(res['panel_regression']['coefficients'], orig['panel_regression']['coefficients']):\n"
              "        cmp('FE coef ' + x['term'], x['coef'], y['coef'])\n"
              "cdf = pd.DataFrame(checks); display(cdf)\n"
              "print('REPRODUCED ✓' if len(cdf) and cdf['match'].all() else 'MISMATCH ✗ (see rows with match = False)')"),
        _md("## Models and algorithms tried (record)\n"
            "| Task | Candidates | Selection |\n|---|---|---|\n"
            "| Forecasting | naive drift, log-linear trend, Holt ETS(A,A,N), damped ETS(A,Ad,N), auto-ARIMA (AIC grid, "
            "d=1 + drift), Theta, ridge AR on growth rates, gradient-boosting AR, ensemble of top 3 | lowest mean "
            "MAPE in rolling-origin CV |\n"
            "| Explanation | pooled OLS, country FE, country FE + trends, first-difference OLS, ridge (FE), random "
            "forest, gradient boosting | lowest RMSE (log) in blocked time-series CV |\n"
            "| Inference | two-way fixed effects with country-clustered SE | retained for elasticities |\n"
            "| Decomposition | additive LMDI-I (Kaya identity) | residual-free by construction |\n"
            "| Decoupling | Tapio elasticity (5-year periods + full window) | — |\n"
            "| Association | Pearson and Spearman on growth rates | — |\n"
            "| Driver importance | permutation importance (20 repeats) | — |\n"
            "| Target projection | same forecasting competition applied to emissions intensity | lowest CV MAPE |\n\n"
            "The full scores are stored in `../analysis/model_selection.json`."),
    ]
    nb = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"name": "python3", "display_name": "Python 3",
                                                                    "language": "python"}})
    out = run / "notebook" / "reproduce.ipynb"
    out.parent.mkdir(parents=True, exist_ok=True)
    nbf.write(nb, out)
    return out


def execute(path: Path, timeout: int = 900) -> bool:
    try:
        from nbconvert.preprocessors import ExecutePreprocessor
        nb = nbf.read(path, as_version=4)
        ExecutePreprocessor(timeout=timeout, kernel_name="python3").preprocess(nb, {"metadata": {"path": str(path.parent)}})
        nbf.write(nb, path)
        return True
    except Exception as e:
        log.warning("Notebook execution failed (saved unexecuted): %s", str(e)[:300])
        return False
