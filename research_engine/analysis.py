"""Statistical analysis. Produces a JSON-serialisable `results` dict (the only facts the writer may use)
and CSV tables. Each analysis is optional and degrades gracefully when data are missing."""
from __future__ import annotations

import logging
import math
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.tsa.exponential_smoothing.ets import ETSModel

log = logging.getLogger(__name__)
warnings.filterwarnings("ignore")


def r(x, n=3):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return None
    return round(float(x), n)


def to_panel(long: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    names = long.drop_duplicates("iso3").set_index("iso3")["country"].to_dict()
    panel = long.pivot_table(index=["iso3", "year"], columns="indicator", values="value", aggfunc="mean")
    return panel.sort_index(), names


def _is_share(ind: dict) -> bool:
    return "%" in ind.get("unit", "")


def _series(panel, iso, col):
    try:
        return panel.loc[iso, col].dropna()
    except KeyError:
        return pd.Series(dtype=float)


# ------------------------------------------------------------------ analyses
def descriptive(panel, plan, names, tables: Path):
    focus = plan["focus_country"]
    rows = []
    for ind in plan["indicators"]:
        s = _series(panel, focus, ind["id"])
        if len(s) < 2:
            continue
        y0, y1 = int(s.index.min()), int(s.index.max())
        v0, v1 = s.iloc[0], s.iloc[-1]
        cagr = (v1 / v0) ** (1 / (y1 - y0)) - 1 if v0 > 0 and v1 > 0 and not _is_share(ind) else None
        rows.append({"indicator": ind["id"], "label": ind["label"], "unit": ind.get("unit", ""),
                     "first_year": y0, "first_value": r(v0, 4), "last_year": y1, "last_value": r(v1, 4),
                     "change_pct": r(100 * (v1 / v0 - 1), 1) if v0 and not _is_share(ind) else None,
                     "change_pp": r(v1 - v0, 2) if _is_share(ind) else None,
                     "cagr_pct": r(100 * cagr, 2) if cagr is not None else None,
                     "mean": r(s.mean(), 4), "sd": r(s.std(), 4), "n": int(len(s))})
    pd.DataFrame(rows).to_csv(tables / "descriptive_focus.csv", index=False)
    target = target_id(plan)
    latest = []
    for iso in panel.index.get_level_values(0).unique():
        rec = {"iso3": iso, "country": names.get(iso, iso)}
        for ind in plan["indicators"]:
            s = _series(panel, iso, ind["id"])
            if len(s):
                rec[ind["id"]] = r(s.iloc[-1], 4)
                rec[ind["id"] + "_year"] = int(s.index[-1])
        latest.append(rec)
    latest_df = pd.DataFrame(latest).sort_values(target, ascending=False) if latest else pd.DataFrame()
    latest_df.to_csv(tables / "latest_by_country.csv", index=False)
    return {"focus": rows, "latest_by_country": latest_df.to_dict("records")}


def trend(panel, plan, names, tables):
    out = {}
    for iso in panel.index.get_level_values(0).unique():
        s = _series(panel, iso, target_id(plan))
        if len(s) < 6:
            continue
        X = sm.add_constant(s.index.values.astype(float))
        m = sm.OLS(s.values, X).fit(cov_type="HAC", cov_kwds={"maxlags": 2})
        ci = m.conf_int()[1]
        recent = s[s.index >= s.index.max() - 9]
        mr = sm.OLS(recent.values, sm.add_constant(recent.index.values.astype(float))).fit()
        out[iso] = {"country": names.get(iso, iso), "slope_per_year": r(m.params[1], 4),
                    "ci95": [r(ci[0], 4), r(ci[1], 4)], "p_value": r(m.pvalues[1], 5), "r2": r(m.rsquared, 3),
                    "recent10_slope": r(mr.params[1], 4), "years": [int(s.index.min()), int(s.index.max())]}
    pd.DataFrame(out).T.to_csv(tables / "trend.csv")
    return out


def correlation(panel, plan, names, tables):
    ids = [i["id"] for i in plan["indicators"] if i["id"] in panel.columns and i.get("role") in ("target", "driver")]
    shares = {i["id"] for i in plan["indicators"] if _is_share(i)}
    g = panel[ids].copy()
    for c in ids:  # growth rates (log-diff) or first differences for shares -> avoids spurious level correlation
        g[c] = g[c].groupby(level=0).diff() if c in shares else np.log(g[c].where(g[c] > 0)).groupby(level=0).diff()
    g = g.dropna(how="all")
    pooled = g.corr(min_periods=15)
    spear = g.corr(method="spearman", min_periods=15)
    pooled.to_csv(tables / "correlation_growth_pooled.csv")
    focus = g.loc[plan["focus_country"]] if plan["focus_country"] in g.index.get_level_values(0) else pd.DataFrame()
    fc = focus.corr(min_periods=10) if len(focus) else pd.DataFrame()
    t = target_id(plan)
    return {"method": "Pearson correlation of annual log-growth rates (first differences for % shares)",
            "pooled": {k: {kk: r(vv) for kk, vv in v.items()} for k, v in pooled.to_dict().items()},
            "focus_with_target": {c: r(fc.loc[c, t]) for c in fc.columns if c != t} if t in fc else {},
            "pooled_with_target": {c: r(pooled.loc[c, t]) for c in pooled.columns if c != t} if t in pooled else {},
            "spearman_pooled_with_target": {c: r(spear.loc[c, t]) for c in spear.columns if c != t} if t in spear else {},
            "n_obs": int(len(g))}


def panel_regression(panel, plan, names, tables):
    t = target_id(plan)
    drivers = [i for i in plan["indicators"] if i.get("role") == "driver" and i["id"] in panel.columns]
    if t not in panel.columns or not drivers:
        return None
    df = panel.reset_index()
    terms, labels = [], {}
    df["y"] = np.log(df[t].where(df[t] > 0))
    for d in drivers:
        name = f"x_{d['id']}"
        if _is_share(d):
            df[name] = df[d["id"]]
            labels[name] = f"{d['label']} (pp)"
        else:
            df[name] = np.log(df[d["id"]].where(df[d["id"]] > 0))
            labels[name] = f"log {d['label']}"
        terms.append(name)
    # drop drivers that are mechanically identical to the target's denominator set only if all-NaN
    df = df.dropna(subset=["y"] + terms)
    if len(df) < 30 or df["iso3"].nunique() < 3:
        return None
    formula = "y ~ " + " + ".join(terms) + " + C(iso3) + C(year)"
    m = smf.ols(formula, data=df).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(df["iso3"])[0]})
    coefs = []
    for name in terms:
        ci = m.conf_int().loc[name]
        coefs.append({"term": labels[name], "id": name[2:], "coef": r(m.params[name], 4),
                      "se": r(m.bse[name], 4), "p_value": r(m.pvalues[name], 4),
                      "ci95": [r(ci[0], 4), r(ci[1], 4)]})
    pd.DataFrame(coefs).to_csv(tables / "panel_regression.csv", index=False)
    fe_only = smf.ols("y ~ C(iso3) + C(year)", data=df).fit()
    within = 1 - m.ssr / fe_only.ssr  # share of variation left after fixed effects explained by drivers
    return {"model": f"two-way fixed effects OLS: log {t} on drivers, country and year effects; "
                     f"standard errors clustered by country",
            "dependent": f"log {t}", "coefficients": coefs, "n_obs": int(m.nobs),
            "n_countries": int(df['iso3'].nunique()), "years": [int(df.year.min()), int(df.year.max())],
            "r2_within": r(within, 3), "r2_overall": r(m.rsquared, 4), "note": "Few clusters: treat p-values as indicative."}


