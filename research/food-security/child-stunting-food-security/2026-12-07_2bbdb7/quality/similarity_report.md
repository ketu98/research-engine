# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **26.75%**, largest single source 21.67%, 19 close-paraphrase flag(s).

Words checked: 3092 · Sources compared: 40

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 670 | 21.67 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 407 | 13.16 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 402 | 13.0 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 395 | 12.77 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 363 | 11.74 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 357 | 11.55 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 355 | 11.48 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 286 | 9.25 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 266 | 8.6 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 258 | 8.34 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 239 | 7.73 |
| own-paper:economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a | 45 | 1.46 |
| own-paper:water/water-stress-agriculture/2026-12-06_2b1e79 | 28 | 0.91 |
| own-paper:water/water-stress-agriculture/2026-12-03_f431b1 | 23 | 0.74 |
| ref:li2020factors — Factors Associated With Child Stunting, Wasting, and Underweight in 35 Low- and  | 15 | 0.49 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Child stunting, defined as a failure to achieve expected height-for-age, remains a critical public health issue, particularly in South Asia.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Child stunting, defined as a failure to achieve expected height-for-age, remains a critical public health issue, particularly in South Asia.
- **Paper:** examine factors associated with child stunting, wasting, and underweight in 35 low- and middle-income countries.
  - **ref:li2020factors — Factors Associated With Child Stunting, Wasting, and Underweight in 35 Low- and ** (0.928): Factors Associated With Child Stunting, Wasting, and Underweight in 35 Low- and Middle-Income Countries.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, Ethiopia) covering 2000--2023.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, Ethiopia) covering 2000--2023.
- **Paper:** The outcome variable is stunting prevalence (under-5, modeled estimate) (%).
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The outcome variable is stunting prevalence (under-5, modeled estimate) (%).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 161 country-year observations (2001--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 161 country-year observations (2001--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
- **Paper:** Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
- **Paper:** The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are split-conformal (95th percentile of absolute rolling-origin CV errors).
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are split-conformal (95th percentile of absolute rolling-origin CV errors).
- **Paper:** The same competition selects the projection model for emissions intensity.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The same competition selects the projection model for emissions intensity.
- **Paper:** This model was selected based on the RMSE of the log outcome using a blocked time-series cross-validation scheme.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): This model was selected based on the RMSE of the log outcome, using a blocked time-series cross-validation scheme.
- **Paper:** Over the period from 2000 to 2023, stunting prevalence in India decreased from 50.0% to 32.8%, a reduction of 17.2 percentage points.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Over the period from 2000 to 2023, stunting prevalence in India has decreased from 50.0% to 32.8%, a reduction of 17.2 percentage points.
