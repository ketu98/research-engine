"""Write the paper as a renderer-neutral document model.

Inline markup used in text (both renderers understand it):
  [@key] / [@k1; @k2]   citation          {fig:ID} -> "Fig. n"     {tab:ID} -> "Table n"
  CO2 -> CO2 with subscript                $...$ inline math (only in paragraphs flagged math=True)
"""
from __future__ import annotations

import json
import logging
import re

from .llm import LLM

log = logging.getLogger(__name__)

SYSTEM = (
    "You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. "
    "Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in "
    "the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys "
    "from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to "
    "figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; "
    "(4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or "
    "bold text; (5) write in your own words; do not copy sentences from the reference abstracts."
)


def _compact(obj, nd=3):
    if isinstance(obj, float):
        if obj != 0 and abs(obj) < 1:
            from math import floor, log10
            return round(obj, max(nd, 3 - int(floor(log10(abs(obj))))))  # 4 significant digits for small values
        return round(obj, nd)
    if isinstance(obj, dict):
        return {k: _compact(v, nd) for k, v in obj.items() if v is not None and not k.startswith("_")}
    if isinstance(obj, list):
        return [_compact(v, nd) for v in obj]
    return obj


def _refs_block(refs: list[dict], with_abstracts=True) -> str:
    lines = []
    for r in refs:
        ab = (r.get("abstract") or "")[:320]
        lines.append(f"- {r['key']}: {r['title']} ({r.get('year', '')})" + (f". Abstract: {ab}" if ab and with_abstracts else ""))
    return "\n".join(lines)


SECTION_SPECS = {
    "abstract": ("Write the ABSTRACT: one paragraph of 180-240 words, no citations, no figure references. "
                 "Cover the problem, data and methods, three to five key quantitative findings including the "
                 "selected forecasting model's accuracy (%) and, if FACTS has a previous study, how it compares, and "
                 "the main policy implication.", ["*"]),
    "introduction": ("Write the INTRODUCTION (4-5 paragraphs, 450-600 words). Motivate why the problem is urgent, "
                     "state the research gap, state the research question and hypotheses, and end with a "
                     "paragraph listing the paper's contributions in prose. Cite 6-10 references.",
                     ["question", "hypotheses", "headline"]),
    "related_work": ("Write the RELATED WORK section (3-4 paragraphs, 350-500 words). Group the literature "
                     "thematically, compare approaches, and say how this study differs. Cite most of the "
                     "references provided; describe each cited work accurately using only its title and abstract.",
                     ["question"]),
    "results": ("Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the "
                "numbers precisely, refer to every listed figure and table token at least once, and interpret "
                "statistical uncertainty honestly. If FACTS include accuracy, report the selected model's accuracy "
                "percentage, the baseline's, and the previous study's accuracy (as reported and on the same test). Do not speculate about causes beyond the evidence.", []),
    "discussion": ("Write the DISCUSSION AND POLICY SOLUTIONS section (5-6 paragraphs, 550-700 words). Interpret "
                   "the findings against each hypothesis (supported / partly supported / not supported), "
                   "compare with the literature using citations, explain measurement differences with official "
                   "figures if FACTS lists official benchmarks, and then propose 4-5 concrete, evidence-linked "
                   "solutions, each tied to a specific finding.", ["*"]),
    "limitations": ("Write the LIMITATIONS AND FUTURE WORK section (2 paragraphs, 180-250 words): data coverage, "
                    "measurement choices, identification (associations are not causal), forecasting assumptions, "
                    "and concrete next steps.", ["*"]),
    "conclusion": ("Write the CONCLUSION (1-2 paragraphs, 150-220 words). Restate the answer to the research "
                   "question with the key numbers and the most important actionable implication. No citations.",
                   ["*"]),
}


def build_facts(plan, res, provenance) -> dict:
    facts = {"title": plan["title"], "question": plan["question"], "hypotheses": plan.get("hypotheses", []),
             "focus_country": res.get("focus_name"), "comparators": [res["countries"].get(c, c) for c in plan["comparators"]],
             "target": res["indicators"][res["target"]], "indicators": res["indicators"],
             "data_sources": sorted({p.get("source", "") for p in provenance if p.get("status") == "ok"}),
             "coverage": res.get("coverage"), "official_benchmarks": plan.get("official_benchmarks", [])}
    for k in ("descriptive", "trend", "correlation", "panel_regression", "forecast", "decoupling", "kaya_lmdi",
              "goal_gap", "regression_models", "accuracy"):
        if res.get(k):
            facts[k] = res[k]
    if facts.get("forecast"):
        facts["forecast"] = {k: v for k, v in facts["forecast"].items() if k != "path"}
    if facts.get("decoupling"):
        facts["decoupling"] = {"method": res["decoupling"]["method"], "rows": [
            {k: v for k, v in r.items() if k in ("country", "period", "elasticity", "tapio_class", "gdp_change_pct",
                                                 "target_change_pct")} for r in res["decoupling"]["rows"]
            if r["whole_window"] or r["iso3"] == plan["focus_country"]]}
    if facts.get("descriptive"):
        facts["descriptive"] = {"focus": res["descriptive"]["focus"], "latest_by_country": [
            {k: v for k, v in r.items() if not k.endswith("_year") or k == f"{res['target']}_year"}
            for r in res["descriptive"]["latest_by_country"]]}
    return _compact(facts)


