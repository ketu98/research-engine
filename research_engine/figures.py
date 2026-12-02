"""Publication figures (IEEE/Springer print style): 300-dpi PNG + vector PDF.

Conventions: serif type matching the paper, one y-axis per chart, focus country highlighted in blue,
comparators muted grey with direct end-labels, recessive grid, colour never the only identity cue."""
from __future__ import annotations

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

log = logging.getLogger(__name__)

COL_W, PAGE_W = 3.5, 7.16  # IEEE column / page width (inches)
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
FOCUS, MUTED, TEXT, TEXT2, GRID = "#257de0", "#a3a3a3", "#191919", "#666666", "#e6e6e6"
DIVERGING = LinearSegmentedColormap.from_list("div", ["#ec4647", "#f3f3f3", "#257de0"])

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "TeX Gyre Termes", "Liberation Serif", "Nimbus Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "axes.edgecolor": "#8a8a8a",
    "axes.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True, "xtick.color": TEXT2,
    "ytick.color": TEXT2, "axes.labelcolor": TEXT, "lines.linewidth": 1.2, "savefig.dpi": 300,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02, "legend.frameon": False,
})


def tex(label: str) -> str:
    """Make a plain label safe for matplotlib mathtext and typeset CO2 with a subscript."""
    import re
    label = label.replace("$", r"\$")
    return re.sub(r"\bCO2\b", r"CO$_2$", label)


def _save(fig, out: Path, fid: str) -> dict:
    for ax in fig.axes:
        lines = [l for l in ax.get_lines() if len(l.get_xdata())]
        if lines and ax.get_xlabel() == "Year":  # no year ticks beyond the data
            xmax = max(float(np.nanmax(np.asarray(l.get_xdata(), dtype=float))) for l in lines)
            ax.set_xticks([t for t in ax.get_xticks() if ax.get_xlim()[0] <= t <= xmax])  # typeset every label consistently
        ax.set_xlabel(tex(ax.get_xlabel()) if "$" not in ax.get_xlabel() else ax.get_xlabel())
        ax.set_ylabel(tex(ax.get_ylabel()) if "$_" not in ax.get_ylabel() else ax.get_ylabel())
    out.mkdir(parents=True, exist_ok=True)
    png, pdf = out / f"{fid}.png", out / f"{fid}.pdf"
    fig.savefig(png)
    fig.savefig(pdf)
    plt.close(fig)
    return {"id": fid, "png": str(png), "pdf": str(pdf)}


def _label_ends(ax, items, fmt="{name}"):
    """Direct labels at line ends, nudged apart to avoid collisions."""
    if not items:
        return
    items = sorted(items, key=lambda t: t[1])
    lo, hi = ax.get_ylim()
    log_scale = ax.get_yscale() == "log"
    tr = (lambda v: np.log10(v)) if log_scale else (lambda v: v)
    inv = (lambda v: 10 ** v) if log_scale else (lambda v: v)
    span = tr(hi) - tr(lo)
    min_gap = span * 0.055
    placed = []
    for x, y, name, color, bold in items:
        ty = tr(y)
        if placed and ty - placed[-1] < min_gap:
            ty = placed[-1] + min_gap
        placed.append(ty)
        ax.annotate(fmt.format(name=name), xy=(x, y), xytext=(x + 0.6, inv(ty)), fontsize=6.5, color=TEXT,
                    fontweight="bold" if bold else "normal", va="center",
                    arrowprops=None)


def fig_target_trends(panel, res, plan, out):
    t, focus, names = res["target"], plan["focus_country"], res["countries"]
    fig, ax = plt.subplots(figsize=(COL_W, 2.45))
    ends = []
    for iso in panel.index.get_level_values(0).unique():
        s = panel.loc[iso, t].dropna()
        if s.empty:
            continue
        is_f = iso == focus
        ax.plot(s.index, s.values, color=FOCUS if is_f else MUTED, lw=2 if is_f else 1, zorder=3 if is_f else 2)
        ends.append((s.index[-1], s.values[-1], names.get(iso, iso), FOCUS if is_f else MUTED, is_f))
    ax.set_xlim(right=max(e[0] for e in ends))
    vals = panel[t].dropna()
    if vals.max() / max(vals[vals > 0].min(), 1e-9) > 50:
        from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter
        ax.set_yscale("log")
        ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0)))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
        ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_xlim(right=ax.get_xlim()[1] + 7)
    _label_ends(ax, ends)
    ax.set_ylabel(f"{res['indicators'][t]['label']} ({res['indicators'][t]['unit']})")
    ax.set_xlabel("Year")
    return {**_save(fig, out, "fig_target_trends"),
            "caption": f"{res['indicators'][t]['label']} by country, {int(vals.index.get_level_values(1).min())}"
                       f"--{int(vals.index.get_level_values(1).max())}. The focus country is highlighted"
                       f"{'; logarithmic scale' if ax.get_yscale() == 'log' else ''}.", "wide": False}