def _ets_forecast(s: pd.Series, h: int):
    y = pd.Series(np.log(s.values.astype(float)),
                  index=pd.period_range(start=str(int(s.index.min())), periods=len(s), freq="Y"))
    m = ETSModel(y, error="add", trend="add", damped_trend=True).fit(disp=False)
    pred = m.get_prediction(start=len(y), end=len(y) + h - 1)
    sf = pred.summary_frame(alpha=0.05)
    years = np.arange(s.index.max() + 1, s.index.max() + 1 + h)
    return pd.DataFrame({"year": years, "mean": np.exp(sf["mean"].values),
                         "lo95": np.exp(sf["pi_lower"].values), "hi95": np.exp(sf["pi_upper"].values)})


def forecast(panel, plan, names, tables, horizon: int = 10):
    from .model_selection import forecast_competition
    focus, t = plan["focus_country"], target_id(plan)
    s = _series(panel, focus, t)
    s = s[s > 0]
    if len(s) < 15:
        return None
    s.index = s.index.astype(int)
    comp = forecast_competition(s, horizon)
    fc = comp.pop("path")
    fc.to_csv(tables / "forecast.csv", index=False)
    pd.DataFrame({"year": s.index, "value": s.values}).to_csv(tables / "forecast_history.csv", index=False)
    pd.DataFrame(comp["leaderboard"]).to_csv(tables / "forecast_leaderboard.csv", index=False)
    end = fc.iloc[-1]
    lb = {r["model"]: r for r in comp["leaderboard"]}
    return {"model": comp["best"], "model_family": lb[comp["best"]]["family"],
            "selection": comp["selection_metric"], "cv": comp["cv"], "pi_method": comp["pi_method"],
            "leaderboard": comp["leaderboard"], "best_cv_mape_pct": lb[comp["best"]]["mape"],
            "candidates_tried": len(comp["leaderboard"]), "arima_order": comp["arima_order"],
            "last_observed": {"year": int(s.index.max()), "value": r(s.iloc[-1], 3)},
            "horizon_end": {"year": int(end.year), "mean": r(end["mean"], 2), "lo95": r(end.lo95, 2), "hi95": r(end.hi95, 2)},
            "path": [{k: (int(v) if k == "year" else r(v, 2)) for k, v in row.items()} for row in fc.to_dict("records")]}