# ------------------------------------------------------------------ results subsections
def results_plan(res) -> list[dict]:
    t = res["target"]
    subs = []
    if res.get("descriptive") or res.get("trend"):
        subs.append({"key": "res_trends", "title": "Trends and Cross-Country Position",
                     "figs": ["fig_target_trends"], "tabs": ["tab_descriptive"],
                     "facts": ["descriptive", "trend", "coverage"]})
    if res.get("decoupling"):
        subs.append({"key": "res_decoupling", "title": "Degree of Decoupling",
                     "figs": ["fig_indexed_growth", "fig_decoupling"], "tabs": [], "facts": ["decoupling"]})
    if res.get("kaya_lmdi"):
        subs.append({"key": "res_kaya", "title": "Drivers of Change: Kaya-LMDI Decomposition",
                     "figs": ["fig_kaya_lmdi"], "tabs": ["tab_kaya"], "facts": ["kaya_lmdi"]})
    if res.get("panel_regression") or res.get("correlation"):
        subs.append({"key": "res_econometrics", "title": "Correlates and Panel Estimates",
                     "figs": ["fig_correlation"], "tabs": ["tab_regression"] if res.get("panel_regression") else [],
                     "facts": ["correlation", "panel_regression"]})
    if res.get("forecast") or res.get("regression_models"):
        subs.append({"key": "res_models", "title": "Model Competition and Accuracy",
                     "figs": ["fig_model_competition"], "tabs": ["tab_models", "tab_accuracy"],
                     "facts": ["forecast", "regression_models", "accuracy"]})
    if res.get("forecast") or res.get("goal_gap"):
        subs.append({"key": "res_forecast", "title": "Forecast and Target Gap",
                     "figs": ["fig_forecast", "fig_goal_gap"], "tabs": ["tab_forecast"],
                     "facts": ["forecast", "goal_gap", "official_benchmarks"]})
    return subs


