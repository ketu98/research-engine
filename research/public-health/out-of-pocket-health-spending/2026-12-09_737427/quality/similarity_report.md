# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **31.98%**, largest single source 23.09%, 22 close-paraphrase flag(s).

Words checked: 2958 · Sources compared: 47

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 683 | 23.09 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 663 | 22.41 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 409 | 13.83 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 408 | 13.79 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 404 | 13.66 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 384 | 12.98 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 377 | 12.75 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 374 | 12.64 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 355 | 12.0 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 354 | 11.97 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 316 | 10.68 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 297 | 10.04 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 297 | 10.04 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 294 | 9.94 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 276 | 9.33 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The accuracy of the forecasting model, a ridge autoregression, is 87.44%, outperforming a naive drift benchmark by 1.38 percentage points.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (0.839): The forecasting model, a ridge autoregression, achieved an accuracy of 87.44%, outperforming the naive drift benchmark by 1.38 percentage points.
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
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.839): illustrates the trends in out-of-pocket (OOP) expenditure as a percentage of current health expenditure (CHE) in India and peer economies from 2000 to 2023.
- **Paper:** The data reveal a significant decline in OOP expenditure, from 71.702% in 2000 to 43.885% in 2023, indicating a reduction of 27.82 percentage points.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.842): The figure reveals a significant decline in OOP expenditure, from 71.702% in 2000 to 43.885% in 2023, indicating a reduction of 27.82 percentage points.
- **Paper:** Based on these findings, the following concrete solutions are proposed:

1.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00** (1.0): Based on these findings, the following concrete solutions are proposed:

1.
- **Paper:** This can be achieved through investments in education, infrastructure, and job creation, as suggested in .
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (0.896): This can be achieved through investments in education, infrastructure, and job creation.
- **Paper:** Additionally, the measurement of out-of-pocket expenditure as a percentage of current health expenditure might not fully reflect the financial burden on households, as it does not account for the quality or type of services received.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (0.926): Secondly, the measurement of out-of-pocket expenditure as a percentage of current health expenditure might not fully reflect the financial burden on households, as it does not account for the quality or type of services received.
- **Paper:** The analysis indicates that higher government health expenditure as a share of GDP is indeed associated with a lower OOP share, supporting Hypothesis H1.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.88): The analysis indicates that a higher current health expenditure as a share of GDP is indeed associated with a lower OOP share, supporting hypothesis H1.
