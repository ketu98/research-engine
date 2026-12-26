# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **55.25%**, largest single source 30.48%, 29 close-paraphrase flag(s).

Words checked: 3028 · Sources compared: 89

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3 | 923 | 30.48 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 904 | 29.85 |
| own-paper:labour-economics/youth-unemployment/2026-12-21_7d124b | 875 | 28.9 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 853 | 28.17 |
| own-paper:labour-economics/youth-unemployment/2026-12-17_4cb42f | 845 | 27.91 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 796 | 26.29 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-16_86bb96 | 434 | 14.33 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 413 | 13.64 |
| own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6 | 410 | 13.54 |
| own-paper:food-security/child-stunting-food-security/2026-12-20_d03fe1 | 410 | 13.54 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 409 | 13.51 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 401 | 13.24 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-23_95bfd0 | 394 | 13.01 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 392 | 12.95 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-18_ade66c | 392 | 12.95 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The findings suggest that policies should focus on aligning educational investments with labour market demands to reduce youth unemployment.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.876): The findings suggest that policies should focus on aligning educational investments with market demands to reduce youth unemployment.
- **Paper:** Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (1.0): Youth unemployment remains a pressing issue in India and emerging economies, despite economic growth.
- **Paper:** The literature on youth unemployment in emerging economies, particularly India, highlights the complex interplay between economic growth and unemployment.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): The literature on youth unemployment in emerging economies, particularly India, highlights the complex interplay between economic growth and unemployment.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Brazil, South Africa, Egypt, Arab Rep.) covering 1995--2024.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Brazil, South Africa, Egypt, Arab Rep.) covering 1995--2024.
- **Paper:** The outcome variable is youth unemployment (15-24) (% of labour force).
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (1.0): The outcome variable is youth unemployment (15-24) (% of labour force).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 155 country-year observations (1995--2024):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:labour-economics/youth-unemployment/2026-12-21_7d124b** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 155 country-year observations (1995--2024):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
- **Paper:** Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
- **Paper:** The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are model-based.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are model-based.
- **Paper:** The same competition selects the projection model for emissions intensity.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): The same competition selects the projection model for emissions intensity.
- **Paper:** illustrates the trends in youth unemployment and economic growth across India and six other emerging economies from 1995 to 2024.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (0.853): illustrates the trends in youth unemployment and GDP growth across India and six other emerging economies from 1995 to 2024.
- **Paper:** The analysis of the correlation between various economic and demographic factors and youth unemployment in India and emerging economies reveals a complex interplay.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (1.0): The analysis of the correlation between various economic and demographic factors and youth unemployment in India and emerging economies reveals a complex interplay.
- **Paper:** illustrates the Pearson correlation coefficients for the annual log-growth rates of youth unemployment, GDP growth, tertiary school enrolment, and female labour-force participation.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (1.0): illustrates the Pearson correlation coefficients for the annual log-growth rates of youth unemployment, GDP growth, tertiary school enrolment, and female labour-force participation.
- **Paper:** Table presents the results of a two-way fixed effects OLS regression model, which includes the drivers of youth unemployment—GDP growth, tertiary school enrolment, and female labour-force participation—as independent variables.
  - **own-paper:labour-economics/youth-unemployment/2026-12-21_7d124b** (0.932): Table presents the results of a two-way fixed effects OLS regression model, which includes drivers of youth unemployment such as GDP growth, tertiary school enrolment, and female labour-force participation.
- **Paper:** The model competition conducted for forecasting jobless growth and youth unemployment in India and emerging economies revealed that the Theta method, a member of the Theta method family, outperformed other models in terms of accuracy.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (0.828): The model competition conducted for forecasting jobless growth and youth unemployment in India and emerging economies revealed that the Theta method, a member of the Theta method family, emerged as the top performer.
- **Paper:** The second hypothesis, that rising tertiary enrolment without matching demand raises educated youth unemployment (H2), is also supported by the data.
  - **own-paper:labour-economics/youth-unemployment/2026-12-17_4cb42f** (0.97): The second hypothesis, that rising tertiary enrolment without matching demand raises educated youth unemployment (H2), is also supported.
- **Paper:** Given these findings, several concrete policy solutions can be proposed:

1.
  - **own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6** (1.0): Given these findings, several concrete policy solutions can be proposed.
- **Paper:** Enhance Vocational Training Programs: To address the mismatch between educational attainment and job market demands, governments should invest in vocational training programs that align with industry needs.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (0.909): Enhance Vocational Training Programs: To address the mismatch between education and job market demands, governments should invest in vocational training programs that align with industry needs.
- **Paper:** Improve Labor Market Information Systems: Robust labor market information systems can help policymakers and businesses better understand the dynamics of the job market.
  - **own-paper:labour-economics/youth-unemployment/2026-12-15_c88cc3** (0.813): Improve Labor Market Information Systems: Robust labor market information systems can help policymakers and businesses make informed decisions.
- **Paper:** The study's data coverage spans from 1995 to 2024, with observations for seven countries, including India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (0.8): The study's data coverage spans from 1995 to 2024, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Brazil, South Africa, and Egypt.
- **Paper:** Despite economic growth, youth unemployment remains persistently high in India and other emerging economies.
  - **own-paper:labour-economics/youth-unemployment/2026-12-21_7d124b** (0.866): The research reveals that despite economic growth, youth unemployment remains persistently high in India and other emerging economies.