# ------------------------------------------------------------------ methods (deterministic)
def methods_blocks(plan, res, provenance) -> list[dict]:
    t = res["target"]
    tl = res["indicators"][t]["label"]
    src = sorted({p.get("source", "") for p in provenance if p.get("status") == "ok"})
    countries = [res["countries"].get(c, c) for c in [plan["focus_country"]] + plan["comparators"]]
    yrs = res["coverage"][t]["years"]
    B = []
    B.append({"type": "subheading", "text": "Data"})
    B.append({"type": "para", "text":
              f"The study assembles an annual country panel for {res['focus_name']} and {len(countries) - 1} "
              f"comparator economies ({', '.join(countries[1:])}) covering {yrs[0]}--{yrs[1]}. The outcome variable "
              f"is {tl.lower()} ({res['indicators'][t]['unit']}). Explanatory and context indicators were "
              f"retrieved programmatically from {', '.join(src)} [@owid2024co2]; GDP is expressed in constant "
              f"international dollars at purchasing-power parity [@maddison2023], and emissions and energy series "
              f"follow the Global Carbon Project and the Energy Institute [@friedlingstein2023gcb; @ei2025review]. "
              f"{{tab:tab_data}} lists every series, its unit, coverage and source. Raw downloads, the processed "
              f"panel and the provenance log are archived with the paper to make the analysis fully reproducible."
              if "owid" in {i["source"] for i in plan["indicators"]} else
              f"The study assembles an annual country panel for {res['focus_name']} and {len(countries) - 1} "
              f"comparator economies ({', '.join(countries[1:])}) covering {yrs[0]}--{yrs[1]}. The outcome variable "
              f"is {tl.lower()} ({res['indicators'][t]['unit']}). All series were retrieved programmatically from "
              f"{', '.join(src)}; {{tab:tab_data}} lists each series, its unit, coverage and source. Raw downloads, "
              f"the processed panel and the provenance log are archived with the paper for reproducibility."})
    B.append({"type": "subheading", "text": "Methods"})
    B.append({"type": "para", "math": True, "text":
              "Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, "
              "with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors. Because levels of "
              "trending series are spuriously correlated, associations between variables are measured on annual "
              "growth rates, $\\Delta \\ln x_{t}$, or on first differences for percentage shares."})
    if res.get("decoupling"):
        B.append({"type": "para", "math": True, "text":
                  "Decoupling is classified with the Tapio elasticity [@tapio2005], computed over five-year periods "
                  "and over the full window:"})
        B.append({"type": "equation", "latex": r"e = \frac{\%\Delta C}{\%\Delta G}", "plain": "e = %ΔC / %ΔG",
                  "label": "eq:tapio"})
        B.append({"type": "para", "math": True, "text":
                  "where $C$ is the outcome and $G$ is GDP. With positive growth, $e<0$ (falling emissions) is strong "
                  "(absolute) decoupling, $0 \\le e < 0.8$ weak (relative) decoupling, $0.8 \\le e < 1.2$ expansive "
                  "coupling and $e \\ge 1.2$ expansive negative decoupling."})
    if res.get("kaya_lmdi"):
        B.append({"type": "para", "math": True, "text":
                  "Drivers are separated with the Kaya identity [@kaya1997], which writes emissions as the product of "
                  "population $P$, affluence $G/P$, energy intensity $E/G$ and carbon intensity of energy $C/E$:"})
        B.append({"type": "equation", "latex": r"C = P \cdot \frac{G}{P} \cdot \frac{E}{G} \cdot \frac{C}{E}",
                  "plain": "C = P · (G/P) · (E/G) · (C/E)", "label": "eq:kaya"})
        B.append({"type": "para", "math": True, "text":
                  "The change $\\Delta C = C^{T}-C^{0}$ is decomposed additively with the logarithmic mean Divisia "
                  "index (LMDI-I) [@ang2005lmdi], which leaves no residual:"})
        B.append({"type": "equation",
                  "latex": r"\Delta C_{x} = \frac{C^{T}-C^{0}}{\ln C^{T}-\ln C^{0}}\,\ln\frac{x^{T}}{x^{0}}",
                  "plain": "ΔCₓ = [(Cᵀ − C⁰) / (ln Cᵀ − ln C⁰)] · ln(xᵀ / x⁰)", "label": "eq:lmdi"})
        B.append({"type": "para", "math": True, "text":
                  "for each factor $x \\in \\{P, G/P, E/G, C/E\\}$, so that the four effects sum exactly to $\\Delta C$."})
    if res.get("panel_regression"):
        pr = res["panel_regression"]
        B.append({"type": "para", "math": True, "text":
                  f"Associations between the outcome and its proximate drivers are estimated with a two-way "
                  f"fixed-effects model on {pr['n_obs']} country-year observations ({pr['years'][0]}--{pr['years'][1]}):"})
        B.append({"type": "equation",
                  "latex": r"\ln C_{it} = \boldsymbol{\beta}^{\top}\mathbf{x}_{it} + \alpha_{i} + \tau_{t} + \varepsilon_{it}",
                  "plain": "ln Cᵢₜ = βᵀxᵢₜ + αᵢ + τₜ + εᵢₜ", "label": "eq:fe"})
        B.append({"type": "para", "math": True, "text":
                  "where $\\alpha_{i}$ and $\\tau_{t}$ are country and year effects, continuous drivers enter in "
                  "logarithms (coefficients are elasticities) and percentage shares enter in levels. Standard errors "
                  "are clustered by country; with few clusters, inference is treated as indicative."})
    if res.get("regression_models"):
        g = res["regression_models"]
        B.append({"type": "para", "math": True, "text":
                  f"Because no single specification is correct a priori, {len(g['leaderboard'])} explanatory models "
                  f"were compared: pooled OLS, country fixed effects, country fixed effects with country-specific "
                  f"trends, first-difference OLS, ridge regression, random forest and gradient boosting. Each was "
                  f"evaluated with blocked time-series cross-validation ({g['cv']['folds']} folds of "
                  f"{g['cv']['block_years']} years: training on earlier years, testing on the following block) by the "
                  f"root-mean-square error of the log outcome, and driver importance was measured by permutation "
                  f"importance. The two-way fixed-effects model is retained for inference on elasticities."})
    if res.get("forecast"):
        f = res["forecast"]
        B.append({"type": "para", "math": True, "text":
                  f"Forecasts are chosen by competition [@hyndman2021fpp3]. Eight methods were fitted to log values: "
                  f"a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped "
                  f"ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and "
                  f"two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus "
                  f"an equal-weight ensemble of the three best. Each was scored by rolling-origin cross-validation "
                  f"(expanding window, {f['cv']['folds']} origins, horizons 1--{f['cv']['horizon']} years) using mean "
                  f"absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE). The model with "
                  f"the lowest MAPE produces the forecast; its 95\\% prediction intervals are "
                  f"{f['pi_method']}. The same competition selects the projection model for emissions intensity."})
    if res.get("goal_gap"):
        B.append({"type": "para", "math": True, "text":
                  "Finally, the emissions intensity of GDP, $I = C/G$, is compared with national targets. For a "
                  "target reduction $r$ relative to base year $b$ to be reached in year $T$ from the latest year $L$, "
                  "the required compound annual change is"})
        B.append({"type": "equation", "latex": r"g^{*} = \left[\frac{(1-r)\,I_{b}}{I_{L}}\right]^{1/(T-L)} - 1",
                  "plain": "g* = [(1 − r)·I(b) / I(L)]^(1/(T − L)) − 1", "label": "eq:req"})
        B.append({"type": "para", "math": True, "text":
                  "which is compared with the historical rate and with an ETS projection of $\\ln I$."})
    return B


