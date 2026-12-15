# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **32.74%**, largest single source 21.12%, 22 close-paraphrase flag(s).

Words checked: 4361 · Sources compared: 66

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 921 | 21.12 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 817 | 18.73 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 789 | 18.09 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 406 | 9.31 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 397 | 9.1 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 382 | 8.76 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 378 | 8.67 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 375 | 8.6 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 373 | 8.55 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 373 | 8.55 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 372 | 8.53 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 363 | 8.32 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 358 | 8.21 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 354 | 8.12 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26 | 351 | 8.05 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The literature on public debt sustainability in emerging markets has primarily focused on the interplay between debt levels, economic growth, and inflation.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.913): The literature on public debt sustainability in emerging markets has primarily focused on the interplay between debt levels, growth, and inflation.
- **Paper:** explores the impact of high public debt on long-run economic growth, using a panel of advanced and emerging economies over nearly four decades.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): explores the impact of high public debt on long-run economic growth, using a panel of advanced and emerging economies over nearly four decades.
- **Paper:** [2013] to allow for persistent stochastic changes in nominal interest and growth rates.
  - **ref:barrett2018interest — Interest-Growth Differentials and Debt Limits in Advanced Economies** (1.0): [2013] to allow for persistent stochastic changes in nominal interest and growth rates.
- **Paper:** The study assembles an annual country panel for IND and 6 comparator economies (BRA, ZAF, IDN, MEX, TUR, CHN) covering 2000--2029.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): The study assembles an annual country panel for IND and 6 comparator economies (BRA, ZAF, IDN, MEX, TUR, CHN) covering 2000--2029.
- **Paper:** The outcome variable is general government gross debt (% of GDP).
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): The outcome variable is general government gross debt (% of GDP).
- **Paper:** All series were retrieved programmatically from IMF DataMapper (WEO); Table lists each series, its unit, coverage and source.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): All series were retrieved programmatically from IMF DataMapper (WEO); Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 6479 country-year observations (2000--2029):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 6479 country-year observations (2000--2029):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
- **Paper:** Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
- **Paper:** The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are model-based.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are model-based.
- **Paper:** The same competition selects the projection model for emissions intensity.
  - **own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec** (1.0): The same competition selects the projection model for emissions intensity.
- **Paper:** The forecast extended to the year 2039, with a mean projected value of 79.19, and a 95% confidence interval ranging from 60.67 to 103.36.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.8): The forecast extended to the year 2039, with a predicted mean of 79.19, and a 95% confidence interval ranging from 60.67 to 103.36.
- **Paper:** It looks like you have provided data on the debt, growth, and inflation for various countries, along with trend analysis for each country.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (0.849): It looks like you have data on debt, growth, and inflation for various countries, along with trend analysis for each country.
- **Paper:** Would you like to explore any specific country's data or trends in more detail?
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (1.0): Would you like to explore any specific country's data or trends in more detail?
- **Paper:** Would you like to focus on a specific country or region for more detailed analysis?
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): Would you like to focus on a specific country or region for more detailed analysis?