def fig_indexed(panel, res, plan, out, base_year=None):
    focus, t = plan["focus_country"], res["target"]
    cols = [c for c in [t, "gdp", "population", "energy"] if c in panel.columns]
    d = panel.loc[focus, cols].dropna()
    if len(d) < 5 or len(cols) < 2:
        return None
    base_year = base_year or int(d.index.min())
    idx = 100 * d / d.loc[base_year]
    fig, ax = plt.subplots(figsize=(COL_W, 2.45))
    ends = []
    for i, c in enumerate(cols):
        ax.plot(idx.index, idx[c], color=SERIES[i], lw=1.8 if c == t else 1.2)
        ends.append((idx.index[-1], idx[c].iloc[-1], res["indicators"][c]["label"].split(" (")[0], SERIES[i], c == t))
    ax.axhline(100, color="#8a8a8a", lw=0.6)
    ax.set_xlim(right=ax.get_xlim()[1] + 12)
    _label_ends(ax, ends)
    ax.set_ylabel(f"Index ({base_year} = 100)")
    ax.set_xlabel("Year")
    return {**_save(fig, out, "fig_indexed_growth"),
            "caption": f"{res['focus_name']}: {res['indicators'][t]['label']}, GDP, population and primary energy "
                       f"indexed to {base_year} = 100 (years with complete data). A widening gap between GDP and the "
                       f"target indicates relative decoupling.", "wide": False}


def fig_kaya(res, out):
    k = res.get("kaya_lmdi")
    if not k:
        return None
    df = pd.DataFrame(k["by_country"]).sort_values("total_change")
    factors = list(k["factors"])
    fig, ax = plt.subplots(figsize=(PAGE_W, 2.6))
    y = np.arange(len(df))
    pos_left, neg_left = np.zeros(len(df)), np.zeros(len(df))
    for i, f in enumerate(factors):
        v = df[f].values
        left = np.where(v >= 0, pos_left, neg_left)
        ax.barh(y, v, left=left, color=SERIES[i], height=0.62, edgecolor="white", linewidth=0.8,
                label=k["factors"][f])
        pos_left += np.where(v >= 0, v, 0)
        neg_left += np.where(v < 0, v, 0)
    ax.scatter(df["total_change"], y, marker="D", s=22, color=TEXT, zorder=5, label="Net change",
               edgecolor="white", linewidth=0.8)
    for yi, tc in zip(y, df["total_change"]):
        ax.annotate(f"{tc:+,.0f}", (tc, yi), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=6.5,
                    color=TEXT)
    ax.set_yticks(y, df["country"])
    ax.axvline(0, color="#8a8a8a", lw=0.6)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel(f"Contribution to change in {res['indicators'][res['target']]['label']} "
                  f"({res['indicators'][res['target']]['unit']})")
    ax.legend(ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.16), handlelength=1.2, columnspacing=1.2)
    a, b = int(df.start.min()), int(df.end.max())
    return {**_save(fig, out, "fig_kaya_lmdi"),
            "caption": f"Additive LMDI decomposition of the change in {res['indicators'][res['target']]['label']} "
                       f"between {a} and {b} into population, affluence, energy-intensity and carbon-intensity "
                       f"effects. Diamonds mark the net change.", "wide": True}


