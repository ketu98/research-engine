# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **42.07%**, largest single source 26.91%, 21 close-paraphrase flag(s).

Words checked: 2995 · Sources compared: 68

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 806 | 26.91 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 792 | 26.44 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 782 | 26.11 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 697 | 23.27 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 468 | 15.63 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 465 | 15.53 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 432 | 14.42 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 420 | 14.02 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 411 | 13.72 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 411 | 13.72 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 406 | 13.56 |
| own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3 | 386 | 12.89 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 383 | 12.79 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6 | 383 | 12.79 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 381 | 12.72 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Out-of-Pocket Health Spending in India: Drivers, Evolution, and Policy Levers

This study examines the drivers and policy levers of out-of-pocket (OOP) health spending in India, using data from 2000 to 2023 for seven countries, including India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427** (0.885): Out-of-Pocket Health Spending in India: Drivers and Policy Implications

This study examines the drivers and policy levers of out-of-pocket (OOP) health spending in India, using data from 2000 to 2023 for seven countries, including India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
- **Paper:** This study differs from the existing literature by focusing specifically on the drivers and policy levers associated with OOPO health spending in India.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (0.827): This study differs from the existing literature by focusing specifically on the drivers and policy levers associated with out-of-pocket health spending in India.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is out-of-pocket expenditure (% of current health expenditure).
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969** (1.0): The outcome variable is out-of-pocket expenditure (% of current health expenditure).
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
- **Paper:** illustrates the trends in out-of-pocket (OOP) expenditure as a percentage of current health expenditure (CHE) from 2000 to 2023.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969** (0.858): illustrates the trends in out-of-pocket (OOP) expenditure as a percentage of current health expenditure (CHE) in India from 2000 to 2023.
- **Paper:** The data show a significant decline in OOP expenditure, from 71.702% in 2000 to 43.885% in 2023, representing a reduction of 27.82 percentage points.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969** (0.895): The figure shows a significant decline in OOP expenditure, from 71.702% in 2000 to 43.885% in 2023, representing a reduction of 27.82 percentage points.
- **Paper:** The ensemble model, combining ridge autoregression, naive drift, and theta methods, ranked second with a MAPE of 13.862%.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (0.839): The ensemble model, which combined ridge autoregression, naive drift, and theta methods, ranked second with a MAPE of 13.862%.
- **Paper:** The study's data coverage spans from 2000 to 2023, encompassing seven countries, including India.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969** (1.0): The study's data coverage spans from 2000 to 2023, encompassing seven countries, including India.