def regression_models(panel, plan, names, tables):
    from .model_selection import regression_competition
    drivers = [i for i in plan["indicators"] if i.get("role") == "driver" and i["id"] in panel.columns]
    out = regression_competition(panel, target_id(plan), drivers)
    if out:
        pd.DataFrame(out["leaderboard"]).to_csv(tables / "regression_leaderboard.csv", index=False)
    return out


TAPIO = [  # (gdp_sign, co2_sign, lo, hi, label)
    (1, -1, None, None, "strong decoupling"), (1, 1, 0, 0.8, "weak decoupling"),
    (1, 1, 0.8, 1.2, "expansive coupling"), (1, 1, 1.2, None, "expansive negative decoupling"),
    (-1, -1, 1.2, None, "recessive decoupling"), (-1, -1, 0.8, 1.2, "recessive coupling"),
    (-1, -1, 0, 0.8, "weak negative decoupling"), (-1, 1, None, None, "strong negative decoupling")]


def tapio_class(dgdp, dco2):
    if dgdp == 0:
        return "undefined"
    e = dco2 / dgdp
    for gs, cs, lo, hi, lab in TAPIO:
        if np.sign(dgdp) == gs and np.sign(dco2) == cs:
            if lo is None or (e >= lo and (hi is None or e < hi)):
                return lab
    return "undefined"


def decoupling(panel, plan, names, tables, gdp_id="gdp", step=5):
    t = target_id(plan)
    if gdp_id not in panel.columns:
        return None
    rows = []
    for iso in panel.index.get_level_values(0).unique():
        d = panel.loc[iso, [t, gdp_id]].dropna()
        if len(d) < step + 1:
            continue
        yrs = list(range(int(d.index.min()), int(d.index.max()) + 1, step))
        if yrs[-1] != int(d.index.max()):
            yrs.append(int(d.index.max()))
        periods = list(zip(yrs[:-1], yrs[1:])) + [(int(d.index.min()), int(d.index.max()))]
        for a, b in periods:
            if a not in d.index or b not in d.index:
                continue
            dg = d.loc[b, gdp_id] / d.loc[a, gdp_id] - 1
            dc = d.loc[b, t] / d.loc[a, t] - 1
            rows.append({"iso3": iso, "country": names.get(iso, iso), "period": f"{a}-{b}",
                         "whole_window": (a, b) == periods[-1], "gdp_change_pct": r(100 * dg, 2),
                         "target_change_pct": r(100 * dc, 2), "elasticity": r(dc / dg if dg else np.nan, 3),
                         "tapio_class": tapio_class(dg, dc)})
    df = pd.DataFrame(rows)
    df.to_csv(tables / "decoupling_tapio.csv", index=False)
    return {"method": "Tapio (2005) elasticity e = %Δtarget / %ΔGDP over 5-year periods and the whole window",
            "rows": df.to_dict("records")}