def fig_forecast(res, out, tables: Path):
    f = res.get("forecast")
    if not f:
        return None
    hist = pd.read_csv(tables / "forecast_history.csv")
    fc = pd.read_csv(tables / "forecast.csv")
    fig, ax = plt.subplots(figsize=(COL_W, 2.45))
    ax.plot(hist.year, hist.value, color=FOCUS, lw=1.6, label="Observed")
    ax.fill_between(fc.year, fc.lo95, fc.hi95, color=FOCUS, alpha=0.15, lw=0, label="95% prediction interval")
    ax.plot(fc.year, fc["mean"], color=FOCUS, lw=1.6, ls=(0, (4, 2)), label="Forecast (best model)")
    e = f["horizon_end"]
    ax.annotate(f"{e['mean']:,.0f}", (e["year"], e["mean"]), xytext=(4, 0), textcoords="offset points",
                fontsize=6.5, va="center", color=TEXT)
    t = res["target"]
    ax.set_ylabel(f"{res['indicators'][t]['label']} ({res['indicators'][t]['unit']})")
    ax.set_xlabel("Year")
    ax.legend(loc="upper left")
    from .model_selection import pretty
    return {**_save(fig, out, "fig_forecast"),
            "caption": f"{res['focus_name']}: observed {res['indicators'][t]['label']} and forecast to {e['year']} "
                       f"from the best model in the forecasting competition ({pretty(f['model'])}), with 95% "
                       f"prediction interval.", "wide": False}


def fig_models(res, out):
    f, g = res.get("forecast"), res.get("regression_models")
    if not f:
        return None
    from .model_selection import pretty
    panels = [("Forecasting models", f["leaderboard"], "mape", "Cross-validated MAPE (%)", f["model"])]
    if g:
        panels.append(("Explanatory models", g["leaderboard"], "rmse_log", "Cross-validated RMSE (log outcome)",
                       g["best"]))
    fig, axes = plt.subplots(1, len(panels), figsize=(PAGE_W, 2.5))
    axes = np.atleast_1d(axes)
    for ax, (title, lb, key, xl, best) in zip(axes, panels):
        lb = sorted(lb, key=lambda r: -r[key])
        yy = np.arange(len(lb))
        vals = [r[key] for r in lb]
        cols = [FOCUS if r["model"] == best else MUTED for r in lb]
        ax.hlines(yy, 0, vals, color=GRID, lw=1.2)
        ax.scatter(vals, yy, color=cols, s=28, zorder=3, edgecolor="white", linewidth=0.8)
        for yi, v, rr in zip(yy, vals, lb):
            ax.annotate(f"{v:.2f}" if key == "mape" else f"{v:.3f}", (v, yi), xytext=(4, 0),
                        textcoords="offset points", va="center", fontsize=6.5, color=TEXT,
                        fontweight="bold" if rr["model"] == best else "normal")
        ax.set_yticks(yy, [pretty(r["model"]) for r in lb])
        ax.grid(axis="y", visible=False)
        ax.set_xlim(0, max(vals) * 1.22)
        ax.set_xlabel(xl)
        ax.set_title(title, loc="left", fontsize=8, color=TEXT)
    fig.tight_layout(w_pad=3)
    return {**_save(fig, out, "fig_model_competition"),
            "caption": "Model competition. Left: out-of-sample error of each forecasting method under rolling-origin "
                       "cross-validation. Right: error of each explanatory model under blocked time-series "
                       "cross-validation. The selected (best) model is highlighted; lower is better.", "wide": True}


def fig_goal_gap(res, out, tables: Path):
    gg = res.get("goal_gap")
    if not gg:
        return None
    hist = pd.read_csv(tables / "intensity_history.csv")
    fig, ax = plt.subplots(figsize=(COL_W, 2.45))
    ax.plot(hist.year, hist.intensity, color=FOCUS, lw=1.6, label="Observed (this study)")
    last = gg["goals"][-1]
    fc = pd.read_csv(tables / f"intensity_forecast_{last['goal_year']}.csv")
    ax.fill_between(fc.year, fc.lo95, fc.hi95, color=FOCUS, alpha=0.15, lw=0)
    ax.plot(fc.year, fc["mean"], color=FOCUS, lw=1.4, ls=(0, (4, 2)), label="Trend projection")
    for i, g in enumerate(gg["goals"]):
        c = SERIES[1] if i == 0 else SERIES[6]
        ax.plot([g["base_year"], g["goal_year"]], [g["base_value"], g["goal_value"]], color=c, lw=1, ls=":")
        ax.scatter([g["goal_year"]], [g["goal_value"]], color=c, s=26, zorder=5, edgecolor="white", linewidth=0.8,
                   label=f"Target: -{round(100 * (1 - g['goal_value'] / g['base_value']))}% by {g['goal_year']}")
    ax.set_ylabel(f"CO2 intensity of GDP ({gg['goals'][0]['unit']})")
    ax.set_xlabel("Year")
    ax.legend(loc="upper right")
    return {**_save(fig, out, "fig_goal_gap"),
            "caption": f"{res['focus_name']}: fossil CO2 intensity of PPP GDP, trend projection (95% interval) and "
                       f"straight-line paths to the national intensity targets (base year {gg['goals'][0]['base_year']}).",
            "wide": False}


