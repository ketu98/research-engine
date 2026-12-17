# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **48.36%**, largest single source 27.28%, 26 close-paraphrase flag(s).

Words checked: 3131 · Sources compared: 73

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3 | 854 | 27.28 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 849 | 27.12 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 834 | 26.64 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 812 | 25.93 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26 | 463 | 14.79 |
| own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6 | 443 | 14.15 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 430 | 13.73 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 413 | 13.19 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 409 | 13.06 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 405 | 12.94 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 399 | 12.74 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 398 | 12.71 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-16_86bb96 | 396 | 12.65 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 395 | 12.62 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 393 | 12.55 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Jobless Growth and Youth Unemployment in India and Emerging Economies

This study examines youth unemployment (15-24) in India and six other emerging economies, focusing on the relationship between GDP growth, tertiary enrolment, and female labour-force participation.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (0.851): Jobless Growth and Youth Unemployment in India and Emerging Economies

This study investigates the persistence of youth unemployment (15-24) in India and six other emerging economies, focusing on the relationship between GDP growth, tertiary school enrolment, and female labour-force participation.
- **Paper:** Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (1.0): Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
- **Paper:** The role of tertiary education and female participation in the labor market is also a recurring theme.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): The role of tertiary education and female participation in the labor market is a recurring theme.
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
- **Paper:** illustrates the trends in youth unemployment and GDP growth across India and six other emerging economies from 1995 to 2024.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (1.0): illustrates the trends in youth unemployment and GDP growth across India and six other emerging economies from 1995 to 2024.
- **Paper:** The tertiary school enrolment rate has seen a significant increase, from 5.48% in 1995 to 34.42% in 2024, indicating a 28.94 percentage point rise.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (1.0): The tertiary school enrolment rate has seen a significant increase from 5.48% in 1995 to 34.42% in 2024, indicating a 28.94 percentage point rise.
- **Paper:** Female labour-force participation has also shown a modest increase, from 31.33% to 32.42% over the same period.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (0.891): Female labour-force participation has also shown a modest increase, rising from 31.33% to 32.42% over the same period.
- **Paper:** This model was selected based on the RMSE of the log outcome in a blocked time-series cross-validation scheme.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.863): This model was selected based on the RMSE of the log outcome using a blocked time-series cross-validation scheme.
- **Paper:** Measured as 100% minus the cross-validated MAPE, the selected forecasting model (Theta) is 83.49% accurate on held-out years, against 82.74% for the naive drift baseline; the selected explanatory model (Gradient boosting) reaches 83.25%; The previous study of this topic (2026-12-15, Theta) reported 83.49%; re-scored on the same test, its model reaches 83.49% (Table).
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.96): Measured as 100% minus the cross-validated MAPE, the selected forecasting model (Theta) is 83.49% accurate on held-out years, against 82.74% for the naive drift baseline; the selected explanatory model (Gradient boosting) reaches 83.25%; The previous study of this topic (2026-12-09, Theta) reported 83.49%; re-scored on the same test, its model reaches 83.49% (Table).
- **Paper:** This result is consistent with the broader literature, such as , which suggests that while economic growth can create jobs, it does not necessarily reduce unemployment, especially among the youth.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.835): These results are consistent with the broader literature, such as , which suggests that while economic growth can create jobs, it does not necessarily reduce unemployment, especially among educated youth.
- **Paper:** The second hypothesis, that rising tertiary enrolment without matching demand raises educated youth unemployment (H2), is also supported.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.856): The second hypothesis, which posits that rising tertiary enrolment without matching demand raises educated youth unemployment (H2), is supported by the data.
- **Paper:** Increase Female Labour-Force Participation: Increasing female labour-force participation can help reduce overall unemployment rates.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (0.894): Increase Female Labour Force Participation: Policies aimed at increasing female labour force participation can help reduce overall unemployment rates.