def _logmean(a, b):
    return (a - b) / (math.log(a) - math.log(b)) if a != b else a


def kaya_lmdi(panel, plan, names, tables, ids=("population", "gdp", "energy")):
    t = target_id(plan)
    pop, gdp, en = ids
    if not all(c in panel.columns for c in (t, pop, gdp, en)):
        return None
    factors = {"population": "Population", "affluence": "Affluence (GDP per capita)",
               "energy_intensity": "Energy intensity of GDP", "carbon_intensity": "Carbon intensity of energy"}

    def decompose(d, a, b):
        C0, C1 = d.loc[a, t], d.loc[b, t]
        x0 = [d.loc[a, pop], d.loc[a, gdp] / d.loc[a, pop], d.loc[a, en] / d.loc[a, gdp], C0 / d.loc[a, en]]
        x1 = [d.loc[b, pop], d.loc[b, gdp] / d.loc[b, pop], d.loc[b, en] / d.loc[b, gdp], C1 / d.loc[b, en]]
        L = _logmean(C1, C0)
        eff = {k: L * math.log(v1 / v0) for k, v0, v1 in zip(factors, x0, x1)}
        return C0, C1, eff

    rows, focus_rows = [], []
    common_end = None
    for iso in panel.index.get_level_values(0).unique():
        d = panel.loc[iso, [t, pop, gdp, en]].dropna()
        if len(d) < 2:
            continue
        a, b = int(d.index.min()), int(d.index.max())
        C0, C1, eff = decompose(d, a, b)
        rows.append({"iso3": iso, "country": names.get(iso, iso), "start": a, "end": b, "target_start": r(C0, 2),
                     "target_end": r(C1, 2), "total_change": r(C1 - C0, 2), **{k: r(v, 2) for k, v in eff.items()},
                     "residual": r((C1 - C0) - sum(eff.values()), 6)})
        if iso == plan["focus_country"]:
            yrs = list(range(a, b + 1, 5))
            if yrs[-1] != b:
                yrs.append(b)
            for p0, p1 in zip(yrs[:-1], yrs[1:]):
                if p0 in d.index and p1 in d.index:
                    _, _, e2 = decompose(d, p0, p1)
                    focus_rows.append({"period": f"{p0}-{p1}", **{k: r(v, 2) for k, v in e2.items()},
                                       "total_change": r(d.loc[p1, t] - d.loc[p0, t], 2)})
            common_end = b
    df = pd.DataFrame(rows)
    df.to_csv(tables / "kaya_lmdi_by_country.csv", index=False)
    pd.DataFrame(focus_rows).to_csv(tables / "kaya_lmdi_focus_periods.csv", index=False)
    return {"method": "Additive LMDI-I decomposition of the Kaya identity C = P·(G/P)·(E/G)·(C/E) (Ang, 2005)",
            "factors": factors, "by_country": df.to_dict("records"), "focus_periods": focus_rows,
            "focus_end_year": common_end}


def goal_gap(panel, plan, names, tables, gdp_id="gdp"):
    goals = plan.get("goals") or ([plan["goal"]] if plan.get("goal") else [])
    out = [x for x in (_goal_gap_one(panel, plan, g, tables, gdp_id) for g in goals) if x]
    return {"goals": out, "official_benchmarks": plan.get("official_benchmarks", [])} if out else None


