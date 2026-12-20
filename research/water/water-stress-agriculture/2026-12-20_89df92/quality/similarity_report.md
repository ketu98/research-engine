# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **39.32%**, largest single source 27.44%, 14 close-paraphrase flag(s).

Words checked: 1447 · Sources compared: 77

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 397 | 27.44 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 397 | 27.44 |
| own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6 | 393 | 27.16 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-16_86bb96 | 391 | 27.02 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 389 | 26.88 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 386 | 26.68 |
| own-paper:labour-economics/youth-unemployment/2026-12-17_4cb42f | 379 | 26.19 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 378 | 26.12 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 378 | 26.12 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 377 | 26.05 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 373 | 25.78 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 371 | 25.64 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6 | 370 | 25.57 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 369 | 25.5 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-18_ade66c | 369 | 25.5 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 196 country-year observations (1995--2022):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (0.828): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 231 country-year observations (1990--2022):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
- **Paper:** Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
- **Paper:** The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are split-conformal (95th percentile of absolute rolling-origin CV errors).
  - **own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6** (1.0): The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are split-conformal (95th percentile of absolute rolling-origin CV errors).
- **Paper:** The same competition selects the projection model for emissions intensity.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): The same competition selects the projection model for emissions intensity.
- **Paper:** The mean water stress level over this period was 64.706%, with a standard deviation of 2.839.
  - **own-paper:water/water-stress-agriculture/2026-12-16_542d29** (0.801): The mean water stress level across the countries was 64.706%, with a standard deviation of 2.839%.
