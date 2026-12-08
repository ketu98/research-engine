# Similarity (plagiarism) report

**Verdict: REVIEW** — similarity index **23.58%**, largest single source 21.14%, 21 close-paraphrase flag(s).

Words checked: 4351 · Sources compared: 41

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 920 | 21.14 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 400 | 9.19 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 390 | 8.96 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 384 | 8.83 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 361 | 8.3 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 361 | 8.3 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 340 | 7.81 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 313 | 7.19 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 284 | 6.53 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 280 | 6.44 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 252 | 5.79 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 250 | 5.75 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 250 | 5.75 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 241 | 5.54 |
| own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5 | 102 | 2.34 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** explores the impact of high public debt on long-run economic growth, using a panel of advanced and emerging economies over nearly four decades.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): explores the impact of high public debt on long-run economic growth, using a panel of advanced and emerging economies over nearly four decades.
- **Paper:** The study suggests that this creates a revenue opportunity for the government as the supplier of special services, such as storage of value, safety, and liquidity.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.831): This creates a revenue opportunity for the government as the supplier of special services, such as storage of value, safety, liquidity, and a safe asset.
- **Paper:** The study assembles an annual country panel for IND and 6 comparator economies (BRA, ZAF, IDN, MEX, TUR, CHN) covering 2000--2029.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): The study assembles an annual country panel for IND and 6 comparator economies (BRA, ZAF, IDN, MEX, TUR, CHN) covering 2000--2029.
- **Paper:** The outcome variable is general government gross debt (% of GDP).
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): The outcome variable is general government gross debt (% of GDP).
- **Paper:** All series were retrieved programmatically from IMF DataMapper (WEO); Table lists each series, its unit, coverage and source.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): All series were retrieved programmatically from IMF DataMapper (WEO); Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 6479 country-year observations (2000--2029):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 6479 country-year observations (2000--2029):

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
- **Paper:** The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are model-based.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are model-based.
- **Paper:** The same competition selects the projection model for emissions intensity.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The same competition selects the projection model for emissions intensity.
- **Paper:** If you need further analysis or specific insights on any country, please let me know!
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): If you need further analysis or specific insights on any country, please let me know!
- **Paper:** The model competition for forecasting public debt sustainability in emerging markets revealed that the Theta method, a member of the Theta family, outperformed other models in terms of accuracy.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.936): The model competition for forecasting public debt sustainability in emerging markets revealed that the Theta method, a member of the Theta method family, outperformed other models in terms of accuracy.
- **Paper:** Specifically, the Theta method achieved a mean absolute percentage error (MAPE) of 4.503% across six rolling-origin folds, corresponding to an accuracy of 95.5% (see Table and Table).
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.92): Specifically, the Theta method achieved a mean absolute percentage error (MAPE) of 4.503% over the six rolling-origin folds, corresponding to an accuracy of 95.5%.
- **Paper:** This model was selected based on the RMSE of the log outcome, using a blocked time-series cross-validation scheme.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (1.0): This model was selected based on the RMSE of the log outcome using a blocked time-series cross-validation scheme.
