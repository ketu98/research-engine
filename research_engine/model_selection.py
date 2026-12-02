"""Model competition. Several forecasting and regression methods are fitted, each is evaluated
out-of-sample with time-series cross-validation, the best is selected, and every candidate's score
is recorded in analysis/model_selection.json (and in the paper, notebook and README).

Forecasting candidates (all on log values): naive drift, log-linear trend, Holt linear ETS(A,A,N),
damped ETS(A,Ad,N), auto-ARIMA (AIC grid, d=1 with drift), Theta, ridge autoregression on growth
rates, gradient-boosting autoregression, and an ensemble of the top three.
Evaluation: rolling-origin CV (expanding window), horizons 1..H, MAPE / RMSE / MASE on levels.

Regression candidates: pooled OLS, country fixed effects, country FE + country trends,
first-difference OLS, ridge, random forest, gradient boosting.
Evaluation: blocked time-series CV (train on earlier years, test on the next block), RMSE of log level."""
from __future__ import annotations

import itertools
import logging
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression, Ridge
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.exponential_smoothing.ets import ETSModel
from statsmodels.tsa.forecasting.theta import ThetaModel

log = logging.getLogger(__name__)
warnings.filterwarnings("ignore")


def _pidx(y, start):
    return pd.Series(y, index=pd.period_range(start=str(start), periods=len(y), freq="Y"))


# ---------------------------------------------------------------- forecasting models (log space)
class FModel:
    name = "base"
    family = ""
    native_pi = False

    def forecast(self, y: np.ndarray, h: int, start: int = 2000) -> np.ndarray:
        raise NotImplementedError

    def interval(self, y, h, start=2000, alpha=0.05):
        return None


class NaiveDrift(FModel):
    name, family = "naive_drift", "benchmark"

    def forecast(self, y, h, start=2000):
        d = (y[-1] - y[0]) / (len(y) - 1)
        return y[-1] + d * np.arange(1, h + 1)


class LogLinear(FModel):
    name, family = "log_linear_trend", "regression"

    def forecast(self, y, h, start=2000):
        t = np.arange(len(y))
        b = np.polyfit(t, y, 1)
        return np.polyval(b, np.arange(len(y), len(y) + h))


class _ETS(FModel):
    native_pi = True
    damped = False
    family = "exponential smoothing"

    def _fit(self, y, start):
        return ETSModel(_pidx(y, start), error="add", trend="add", damped_trend=self.damped).fit(disp=False)

    def forecast(self, y, h, start=2000):
        return np.asarray(self._fit(y, start).forecast(h))

    def interval(self, y, h, start=2000, alpha=0.05):
        sf = self._fit(y, start).get_prediction(start=len(y), end=len(y) + h - 1).summary_frame(alpha=alpha)
        return sf["pi_lower"].values, sf["pi_upper"].values


class Holt(_ETS):
    name = "holt_ets_AAN"


class DampedETS(_ETS):
    name, damped = "damped_ets_AAdN", True


class AutoARIMA(FModel):
    name, family, native_pi = "auto_arima", "ARIMA", True

    def _fit(self, y, start):
        best, best_aic = None, np.inf
        for p, q in itertools.product(range(3), range(3)):
            try:
                m = ARIMA(_pidx(y, start), order=(p, 1, q), trend="t").fit()
                if m.aic < best_aic:
                    best, best_aic = m, m.aic
            except Exception:
                continue
        self.order = best.model.order if best is not None else None
        return best

    def forecast(self, y, h, start=2000):
        return np.asarray(self._fit(y, start).forecast(h))

    def interval(self, y, h, start=2000, alpha=0.05):
        ci = self._fit(y, start).get_forecast(h).conf_int(alpha=alpha)
        return ci.iloc[:, 0].values, ci.iloc[:, 1].values


class Theta(FModel):
    name, family, native_pi = "theta", "Theta method", True

    def forecast(self, y, h, start=2000):
        return np.asarray(ThetaModel(_pidx(y, start), deseasonalize=False).fit().forecast(h))

    def interval(self, y, h, start=2000, alpha=0.05):
        pi = ThetaModel(_pidx(y, start), deseasonalize=False).fit().prediction_intervals(h, alpha=alpha)
        return pi["lower"].values, pi["upper"].values


