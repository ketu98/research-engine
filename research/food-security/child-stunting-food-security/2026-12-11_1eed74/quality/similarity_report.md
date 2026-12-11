# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **36.72%**, largest single source 22.88%, 22 close-paraphrase flag(s).

Words checked: 2990 · Sources compared: 54

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 684 | 22.88 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 680 | 22.74 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 429 | 14.35 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 414 | 13.85 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 402 | 13.44 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 383 | 12.81 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 383 | 12.81 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 382 | 12.78 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 373 | 12.47 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 362 | 12.11 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 355 | 11.87 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca | 354 | 11.84 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 309 | 10.33 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 294 | 9.83 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 289 | 9.67 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Sanitation, Income and Child Stunting in South Asia

The study investigates the factors explaining differences in child stunting prevalence across South Asian countries, focusing on India, Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, and Ethiopia.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (0.843): Sanitation Access and Income: Their Impact on Child Stunting in South Asia

This study investigates the factors explaining differences in child stunting prevalence across South Asian countries, focusing on India and comparing it with Bangladesh, Pakistan, Nepal, Indonesia, and Nigeria.
- **Paper:** focused on the determinants of stunting in children aged 6–23 months in India's highest nutritional burden states, specifically Uttar Pradesh, Bihar, and Jharkhand.
  - **ref:lavanya2026determinants — Determinants of stunting in children aged 6–23 months in India’s highest nutriti** (0.885): Determinants of stunting in children aged 6–23 months in India’s highest nutritional burden states (Uttar Pradesh, Bihar, and Jharkhand).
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
- **Paper:** illustrates the trends in stunting, undernourishment, basic sanitation services, and GDP per capita across South Asian countries from 2000 to 2023.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.891): illustrates the trends in stunting, undernourishment, sanitation services, and GDP per capita across South Asian countries from 2000 to 2023.
- **Paper:** Stunting prevalence decreased from 50.0% in 2000 to 32.8% in 2023, a reduction of 17.2 percentage points.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.816): Stunting prevalence, as shown, has significantly decreased from 50.0% in 2000 to 32.8% in 2023, a reduction of 17.2 percentage points.
- **Paper:** Specifically, the pooled correlation coefficients indicated a strong positive correlation between stunting and undernourishment (0.253), a moderate negative correlation between stunting and sanitation (-0.304), and a weak negative correlation between stunting and GDP per capita (-0.235) (Fig.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (0.959): The pooled correlation coefficients indicated a strong positive correlation between stunting and undernourishment (0.253), a moderate negative correlation between stunting and sanitation (-0.304), and a weak negative correlation between stunting and GDP per capita (-0.235).
- **Paper:** The model competition conducted for forecasting child stunting in South Asia revealed that the gradient-boosting autoregression model, selected based on mean MAPE over rolling-origin folds, outperformed other models.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.949): The model competition conducted for forecasting child stunting in South Asia revealed that the gradient-boosting autoregression model, selected based on the mean MAPE over rolling-origin folds, outperformed other models in terms of accuracy.
- **Paper:** Given the findings, the following concrete policy solutions are proposed:

1.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.835): Based on these findings, the following concrete policy solutions are proposed:

1.
