# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **38.57%**, largest single source 26.61%, 21 close-paraphrase flag(s).

Words checked: 3070 · Sources compared: 56

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 817 | 26.61 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 779 | 25.37 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 448 | 14.59 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 421 | 13.71 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 420 | 13.68 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 414 | 13.49 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 402 | 13.09 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 397 | 12.93 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 396 | 12.9 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca | 387 | 12.61 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 380 | 12.38 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 369 | 12.02 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 368 | 11.99 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 345 | 11.24 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 287 | 9.35 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (0.851): Youth unemployment remains a pressing issue in India and emerging economies, despite periods of economic growth.
- **Paper:** H2: Rising tertiary enrolment without matching demand raises educated youth unemployment.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (0.856): H2 suggests that rising tertiary enrolment without matching demand raises educated youth unemployment.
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
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (1.0): Table provides a descriptive analysis of the key indicators.
- **Paper:** These findings are summarized in Fig., which illustrates the relationships between these variables.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (1.0): These findings are summarized in Fig., which illustrates the relationships between these variables.
- **Paper:** Measured as 100% minus the cross-validated MAPE, the selected forecasting model (Theta) is 83.49% accurate on held-out years, against 82.74% for the naive drift baseline; the selected explanatory model (Gradient boosting) reaches 83.25%; The previous study of this topic (2026-12-09, Theta) reported 83.49%; re-scored on the same test, its model reaches 83.49% (Table).
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (0.96): Measured as 100% minus the cross-validated MAPE, the selected forecasting model (Theta) is 83.49% accurate on held-out years, against 82.74% for the naive drift baseline; the selected explanatory model (Gradient boosting) reaches 83.25%; The previous study of this topic (2026-12-04, Theta) reported 83.49%; re-scored on the same test, its model reaches 83.49% (Table).
- **Paper:** The study's data coverage spans from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): The study's data coverage spans from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