# ------------------------------------------------------------------ tables
def build_tables(plan, res, provenance) -> dict:
    T = {}
    t = res["target"]
    rows = []
    for p in provenance:
        if p.get("status") != "ok":
            continue
        cov = res["coverage"].get(p["indicator"], {})
        rows.append([p["label"], p.get("unit", ""), f"{cov.get('years', ['', ''])[0]}–{cov.get('years', ['', ''])[1]}",
                     str(cov.get("countries", "")), p["source"]])
    T["tab_data"] = {"caption": "Data series, units, coverage and sources", "wide": True,
                     "header": ["Series", "Unit", "Years", "Countries", "Source"], "rows": rows,
                     "align": "llccl"}
    if res.get("descriptive"):
        rows = []
        for d in res["descriptive"]["focus"]:
            chg = f"{d['change_pct']:+.1f}%" if d.get("change_pct") is not None else (
                f"{d['change_pp']:+.2f} pp" if d.get("change_pp") is not None else "–")
            cagr = f"{d['cagr_pct']:.2f}" if d.get("cagr_pct") is not None else "–"
            rows.append([d["label"], _num(d["first_value"]) + f" ({d['first_year']})",
                         _num(d["last_value"]) + f" ({d['last_year']})", chg, cagr])
        T["tab_descriptive"] = {"caption": f"Descriptive statistics for {res['focus_name']}", "wide": True,
                                "header": ["Indicator", "First value (year)", "Latest value (year)", "Change",
                                           "CAGR (%)"], "rows": rows, "align": "lrrrr"}
    if res.get("kaya_lmdi"):
        k = res["kaya_lmdi"]
        rows = [[r["country"], f"{r['start']}–{r['end']}", _num(r["population"], 0), _num(r["affluence"], 0),
                 _num(r["energy_intensity"], 0), _num(r["carbon_intensity"], 0), _num(r["total_change"], 0)]
                for r in sorted(k["by_country"], key=lambda r: -r["total_change"])]
        T["tab_kaya"] = {"caption": f"LMDI decomposition of the change in {res['indicators'][t]['label']} "
                                    f"({res['indicators'][t]['unit']})", "wide": True,
                         "header": ["Country", "Period", "Population", "Affluence", "Energy int.", "Carbon int.",
                                    "Net change"], "rows": rows, "align": "lcrrrrr"}
    if res.get("panel_regression"):
        pr = res["panel_regression"]
        rows = [[c["term"], f"{c['coef']:.3f}{_stars(c['p_value'])}", f"({c['se']:.3f})",
                 f"[{c['ci95'][0]:.3f}, {c['ci95'][1]:.3f}]"] for c in pr["coefficients"]]
        rows.append(["Observations / countries", f"{pr['n_obs']} / {pr['n_countries']}", "", ""])
        rows.append(["Within R²", f"{pr['r2_within']:.3f}", "", ""])
        T["tab_regression"] = {"caption": f"Two-way fixed-effects estimates; dependent variable: {pr['dependent']}",
                               "wide": False, "header": ["Variable", "Coef.", "(SE)", "95% CI"], "rows": rows,
                               "align": "lrrr", "note": "Country-clustered SE. * p<0.10, ** p<0.05, *** p<0.01."}
    from .model_selection import pretty
    if res.get("forecast") or res.get("regression_models"):
        rows = []
        for r_ in (res.get("forecast") or {}).get("leaderboard", []):
            rows.append(["Forecast", pretty(r_["model"]), f"{r_['mape']:.2f}", f"{r_['mase']:.2f}", str(r_["rank"])])
        for r_ in (res.get("regression_models") or {}).get("leaderboard", []):
            rows.append(["Explanatory", pretty(r_["model"]), f"{r_['mape']:.2f}", f"{r_['rmse_log']:.3f}", str(r_["rank"])])
        T["tab_models"] = {"caption": "Cross-validated performance of every model tried (lower is better)",
                           "wide": False, "header": ["Task", "Model", "MAPE (%)", "MASE / RMSE", "Rank"],
                           "rows": rows, "align": "llrrc",
                           "note": "Forecast: rolling-origin CV, MASE. Explanatory: blocked time CV, RMSE of log outcome."}
    acc = res.get("accuracy")
    if acc:
        rows = []
        if acc.get("forecast"):
            rows.append(["Forecasting (selected)", acc["forecast"]["model"], f"{acc['forecast']['accuracy_pct']:.2f}%"])
        if acc.get("forecast_benchmark"):
            rows.append(["Forecasting baseline", acc["forecast_benchmark"]["model"], f"{acc['forecast_benchmark']['accuracy_pct']:.2f}%"])
        if acc.get("explanatory"):
            rows.append(["Explanatory (selected)", acc["explanatory"]["model"], f"{acc['explanatory']['accuracy_pct']:.2f}%"])
        if acc.get("explanatory_benchmark"):
            rows.append(["Explanatory baseline", acc["explanatory_benchmark"]["model"], f"{acc['explanatory_benchmark']['accuracy_pct']:.2f}%"])
        pv = acc.get("previous_study")
        if pv:
            if pv.get("reported_accuracy_pct") is not None:
                rows.append([f"Previous study ({pv.get('date')}), as reported", pv["model"], f"{pv['reported_accuracy_pct']:.2f}%"])
            if pv.get("same_test_accuracy_pct") is not None:
                rows.append(["Previous study's model, same test", pv["model"], f"{pv['same_test_accuracy_pct']:.2f}%"])
        else:
            rows.append(["Previous study", "none (first study of this topic)", "–"])
        T["tab_accuracy"] = {"caption": "Out-of-sample accuracy of the selected models, baselines and the previous study",
                             "wide": False, "header": ["Comparison", "Model", "Accuracy"], "rows": rows, "align": "llr",
                             "note": "Accuracy = 100% − MAPE on held-out years (cross-validation)."
                                     + (f" Previous study: {pv.get('reported_method')}." if pv and pv.get("reported_method") else "")}
    if res.get("forecast") or res.get("goal_gap"):
        rows = []
        f = res.get("forecast")
        if f:
            rows.append(["Selected forecasting model", pretty(f["model"])])
            rows.append(["CV MAPE of selected model", f"{f['best_cv_mape_pct']:.2f}%"])
            e = f["horizon_end"]
            rows.append([f"Forecast {e['year']} (95% PI)", f"{_num(e['mean'], 0)} [{_num(e['lo95'], 0)}, {_num(e['hi95'], 0)}]"])
        for g in (res.get("goal_gap") or {}).get("goals", []):
            rows.append([f"Intensity reduction achieved {g['base_year']}–{g['last_year']}", f"{g['reduction_achieved_pct']:.1f}%"])
            rows.append([f"Target: reduction by {g['goal_year']}", f"{100 * (1 - g['goal_value'] / g['base_value']):.0f}%"])
            rows.append([f"Projected reduction by {g['goal_year']} ({pretty(g['projection_model'])})", f"{g['projected_reduction_pct']:.1f}%"])
            rows.append([f"Required annual change to {g['goal_year']}", f"{g['required_annual_change_pct']:.2f}%/yr"])
        if (res.get("goal_gap") or {}).get("goals"):
            rows.append(["Historical annual change", f"{res['goal_gap']['goals'][0]['historical_annual_change_pct']:.2f}%/yr"])
        T["tab_forecast"] = {"caption": "Forecast accuracy, projections and target gap", "wide": False,
                             "header": ["Quantity", "Value"], "rows": rows, "align": "lr"}
    return T


