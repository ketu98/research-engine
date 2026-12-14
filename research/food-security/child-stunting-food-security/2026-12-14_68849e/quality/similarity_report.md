# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **40.1%**, largest single source 24.28%, 25 close-paraphrase flag(s).

Words checked: 2990 · Sources compared: 61

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 726 | 24.28 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 665 | 22.24 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 634 | 21.2 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 457 | 15.28 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 450 | 15.05 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 448 | 14.98 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 441 | 14.75 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 429 | 14.35 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 422 | 14.11 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 405 | 13.55 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26 | 403 | 13.48 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 396 | 13.24 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 391 | 13.08 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca | 374 | 12.51 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 371 | 12.41 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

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
- **Paper:** illustrates the trends in stunting prevalence, basic sanitation services, and GDP per capita across South Asian countries from 2000 to 2023.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.853): illustrates the trends in stunting, undernourishment, basic sanitation services, and GDP per capita across South Asian countries from 2000 to 2023.
- **Paper:** Table provides a detailed overview of the descriptive statistics for the indicators of interest.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Table provides a detailed overview of the descriptive statistics for these indicators.
- **Paper:** The Pearson correlation analysis of annual log-growth rates in Fig.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (1.0): The Pearson correlation analysis of annual log-growth rates in Fig.
- **Paper:** Basic sanitation services had a marginally significant negative effect, with a coefficient of -0.0047 and a p-value of 0.1276.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (1.0): Basic sanitation services had a marginally significant negative effect, with a coefficient of -0.0047 and a p-value of 0.1276.
- **Paper:** The log GDP per capita had a non-significant effect, with a coefficient of -0.2907 and a p-value of 0.2413.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.895): The log GDP per capita had a non-significant positive effect, with a coefficient of -0.2907 and a p-value of 0.2413.
- **Paper:** The model's overall R² was 0.9377, indicating a strong fit, with 49.4% of the within-country variation explained.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.817): The overall model had a high R² of 0.9377, indicating a strong fit, with 49.4% of the within-country variation explained by the model.
- **Paper:** Given these findings, several concrete policy solutions can be proposed to address child stunting in South Asia:

1.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (0.888): Based on these findings, several concrete policy solutions can be proposed to address child stunting in South Asia:

1.
- **Paper:** Future work should address these limitations by incorporating more robust causal inference methods, such as instrumental variables or propensity score matching, to strengthen the causal claims.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.818): Future work should address these limitations by incorporating more diverse data sources and employing causal inference methods, such as instrumental variables or propensity score matching, to strengthen causal claims.
- **Paper:** In India, for instance, stunting prevalence has decreased from 50.0% in 2000 to 32.8% in 2023, a reduction of 17.2 percentage points.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.892): Stunting prevalence decreased from 50.0% in 2000 to 32.8% in 2023, a reduction of 17.2 percentage points.
- **Paper:** Basic sanitation services have improved dramatically, increasing from 14.664% in 2000 to 80.698% in 2023, a 66.03 percentage point increase.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.806): Basic sanitation services improved significantly, rising from 14.664% in 2000 to 80.698% in 2023, a 66.03 percentage point increase.