class _LagML(FModel):
    """Recursive autoregression on annual log-growth rates with lag features."""
    lags = 3
    family = "machine learning"

    def make(self):
        raise NotImplementedError

    def forecast(self, y, h, start=2000):
        g = np.diff(y)
        L = min(self.lags, max(1, len(g) // 4))
        X = np.array([g[i - L:i] for i in range(L, len(g))])
        t = g[L:]
        m = self.make().fit(X, t)
        hist, out, last = list(g), [], y[-1]
        for _ in range(h):
            nxt = float(m.predict(np.array(hist[-L:]).reshape(1, -1))[0])
            hist.append(nxt)
            last += nxt
            out.append(last)
        return np.array(out)


class RidgeAR(_LagML):
    name = "ridge_autoregression"

    def make(self):
        return Ridge(alpha=1.0)


class GBMAR(_LagML):
    name = "gradient_boosting_autoregression"

    def make(self):
        return GradientBoostingRegressor(n_estimators=150, max_depth=2, learning_rate=0.05, subsample=0.8,
                                         random_state=0)


PRETTY = {"naive_drift": "Naive drift", "log_linear_trend": "Log-linear trend", "holt_ets_AAN": "Holt ETS(A,A,N)",
          "damped_ets_AAdN": "Damped ETS(A,Ad,N)", "auto_arima": "Auto-ARIMA", "theta": "Theta",
          "ridge_autoregression": "Ridge autoregression", "gradient_boosting_autoregression": "Gradient-boosting AR",
          "ensemble_top3": "Ensemble (top 3)", "pooled_ols": "Pooled OLS", "country_fixed_effects": "Country FE",
          "country_fe_with_trends": "Country FE + trends", "first_difference_ols": "First-difference OLS",
          "ridge_fe": "Ridge (FE)", "random_forest": "Random forest", "gradient_boosting": "Gradient boosting"}


def pretty(name: str) -> str:
    return PRETTY.get(name, name.replace("_", " "))


FORECASTERS = [NaiveDrift(), LogLinear(), Holt(), DampedETS(), AutoARIMA(), Theta(), RidgeAR(), GBMAR()]


def _metrics(actual, pred, scale):
    a, p = np.exp(actual), np.exp(pred)
    return {"mape": float(np.mean(np.abs(p - a) / a) * 100), "rmse": float(np.sqrt(np.mean((p - a) ** 2))),
            "mase": float(np.mean(np.abs(p - a)) / scale) if scale else None}


def forecast_competition(s: pd.Series, horizon: int, cv_h: int = 5, folds: int = 6) -> dict:
    """s: positive annual series indexed by year. Returns leaderboard, best model, forecast path."""
    s = s[s > 0].astype(float)
    y, start = np.log(s.values), int(s.index.min())
    n = len(y)
    folds = max(2, min(folds, n - 15))
    scale = float(np.mean(np.abs(np.diff(np.exp(y)))))
    rows, cv_preds = [], {}
    for m in FORECASTERS:
        errs, log_err = [], []
        for k in range(folds):
            cut = n - cv_h - k
            if cut < 10:
                break
            hh = min(cv_h, n - cut)
            try:
                p = m.forecast(y[:cut], hh, start)
            except Exception as e:
                log.debug("%s failed on fold %d: %s", m.name, k, e)
                continue
            errs.append(_metrics(y[cut:cut + hh], p, scale))
            log_err.append((y[cut:cut + hh] - p))
            cv_preds.setdefault(m.name, {})[k] = p
        if not errs:
            continue
        rows.append({"model": m.name, "family": m.family, "folds": len(errs),
                     "mape": round(float(np.mean([e["mape"] for e in errs])), 3),
                     "rmse": round(float(np.mean([e["rmse"] for e in errs])), 3),
                     "mase": round(float(np.mean([e["mase"] for e in errs])), 3),
                     "_log_err": log_err})
    rows.sort(key=lambda r: r["mape"])
    # ensemble of the three best, evaluated on the same folds
    top3 = [r["model"] for r in rows[:3]]
    ens_errs = []
    for k in range(folds):
        preds = [cv_preds.get(mn, {}).get(k) for mn in top3]
        if any(p is None for p in preds):
            continue
        cut = n - cv_h - k
        hh = len(preds[0])
        ens_errs.append(_metrics(y[cut:cut + hh], np.mean(preds, axis=0), scale))
    if ens_errs:
        rows.append({"model": "ensemble_top3", "family": "ensemble (" + ", ".join(top3) + ")", "folds": len(ens_errs),
                     "mape": round(float(np.mean([e["mape"] for e in ens_errs])), 3),
                     "rmse": round(float(np.mean([e["rmse"] for e in ens_errs])), 3),
                     "mase": round(float(np.mean([e["mase"] for e in ens_errs])), 3), "_log_err": None})
        rows.sort(key=lambda r: r["mape"])
    best = rows[0]["model"]
    by = {m.name: m for m in FORECASTERS}
    if best == "ensemble_top3":
        mean = np.mean([by[mn].forecast(y, horizon, start) for mn in top3], axis=0)
        lo, hi = _empirical_pi(rows, top3, mean, horizon)
        pi_method = "split-conformal (95th percentile of absolute rolling-origin CV errors of the ensemble members)"
    else:
        m = by[best]
        mean = m.forecast(y, horizon, start)
        pi = m.interval(y, horizon, start) if m.native_pi else None
        if pi is not None:
            lo, hi = pi
            pi_method = "model-based"
        else:
            lo, hi = _empirical_pi(rows, [best], mean, horizon)
            pi_method = "split-conformal (95th percentile of absolute rolling-origin CV errors)"
    years = np.arange(int(s.index.max()) + 1, int(s.index.max()) + 1 + horizon)
    path = pd.DataFrame({"year": years, "mean": np.exp(mean), "lo95": np.exp(lo), "hi95": np.exp(hi)})
    leaderboard = [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]
    for i, r in enumerate(leaderboard, 1):
        r["rank"] = i
    order = getattr(by["auto_arima"], "order", None)
    return {"leaderboard": leaderboard, "best": best, "selection_metric": "mean MAPE over rolling-origin folds",
            "cv": {"horizon": cv_h, "folds": folds, "scheme": "expanding window, rolling origin"},
            "ensemble_members": top3, "pi_method": pi_method, "path": path,
            "arima_order": list(order) if order else None}


def _empirical_pi(rows, members, mean, horizon):
    """Split-conformal interval: forecast +/- 95th percentile of absolute rolling-origin CV log errors,
    per horizon step (widened by sqrt(h/H) beyond the CV horizon H). Always contains the point forecast."""
    errs = [e for r in rows if r["model"] in members and r["_log_err"] for e in r["_log_err"]]
    H = max(len(e) for e in errs)
    q = [np.quantile(np.abs([e[j] for e in errs if len(e) > j]), 0.95) for j in range(H)]
    lo, hi = [], []
    for j in range(horizon):
        w = q[min(j, H - 1)] * (np.sqrt((j + 1) / H) if j >= H else 1.0)
        lo.append(mean[j] - w)
        hi.append(mean[j] + w)
    return np.array(lo), np.array(hi)


# ---------------------------------------------------------------- regression competition
def regression_competition(panel: pd.DataFrame, target: str, drivers: list[dict], folds: int = 3,
                           block: int = 4) -> dict | None:
    df = panel.reset_index()
    df = df[df[target] > 0].copy()
    df["y"] = np.log(df[target])
    feats = []
    for d in drivers:
        c = "x_" + d["id"]
        df[c] = df[d["id"]] if "%" in d.get("unit", "") else np.log(df[d["id"]].where(df[d["id"]] > 0))
        feats.append(c)
    df = df.dropna(subset=["y"] + feats).sort_values(["iso3", "year"])
    if len(df) < 60:
        return None
    df["y_lag"] = df.groupby("iso3")["y"].shift(1)
    for c in feats:
        df[c + "_lag"] = df.groupby("iso3")[c].shift(1)
    dummies = pd.get_dummies(df["iso3"], prefix="c", dtype=float)
    yrs = sorted(df["year"].unique())
    last = yrs[-1]

    def design(d, kind):
        X = d[feats].copy()
        if kind in ("fe", "fe_trend", "ml"):
            X = pd.concat([X, dummies.loc[d.index]], axis=1)
        if kind == "fe_trend":
            for c in dummies.columns:
                X[c + "_t"] = dummies.loc[d.index, c] * (d["year"] - yrs[0])
        if kind == "ml":
            X["year"] = d["year"]
        return X

    models = {
        "pooled_ols": ("linear", lambda: LinearRegression(), "pooled"),
        "country_fixed_effects": ("linear", lambda: LinearRegression(), "fe"),
        "country_fe_with_trends": ("linear", lambda: LinearRegression(), "fe_trend"),
        "first_difference_ols": ("linear", lambda: LinearRegression(), "fd"),
        "ridge_fe": ("regularised linear", lambda: Ridge(alpha=0.5), "fe"),
        "random_forest": ("machine learning", lambda: RandomForestRegressor(n_estimators=300, min_samples_leaf=2,
                                                                             random_state=0), "ml"),
        "gradient_boosting": ("machine learning", lambda: GradientBoostingRegressor(
            n_estimators=300, max_depth=3, learning_rate=0.05, subsample=0.8, random_state=0), "ml"),
    }
    rows = []
    fitted = {}
    for name, (family, make, kind) in models.items():
        rmses, maes = [], []
        for k in range(folds):
            test_end = last - k * block
            test_start = test_end - block + 1
            tr = df[df.year < test_start]
            te = df[(df.year >= test_start) & (df.year <= test_end)]
            if len(tr) < 40 or te.empty:
                continue
            if kind == "fd":
                trd = tr.dropna(subset=["y_lag"] + [c + "_lag" for c in feats])
                Xtr = (trd[feats].values - trd[[c + "_lag" for c in feats]].values)
                m = make().fit(Xtr, trd["y"] - trd["y_lag"])
                # multi-step: accumulate predicted changes from the last training year
                preds = []
                for iso, g in te.groupby("iso3"):
                    base = tr[tr.iso3 == iso].sort_values("year").tail(1)
                    if base.empty:
                        continue
                    yb, xb = base["y"].iloc[0], base[feats].values[0]
                    dX = g[feats].values - np.vstack([xb, g[feats].values[:-1]])
                    preds.append(pd.Series(yb + np.cumsum(m.predict(dX)), index=g.index))
                p = pd.concat(preds).reindex(te.index)
            else:
                m = make().fit(design(tr, kind), tr["y"])
                p = pd.Series(m.predict(design(te, kind)), index=te.index)
            ok = p.notna()
            e = np.exp(p[ok]) - np.exp(te.loc[ok, "y"])
            rmses.append(float(np.sqrt(np.mean((p[ok] - te.loc[ok, "y"]) ** 2))))
            maes.append(float(np.mean(np.abs(e) / np.exp(te.loc[ok, "y"])) * 100))
        if rmses:
            rows.append({"model": name, "family": family, "folds": len(rmses),
                         "rmse_log": round(float(np.mean(rmses)), 4), "mape": round(float(np.mean(maes)), 3)})
            fitted[name] = (make, kind)
    rows.sort(key=lambda r: r["rmse_log"])
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    best = rows[0]["model"]
    # driver importance from the best non-FD model (permutation importance on full data)
    imp_model = best if fitted[best][1] != "fd" else next(r["model"] for r in rows if fitted[r["model"]][1] != "fd")
    make, kind = fitted[imp_model]
    X = design(df, kind)
    m = make().fit(X, df["y"])
    pim = permutation_importance(m, X, df["y"], n_repeats=20, random_state=0, scoring="neg_mean_squared_error")
    imp = sorted([{"driver": c[2:], "importance": round(float(pim.importances_mean[list(X.columns).index(c)]), 5)}
                  for c in feats], key=lambda d: -d["importance"])
    return {"leaderboard": rows, "best": best, "selection_metric": "RMSE of log outcome, blocked time-series CV",
            "cv": {"folds": folds, "block_years": block, "scheme": "train on earlier years, test on next block"},
            "importance_model": imp_model, "permutation_importance": imp}