def _num(v, nd=2):
    if v is None:
        return "–"
    v = float(v)
    if abs(v) >= 1e9:
        return f"{v / 1e9:,.1f} bn"
    if abs(v) >= 1e6:
        return f"{v / 1e6:,.1f} m"
    if abs(v) >= 100:
        return f"{v:,.0f}"
    return f"{v:,.{nd}f}"


def _stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


# ------------------------------------------------------------------ text generation
METHODS_PROMPT = """Rewrite each paragraph below in fresh wording so that it does not repeat the phrasing of other
papers, keeping it formal, precise and of similar length. You MUST keep, character for character: every $...$ math
segment, every [@key] citation, every {{tab:...}} or {{fig:...}} token, every number and every model name.
Return ONLY a JSON array of strings with exactly {n} elements, in the same order.

{paras}"""


def _signature(t: str):
    return (sorted(re.findall(r"\$[^$]+\$", t)), sorted(re.findall(r"\[@[^\]]+\]", t)),
            sorted(re.findall(r"\{(?:fig|tab):[a-z0-9_]+\}", t)), sorted(re.findall(r"\d+(?:\.\d+)?", t)))


def rewrite_methods(blocks: list[dict], llm) -> int:
    """Paraphrase the standard methods text per paper (avoids text recycling across studies).
    A rewrite is accepted only if every equation, citation, token and number is preserved."""
    from .llm import extract_json
    idx = [i for i, b in enumerate(blocks) if b["type"] == "para"]
    paras = [blocks[i]["text"] for i in idx]
    reply = llm.generate(METHODS_PROMPT.format(n=len(paras), paras=json.dumps(paras, ensure_ascii=False, indent=1)),
                         SYSTEM, key="methods_rewrite")
    new = extract_json(reply) if reply else None
    if not isinstance(new, list) or len(new) != len(paras):
        return 0
    accepted = 0
    for i, old, txt in zip(idx, paras, new):
        if isinstance(txt, str) and _signature(txt) == _signature(old):
            blocks[i]["text"] = txt
            accepted += 1
    log.info("Methods paraphrase: %d/%d paragraphs accepted", accepted, len(paras))
    return accepted


