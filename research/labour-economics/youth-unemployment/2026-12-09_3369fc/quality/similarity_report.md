# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **32.25%**, largest single source 26.18%, 19 close-paraphrase flag(s).

Words checked: 3002 · Sources compared: 46

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 786 | 26.18 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 406 | 13.52 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 391 | 13.02 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 389 | 12.96 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 385 | 12.82 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 381 | 12.69 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 364 | 12.13 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 359 | 11.96 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 345 | 11.49 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 294 | 9.79 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 280 | 9.33 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 276 | 9.19 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 270 | 8.99 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 266 | 8.86 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 259 | 8.63 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** In contrast, this study focuses on the specific context of India and the emerging economies, examining the interplay between jobless growth and youth unemployment.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): In contrast, this study focuses on the specific context of India and emerging economies, examining the interplay between jobless growth and youth unemployment.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Brazil, South Africa, Egypt, Arab Rep.) covering 1995--2024.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Brazil, South Africa, Egypt, Arab Rep.) covering 1995--2024.
- **Paper:** The outcome variable is youth unemployment (15-24) (% of labour force).
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): The outcome variable is youth unemployment (15-24) (% of labour force).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 158 country-year observations (1995--2024):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 158 country-year observations (1995--2024):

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
- **Paper:** Table provides a descriptive analysis of the key indicators.
  - **own-paper:water/water-stress-agriculture/2026-12-06_2b1e79** (0.913): Table provides a descriptive analysis of the key indicators for each country.
- **Paper:** The forecast for the horizon ending in 2034, based on the selected model, predicted a mean unemployment rate of 15.83%, with a 95% confidence interval ranging from 11.21% to 22.34%.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (0.851): The forecast for the horizon ending in 2034, based on the selected model, predicts a mean youth unemployment rate of 15.83%, with a 95% confidence interval ranging from 11.21% to 22.34%.
- **Paper:** The study's data coverage extends from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (0.859): The study's data coverage spans from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
