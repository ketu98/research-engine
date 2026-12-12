# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **41.31%**, largest single source 29.91%, 21 close-paraphrase flag(s).

Words checked: 2922 · Sources compared: 57

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 874 | 29.91 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 829 | 28.37 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 704 | 24.09 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 440 | 15.06 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 433 | 14.82 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 423 | 14.48 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 400 | 13.69 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 397 | 13.59 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 396 | 13.55 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 395 | 13.52 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca | 390 | 13.35 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 369 | 12.63 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 363 | 12.42 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 362 | 12.39 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 354 | 12.11 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The analysis suggests that higher government health expenditure as a share of GDP is associated with a lower OOP share, supporting Hypothesis 1.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427** (0.81): The analysis indicates that higher government health expenditure as a share of GDP is indeed associated with a lower OOP share, supporting Hypothesis H1.
- **Paper:** The best forecasting model, a ridge autoregression, achieves an accuracy of 87.44%, outperforming a naive drift benchmark by 1.38 percentage points.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (0.81): The forecasting model, a ridge autoregression, achieved an accuracy of 87.44%, outperforming the naive drift benchmark by 1.38 percentage points.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is out-of-pocket expenditure (% of current health expenditure).
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (1.0): The outcome variable is out-of-pocket expenditure (% of current health expenditure).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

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
- **Paper:** illustrates the trends in out-of-pocket (OOP) expenditure as a percentage of current health expenditure (CHE) in India from 2000 to 2023.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427** (1.0): illustrates the trends in out-of-pocket (OOP) expenditure as a percentage of current health expenditure (CHE) in India from 2000 to 2023.
- **Paper:** Based on these findings, several concrete policy solutions can be proposed:
1.
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (1.0): Based on these findings, several concrete policy solutions can be proposed:

1.
- **Paper:** The study's data coverage spans from 2000 to 2023, encompassing seven countries, including India.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.893): The study's data coverage spans from 2000 to 2023, encompassing seven countries, including India and its peer economies.
- **Paper:** The out-of-pocket (OOP) expenditure in India has significantly decreased from 71.702% of current health expenditure in 2000 to 43.885% in 2023, a reduction of 27.82 percentage points.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (1.0): The out-of-pocket (OOP) expenditure in India has significantly decreased from 71.702% of current health expenditure in 2000 to 43.885% in 2023, a reduction of 27.82 percentage points.