def _goal_gap_one(panel, plan, g, tables, gdp_id):
    t = target_id(plan)
    if g.get("metric") != "intensity" or gdp_id not in panel.columns:
        return None
    d = panel.loc[plan["focus_country"], [t, gdp_id]].dropna()
    inten = (d[t] * 1e9 / d[gdp_id]).rename("intensity")  # kg per int-$ when target in Mt
    base_y = g["base_year"]
    if base_y not in inten.index:
        return None
    base = inten.loc[base_y]
    goal_val = base * (1 - g["reduction"])
    last_y = int(inten.index.max())
    achieved = 1 - inten.loc[last_y] / base
    # projection: best model from the forecasting competition, applied to log intensity
    from .model_selection import forecast_competition
    comp = forecast_competition(inten, g["year"] - last_y)
    fc = comp["path"]
    proj = fc[fc.year == g["year"]].iloc[0]
    # required annual decline from last year to meet goal
    req = (goal_val / inten.loc[last_y]) ** (1 / (g["year"] - last_y)) - 1
    hist_rate = (inten.loc[last_y] / base) ** (1 / (last_y - base_y)) - 1
    # absolute emissions in goal year if goal met exactly and GDP grows at its recent 10-year CAGR
    gd = d[gdp_id]
    gdp_cagr = (gd.iloc[-1] / gd.loc[gd.index >= last_y - 10].iloc[0]) ** (1 / 10) - 1
    gdp_goal = gd.iloc[-1] * (1 + gdp_cagr) ** (g["year"] - last_y)
    co2_if_met = goal_val * gdp_goal / 1e9
    co2_proj = proj["mean"] * gdp_goal / 1e9
    pd.DataFrame({"year": inten.index, "intensity": inten.values}).to_csv(tables / "intensity_history.csv", index=False)
    fc.to_csv(tables / f"intensity_forecast_{g['year']}.csv", index=False)
    return {"description": g["description"], "unit": "kg CO2 per int-$ (PPP)",
            "base_year": base_y, "base_value": r(base, 4), "goal_year": g["year"], "goal_value": r(goal_val, 4),
            "last_year": last_y, "last_value": r(inten.loc[last_y], 4), "reduction_achieved_pct": r(100 * achieved, 1),
            "historical_annual_change_pct": r(100 * hist_rate, 2), "required_annual_change_pct": r(100 * req, 2),
            "projected_goal_year": {"mean": r(proj["mean"], 4), "lo95": r(proj.lo95, 4), "hi95": r(proj.hi95, 4)},
            "projected_reduction_pct": r(100 * (1 - proj["mean"] / base), 1),
            "projection_model": comp["best"],
            "projection_leaderboard": [{k: x[k] for k in ("model", "mape", "rank")} for x in comp["leaderboard"]],
            "on_track": bool(proj["mean"] <= goal_val),
            "gdp_cagr_recent10_pct": r(100 * gdp_cagr, 2),
            "target_in_goal_year_if_goal_met": r(co2_if_met, 1), "target_in_goal_year_projected": r(co2_proj, 1),
            "target_last_year": r(d[t].iloc[-1], 1)}


def accuracy_summary(res) -> dict | None:
    """Accuracy = 100% - MAPE in out-of-sample cross-validation, for the selected models and their baselines."""
    from .model_selection import pretty
    out = {"definition": "Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years "
                         "in cross-validation"}
    f = res.get("forecast")
    if f:
        lb = {r["model"]: r for r in f["leaderboard"]}
        out["forecast"] = {"model": pretty(f["model"]), "model_id": f["model"], "mape_pct": f["best_cv_mape_pct"],
                           "accuracy_pct": r(100 - f["best_cv_mape_pct"], 2)}
        if "naive_drift" in lb:
            out["forecast_benchmark"] = {"model": "Naive drift", "accuracy_pct": r(100 - lb["naive_drift"]["mape"], 2)}
            out["forecast_gain_over_benchmark_pp"] = r(lb["naive_drift"]["mape"] - f["best_cv_mape_pct"], 2)
    g = res.get("regression_models")
    if g:
        lb = {x["model"]: x for x in g["leaderboard"]}
        b = lb[g["best"]]
        out["explanatory"] = {"model": pretty(g["best"]), "model_id": g["best"], "mape_pct": b["mape"],
                              "accuracy_pct": r(100 - b["mape"], 2)}
        if "pooled_ols" in lb:
            out["explanatory_benchmark"] = {"model": "Pooled OLS", "accuracy_pct": r(100 - lb["pooled_ols"]["mape"], 2)}
    return out if len(out) > 1 else None