def fig_correlation(res, out):
    c = res.get("correlation")
    if not c or not c.get("pooled"):
        return None
    m = pd.DataFrame(c["pooled"]).astype(float)
    labels = [res["indicators"].get(i, {}).get("label", i).split(" (")[0] for i in m.columns]
    fig, ax = plt.subplots(figsize=(COL_W, 3.0))
    im = ax.imshow(m.values, cmap=DIVERGING, vmin=-1, vmax=1)
    ax.set_xticks(range(len(m)), labels, rotation=40, ha="right")
    ax.set_yticks(range(len(m)), labels)
    ax.grid(False)
    for i in range(len(m)):
        for j in range(len(m)):
            v = m.values[i, j]
            if not np.isnan(v):
                ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=6, color=TEXT)
    cb = fig.colorbar(im, ax=ax, fraction=0.045, pad=0.03)
    cb.ax.tick_params(labelsize=6)
    cb.outline.set_visible(False)
    return {**_save(fig, out, "fig_correlation"),
            "caption": "Pearson correlations of annual growth rates (log-differences; first differences for "
                       "percentage shares), pooled across countries.", "wide": False}


def fig_decoupling(res, plan, out):
    d = res.get("decoupling")
    if not d:
        return None
    df = pd.DataFrame(d["rows"])
    df = df[~df.whole_window]
    if df.empty:
        return None
    fig, ax = plt.subplots(figsize=(COL_W, 2.6))
    xs = np.linspace(min(0, df.gdp_change_pct.min()) - 5, df.gdp_change_pct.max() + 5, 50)
    for e, ls in ((0.8, ":"), (1.2, "--")):
        ax.plot(xs, e * xs, color="#8a8a8a", lw=0.7, ls=ls)
        xl = xs[0] + 0.12 * (xs[-1] - xs[0])
        ax.annotate(f"e = {e}", (xl, e * xl), xytext=(2, -8 if e == 0.8 else 4), textcoords="offset points",
                    fontsize=6, color=TEXT2)
    ax.axhline(0, color="#8a8a8a", lw=0.6)
    other = df[df.iso3 != plan["focus_country"]]
    foc = df[df.iso3 == plan["focus_country"]]
    ax.scatter(other.gdp_change_pct, other.target_change_pct, s=12, color=MUTED, label="Comparators",
               edgecolor="white", linewidth=0.5)
    ax.scatter(foc.gdp_change_pct, foc.target_change_pct, s=22, color=FOCUS, label=res["focus_name"],
               edgecolor="white", linewidth=0.8, zorder=4)
    for _, rw in foc.iterrows():
        ax.annotate(rw.period.replace("-", "–")[2:].replace("–20", "–").replace("–19", "–"), (rw.gdp_change_pct,
                    rw.target_change_pct), xytext=(3, 2), textcoords="offset points", fontsize=5.5, color=TEXT)
    ax.set_xlabel("GDP change over period (%)")
    ax.set_ylabel(f"{res['indicators'][res['target']]['label']} change (%)")
    ax.legend(loc="upper left")
    return {**_save(fig, out, "fig_decoupling"),
            "caption": "Tapio decoupling map: GDP growth versus emissions growth over five-year periods. Points "
                       "below the e = 0.8 line show relative (weak) decoupling; points below zero show absolute "
                       "(strong) decoupling.", "wide": False}


def make_all(panel, res, plan, run: Path) -> list[dict]:
    out, tables = run / "figures", run / "analysis" / "tables"
    figs = []
    for fn, args in [(fig_target_trends, (panel, res, plan, out)), (fig_indexed, (panel, res, plan, out)),
                     (fig_decoupling, (res, plan, out)), (fig_kaya, (res, out)),
                     (fig_correlation, (res, out)), (fig_models, (res, out)), (fig_forecast, (res, out, tables)),
                     (fig_goal_gap, (res, out, tables))]:
        try:
            f = fn(*args)
            if f:
                figs.append(f)
        except Exception as e:
            log.exception("Figure %s failed: %s", fn.__name__, e)
    return figs
