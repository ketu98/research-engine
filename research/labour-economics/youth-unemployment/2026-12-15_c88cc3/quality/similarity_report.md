# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **38.12%**, largest single source 26.74%, 21 close-paraphrase flag(s).

Words checked: 3059 · Sources compared: 67

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 818 | 26.74 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 793 | 25.92 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 774 | 25.3 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 410 | 13.4 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 409 | 13.37 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 394 | 12.88 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 393 | 12.85 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 391 | 12.78 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 385 | 12.59 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 385 | 12.59 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca | 373 | 12.19 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 366 | 11.96 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6 | 363 | 11.87 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 357 | 11.67 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 355 | 11.61 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
- **Paper:** The primary research question is: What is the relationship between GDP growth and youth unemployment, and how do rising tertiary enrolment and female participation influence this relationship?
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.871): This study aims to address the research question: What is the relationship between GDP growth and youth unemployment, and how do rising tertiary enrolment and female participation influence this relationship?
- **Paper:** The literature on youth unemployment in emerging economies, particularly India, highlights the complex interplay between economic growth and joblessness.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.874): The literature on youth unemployment in emerging economies, particularly India, highlights the complex interplay between economic growth and unemployment.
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
- **Paper:** The model competition for forecasting jobless growth and youth unemployment in India and emerging economies revealed the effectiveness of the Theta method, particularly in the Theta model family.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): The model competition for forecasting jobless growth and youth unemployment in India and emerging economies revealed the effectiveness of the Theta method, particularly in the Theta model family.
- **Paper:** Given these findings, several concrete policy solutions can be proposed:

1.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (1.0): Given these findings, several concrete policy solutions can be proposed:
1.
- **Paper:** The study's data coverage extends from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (1.0): The study's data coverage extends from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