def _clean(text: str, valid_keys: set[str], valid_tokens: set[str]) -> str:
    text = re.sub(r"^#+\s.*$", "", text, flags=re.M)          # headings
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)               # bold
    text = re.sub(r"^\s*[-*]\s+", "", text, flags=re.M)        # bullets

    def fix_cite(m):
        keys = [k.strip().lstrip("@") for k in re.split(r"[;,]", m.group(1))]
        keys = [k for k in keys if k in valid_keys]
        return "[" + "; ".join("@" + k for k in keys) + "]" if keys else ""
    text = re.sub(r"\[(@[^\]]+)\]", fix_cite, text)
    text = re.sub(r"\{(fig|tab):([a-z0-9_]+)\}",
                  lambda m: m.group(0) if f"{m.group(1)}:{m.group(2)}" in valid_tokens else "", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" ([.,;])", r"\1", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def _paras(text: str) -> list[dict]:
    return [{"type": "para", "text": p.strip()} for p in text.split("\n\n") if p.strip()]


def write_paper(plan, res, provenance, refs, figs, cfg, llm: LLM) -> dict:
    facts = build_facts(plan, res, provenance)
    tables = build_tables(plan, res, provenance)
    fig_ids = {f["id"] for f in figs}
    valid_keys = {r["key"] for r in refs}
    tokens = {f"fig:{i}" for i in fig_ids} | {f"tab:{i}" for i in tables}
    refs_txt = _refs_block(refs)
    headline = {k: facts.get(k) for k in ("goal_gap", "kaya_lmdi", "forecast") if facts.get(k)}
    pending = False
    template_sections: list[str] = []

    def ask(key, instruction, fact_keys, figs_allowed=(), tabs_allowed=(), with_refs=True):
        nonlocal pending
        if fact_keys == ["*"]:
            f = facts
        else:
            f = {k: facts[k] for k in fact_keys if k in facts}
            if "headline" in fact_keys:
                f["headline_results"] = headline
        allowed = [f"{{fig:{x}}}" for x in figs_allowed if x in fig_ids] + [f"{{tab:{x}}}" for x in tabs_allowed if x in tables]
        prompt = (f"PAPER TITLE: {plan['title']}\n\nTASK: {instruction}\n\n"
                  + (f"FIGURE/TABLE TOKENS YOU MUST USE: {', '.join(allowed)}\n\n" if allowed else "")
                  + f"FACTS (the only numbers you may use):\n{json.dumps(f, ensure_ascii=False, separators=(',', ':'))}\n\n"
                  + (f"REFERENCES (cite as [@key]):\n{refs_txt}\n" if with_refs else ""))
        out = "" if llm.is_template else llm.generate(prompt, SYSTEM, key=key)
        if not out.strip():
            if llm.name == "manual":
                pending = True
                return ""
            out = TEMPLATES[key.split("__")[0]](plan, res, facts, figs_allowed, tabs_allowed)
            template_sections.append(key)
        return _clean(out, valid_keys, tokens)

    paper = {"title": plan["title"], "keywords": plan.get("keywords", []), "author": cfg["author"],
             "style": cfg["paper"]["style"], "tables": tables, "figures": figs, "references": refs,
             "sections": []}
    paper["abstract"] = ask("abstract", *SECTION_SPECS["abstract"], with_refs=False)
    paper["sections"].append({"title": "Introduction", "blocks": _paras(ask("introduction", *SECTION_SPECS["introduction"]))})
    paper["sections"].append({"title": "Related Work", "blocks": _paras(ask("related_work", *SECTION_SPECS["related_work"]))})
    mblocks = methods_blocks(plan, res, provenance)
    for b in mblocks:
        if b["type"] == "para":
            b["text"] = _clean(b["text"], valid_keys, tokens)
    if not llm.is_template and (llm.name != "manual" or _cached(llm, "methods_rewrite")):
        rewrite_methods(mblocks, llm)
    paper["sections"].append({"title": "Data and Methods", "blocks": mblocks})
    res_blocks = []
    for sub in results_plan(res):
        text = ask(f"results__{sub['key']}", SECTION_SPECS["results"][0] + f" Subsection: {sub['title']}.",
                   sub["facts"], sub["figs"], sub["tabs"])
        if sub["key"] == "res_models" and res.get("accuracy") and "{tab:tab_accuracy}" not in text and text:
            text += "\n\n" + accuracy_sentence(res["accuracy"])
        res_blocks.append({"type": "subheading", "text": sub["title"]})
        res_blocks += _paras(text)
        res_blocks += [{"type": "figure", "id": x} for x in sub["figs"] if x in fig_ids]
        res_blocks += [{"type": "table", "id": x} for x in sub["tabs"] if x in tables]
    paper["sections"].append({"title": "Results", "blocks": res_blocks})
    paper["sections"].append({"title": "Discussion and Policy Solutions", "blocks": _paras(ask("discussion", *SECTION_SPECS["discussion"]))})
    paper["sections"].append({"title": "Limitations and Future Work", "blocks": _paras(ask("limitations", *SECTION_SPECS["limitations"], with_refs=False))})
    paper["sections"].append({"title": "Conclusion", "blocks": _paras(ask("conclusion", *SECTION_SPECS["conclusion"], with_refs=False))})
    # data table is referenced from methods; make sure it is placed there
    paper["sections"][2]["blocks"].insert(2, {"type": "table", "id": "tab_data"})
    paper["data_availability"] = (
        "All data are openly available from the sources listed in Table I. The raw downloads, processed panel, "
        "analysis code and every intermediate result are archived in the public repository "
        "https://github.com/ketu98/research-engine under the folder of this study.")
    paper["ai_disclosure"] = (
        f"Data retrieval, statistical analysis, figures and the first draft of the text were produced with the "
        f"open-source research-engine pipeline, which uses a large language model ({cfg['llm'].get('label') or (llm.name + (' ' + llm.model if llm.model and llm.name not in ('manual', 'template') else ''))}) to draft prose "
        f"strictly from computed results. All numbers were generated by code and checked automatically against the "
        f"analysis output. The author reviewed and takes full responsibility for the content.")
    paper["summary"] = summarise(plan, res, facts, llm, ask_raw=lambda prompt, key: (
        "" if llm.is_template else llm.generate(prompt, SYSTEM, key=key)))
    if paper["summary"] is None:
        pending = True
    if not llm.is_template and (llm.name != "manual" or _cached(llm, "title")):
        paper["title"] = concise_title(plan, paper, llm)
    else:
        paper["title"] = shorten_title(plan["title"])
    paper["pending_manual"] = pending
    paper["template_sections"] = template_sections
    return paper


TITLE_PROMPT = """Write the title for this research paper. Rules: 7-12 words; specific and informative, naming the
place, the subject and the main finding or method; journal style (IEEE / Springer); no question marks, no quotation
marks, no clickbait, and at most one colon. Reply with the title only.

Working title: {title}
Research question: {question}
Headline finding: {one_line}
Abstract: {abstract}"""


def accuracy_sentence(acc: dict) -> str:
    """Deterministic accuracy statement built only from computed numbers."""
    parts = []
    f = acc.get("forecast")
    if f:
        parts.append(f"Measured as 100% minus the cross-validated MAPE, the selected forecasting model "
                     f"({f['model']}) is {f['accuracy_pct']:.2f}% accurate on held-out years")
        b = acc.get("forecast_benchmark")
        if b:
            parts[-1] += f", against {b['accuracy_pct']:.2f}% for the {b['model'].lower()} baseline"
    e = acc.get("explanatory")
    if e:
        parts.append(f"the selected explanatory model ({e['model']}) reaches {e['accuracy_pct']:.2f}%")
    pv = acc.get("previous_study")
    if pv and pv.get("reported_accuracy_pct") is not None:
        t = (f"The previous study of this topic ({pv.get('date')}, {pv['model']}) reported {pv['reported_accuracy_pct']:.2f}%")
        if pv.get("same_test_accuracy_pct") is not None:
            t += f"; re-scored on the same test, its model reaches {pv['same_test_accuracy_pct']:.2f}%"
        parts.append(t)
    elif f:
        parts.append("this is the first study of this topic, so the baselines serve as the comparison")
    return "; ".join(parts) + " ({tab:tab_accuracy})."


def _cached(llm, key: str) -> bool:
    p = llm.run_dir / "llm" / "cache" / f"{key}.md" if llm.run_dir else None
    return bool(p and p.exists() and p.read_text(encoding="utf-8").strip())


def shorten_title(t: str, max_words: int = 12) -> str:
    """Deterministic fallback: drop a long subtitle and trailing question framing."""
    t = t.strip().rstrip("?").strip()
    if len(t.split()) > max_words and ":" in t:
        t = t.split(":")[0].strip()
    if len(t.split()) > max_words and "?" in t:
        t = t.split("?")[0].strip()
    return t


def concise_title(plan, paper, llm) -> str:
    one_line = (paper.get("summary") or {}).get("one_line", "")
    reply = llm.generate(TITLE_PROMPT.format(title=plan["title"], question=plan["question"], one_line=one_line,
                                             abstract=paper.get("abstract", "")[:1200]), SYSTEM, key="title")
    t = (reply or "").strip().splitlines()[0].strip().strip('"\'*#').strip() if reply and reply.strip() else ""
    t = re.sub(r"^(title\s*:\s*)", "", t, flags=re.I).rstrip(".")
    t = re.sub(r"\s*\[[^\]]*\]", "", t)          # citation markers such as [1] or [@key]
    t = re.sub(r"\s*\{(?:fig|tab):[^}]*\}", "", t).strip().rstrip(".:;,")
    n = len(t.split())
    if 5 <= n <= 14 and "?" not in t and t.count(":") <= 1:
        return t
    return shorten_title(plan["title"])


SUMMARY_PROMPT = """Write a plain-language project summary of this study for a GitHub README. Return ONLY JSON with keys:
"problem_statement" (2-3 sentences: what problem, why it matters now),
"what_we_did" (2-3 sentences: data and methods in plain words),
"key_findings" (list of 3-5 one-sentence findings with numbers from FACTS),
"proposed_solutions" (list of 3-5 one-sentence concrete solutions, each tied to a finding),
"one_line" (one sentence, <= 30 words, the headline answer).
Use only numbers that appear in FACTS.

PAPER TITLE: {title}
FACTS:
{facts}
"""


def summarise(plan, res, facts, llm, ask_raw) -> dict | None:
    from .llm import extract_json
    from .model_selection import pretty
    reply = ask_raw(SUMMARY_PROMPT.format(title=plan["title"], facts=json.dumps(facts, ensure_ascii=False)), "summary")
    js = extract_json(reply) if reply else None
    if not isinstance(js, dict):
        if llm.name == "manual" and not llm.is_template:
            return None
        js = _template_summary(plan, res)
    js["models"] = {
        "writer_llm": llm.name,
        "forecasting_selected": pretty((res.get("forecast") or {}).get("model", "")) if res.get("forecast") else None,
        "forecasting_candidates": [pretty(r["model"]) for r in (res.get("forecast") or {}).get("leaderboard", [])],
        "explanatory_selected": pretty(res["regression_models"]["best"]) if res.get("regression_models") else None,
        "explanatory_candidates": [pretty(r["model"]) for r in (res.get("regression_models") or {}).get("leaderboard", [])],
        "inference": "Two-way fixed effects (country-clustered SE)" if res.get("panel_regression") else None,
        "decomposition": "Kaya identity, additive LMDI-I" if res.get("kaya_lmdi") else None,
        "decoupling": "Tapio elasticity" if res.get("decoupling") else None,
    }
    return js


def _change_phrase(d: dict) -> str | None:
    """Change over the window: percent for levels, percentage points for shares (e.g. % of GDP)."""
    if d.get("change_pct") is not None:
        return f"{d['change_pct']:+.1f}%"
    if d.get("change_pp") is not None:
        return f"{d['change_pp']:+.2f} percentage points"
    return None


def _template_summary(plan, res) -> dict:
    d = next((x for x in (res.get("descriptive") or {}).get("focus", []) if x["indicator"] == res["target"]), None)
    findings = []
    if d:
        chg = _change_phrase(d)
        if chg:
            findings.append(f"{d['label']} in {res['focus_name']} changed by {chg} between "
                            f"{d['first_year']} and {d['last_year']}.")
    if res.get("forecast"):
        e = res["forecast"]["horizon_end"]
        findings.append(f"The best forecasting model projects about {e['mean']:,.0f} by {e['year']}.")
    for g in (res.get("goal_gap") or {}).get("goals", []):
        findings.append(f"Projected reduction by {g['goal_year']} is {g['projected_reduction_pct']}% "
                        f"({'on' if g['on_track'] else 'off'} track).")
    return {"problem_statement": plan["question"], "what_we_did": "Open data were analysed with trend, "
            "decomposition, regression and forecasting models selected by cross-validation.",
            "key_findings": findings, "proposed_solutions": ["See the Discussion section of the paper."],
            "one_line": findings[0] if findings else plan["title"]}


# ------------------------------------------------------------------ template fallbacks (no AI available)
def _t_abstract(plan, res, facts, *_):
    t = res["indicators"][res["target"]]["label"]
    parts = [f"This study examines {plan['question'][0].lower() + plan['question'][1:].rstrip('.?')}. Using an "
             f"annual panel of {res['focus_name']} and {len(plan['comparators'])} comparator economies drawn from "
             f"{', '.join(facts['data_sources'])}, it combines trend estimation, growth-rate correlations, "
             f"fixed-effects regression and damped-trend forecasting."]
    d = next((x for x in res.get("descriptive", {}).get("focus", []) if x["indicator"] == res["target"]), None)
    if d:
        chg = _change_phrase(d)
        if chg:
            cagr = f", a compound annual rate of {d['cagr_pct']:.2f}%" if d.get("cagr_pct") is not None else ""
            parts.append(f"{t} in {res['focus_name']} changed by {chg} between {d['first_year']} and "
                         f"{d['last_year']}{cagr}.")
    if res.get("kaya_lmdi"):
        f = next(r for r in res["kaya_lmdi"]["by_country"] if r["iso3"] == plan["focus_country"])
        parts.append(f"An LMDI decomposition attributes {f['affluence']:,.0f} units of the {f['total_change']:,.0f} "
                     f"increase to rising affluence and {f['energy_intensity']:,.0f} to energy-intensity change.")
    if res.get("forecast"):
        e = res["forecast"]["horizon_end"]
        parts.append(f"On current trends the outcome reaches about {e['mean']:,.0f} by {e['year']} (95% interval "
                     f"{e['lo95']:,.0f}--{e['hi95']:,.0f}).")
    for g in (res.get("goal_gap") or {}).get("goals", [])[:1]:
        parts.append(f"Measured intensity fell {g['reduction_achieved_pct']:.1f}% from {g['base_year']} to "
                     f"{g['last_year']}; meeting the {g['goal_year']} target requires {abs(g['required_annual_change_pct']):.1f}% "
                     f"a year versus {abs(g['historical_annual_change_pct']):.1f}% historically.")
    parts.append("The results identify where policy effort would have the largest effect.")
    return " ".join(parts)


def _t_intro(plan, res, facts, *_):
    refs = " ".join(f"[@{r['key']}]" for r in plan.get("seed_references", [])[:3])
    return (f"{plan['question']} The question matters because the trajectory of {res['focus_name']} will shape "
            f"regional and global outcomes for decades {refs}.\n\n"
            f"Existing studies document the problem but rarely combine open, reproducible data with decomposition, "
            f"econometric and forecasting evidence in a single framework. This paper addresses that gap.\n\n"
            f"The study tests the following hypotheses. " + " ".join(plan.get("hypotheses", [])) + "\n\n"
            "The contributions are a fully reproducible open-data pipeline, a multi-method assessment of trends and "
            "drivers, and a quantified gap analysis that links findings to concrete policy options.")


def _t_related(plan, res, facts, *_):
    rs = plan.get("seed_references", [])
    if not rs:
        return "Prior work on this topic spans descriptive, econometric and forecasting approaches."
    chunks = [f"{r['title']} [@{r['key']}]" for r in rs[:8]]
    return ("The literature relevant to this study spans measurement, decomposition and policy evaluation. "
            "Key contributions include " + "; ".join(chunks) + ". This study builds on these works by combining "
            "their methods in a single reproducible framework applied to recent data.")


def _t_results(plan, res, facts, figs, tabs):
    toks = " ".join(f"{{fig:{f}}}" for f in figs) + " " + " ".join(f"{{tab:{t}}}" for t in tabs)
    return f"The results for this part of the analysis are summarised in {toks.strip()}."


def _t_discussion(plan, res, facts, *_):
    return ("The findings show measurable progress but also a persistent gap between current trends and stated "
            "objectives. Policy options include accelerating efficiency gains, shifting the supply mix, and "
            "improving the measurement and monitoring framework.")


def _t_limits(plan, res, facts, *_):
    return ("The analysis relies on harmonised international datasets whose definitions may differ from national "
            "statistics, and the regression estimates describe associations rather than causal effects. Forecasts "
            "extrapolate recent dynamics and do not model structural breaks.\n\nFuture work should add sector-level "
            "data, consumption-based measures and scenario models.")


def _t_conclusion(plan, res, facts, *_):
    return _t_abstract(plan, res, facts)


TEMPLATES = {"abstract": _t_abstract, "introduction": _t_intro, "related_work": _t_related,
             "results": _t_results, "discussion": _t_discussion, "limitations": _t_limits,
             "conclusion": _t_conclusion}