def attach_previous(res: dict, prev: dict | None) -> None:
    """Compare with the previous study of the same topic: as reported, and re-scored under today's identical CV."""
    if not prev or not res.get("accuracy") or not res.get("forecast"):
        return
    from .model_selection import pretty
    lb = {x["model"]: x for x in res["forecast"]["leaderboard"]}
    rec = {"date": prev.get("date"), "model": pretty(prev.get("model", "")), "model_id": prev.get("model"),
           "reported_accuracy_pct": prev.get("accuracy_reported_pct"), "reported_method": prev.get("reported_method"),
           "note": prev.get("note")}
    if prev.get("model") in lb:
        rec["same_test_accuracy_pct"] = r(100 - lb[prev["model"]]["mape"], 2)
        rec["improvement_same_test_pp"] = r(res["accuracy"]["forecast"]["accuracy_pct"] - rec["same_test_accuracy_pct"], 2)
    if rec.get("reported_accuracy_pct") is not None:
        rec["improvement_vs_reported_pp"] = r(res["accuracy"]["forecast"]["accuracy_pct"] - rec["reported_accuracy_pct"], 2)
    res["accuracy"]["previous_study"] = rec


def target_id(plan) -> str:
    return next(i["id"] for i in plan["indicators"] if i.get("role") == "target")


def run_all(long: pd.DataFrame, plan: dict, run: Path, horizon: int = 10) -> tuple[dict, pd.DataFrame, dict]:
    panel, names = to_panel(long)
    panel.reset_index().to_csv(run / "data" / "processed" / "panel.csv", index=False)
    tables = run / "analysis" / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    res = {"focus_country": plan["focus_country"], "focus_name": names.get(plan["focus_country"]),
           "countries": names, "target": target_id(plan),
           "indicators": {i["id"]: {"label": i["label"], "unit": i.get("unit", "")} for i in plan["indicators"]
                          if i["id"] in panel.columns},
           "coverage": {c: {"countries": int(panel[c].dropna().index.get_level_values(0).nunique()),
                            "years": [int(panel[c].dropna().index.get_level_values(1).min()),
                                      int(panel[c].dropna().index.get_level_values(1).max())],
                            "obs": int(panel[c].notna().sum())} for c in panel.columns}}
    steps = {"descriptive": descriptive, "trend": trend, "correlation": correlation,
             "panel_regression": panel_regression, "decoupling": decoupling, "kaya_lmdi": kaya_lmdi,
             "goal_gap": goal_gap, "regression_models": regression_models}
    for name in plan["analyses"]:
        try:
            if name == "forecast":
                res[name] = forecast(panel, plan, names, tables, horizon)
            elif name in steps:
                res[name] = steps[name](panel, plan, names, tables)
            if res.get(name) is None:
                log.info("Analysis %s skipped (insufficient data)", name)
        except Exception as e:
            log.exception("Analysis %s failed: %s", name, e)
            res[name] = None
    if "regression_models" not in plan["analyses"] and "panel_regression" in plan["analyses"]:
        try:
            res["regression_models"] = regression_models(panel, plan, names, tables)
        except Exception as e:
            log.exception("regression competition failed: %s", e)
    res["accuracy"] = accuracy_summary(res)
    ms = {"forecasting": {k: (res.get("forecast") or {}).get(k) for k in ("model", "selection", "cv", "pi_method",
                                                                           "leaderboard", "arima_order")},
          "regression": res.get("regression_models"),
          "inference_model": (res.get("panel_regression") or {}).get("model"),
          "goal_projection": [{k: g.get(k) for k in ("goal_year", "projection_model", "projection_leaderboard")}
                              for g in (res.get("goal_gap") or {}).get("goals", [])]}
    import json as _json
    (run / "analysis" / "model_selection.json").write_text(_json.dumps(ms, indent=2, default=float), encoding="utf-8")
    res["model_selection_file"] = "analysis/model_selection.json"
    return res, panel, names
