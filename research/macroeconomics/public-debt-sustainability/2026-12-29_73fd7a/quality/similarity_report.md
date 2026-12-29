# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **39.01%**, largest single source 21.25%, 33 close-paraphrase flag(s).

Words checked: 4043 · Sources compared: 96

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:macroeconomics/public-debt-sustainability/2026-12-17_cd5705 | 859 | 21.25 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571 | 803 | 19.86 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6 | 785 | 19.42 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 764 | 18.9 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 714 | 17.66 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-25_8fdd70 | 671 | 16.6 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-21_cb3b31 | 638 | 15.78 |
| own-paper:labour-economics/youth-unemployment/2026-12-17_4cb42f | 427 | 10.56 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 426 | 10.54 |
| own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6 | 412 | 10.19 |
| own-paper:food-security/child-stunting-food-security/2026-12-25_7be830 | 407 | 10.07 |
| own-paper:food-security/child-stunting-food-security/2026-12-29_3ada5f | 404 | 9.99 |
| own-paper:labour-economics/youth-unemployment/2026-12-26_325e1d | 404 | 9.99 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 403 | 9.97 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26 | 397 | 9.82 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Countries with Low Debt:
MAC (Macau): Debt is 0.0%.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (0.816): Countries with Low Debt:
MAC (Macau): Debt of 0.0% with a debt year of 2029.
- **Paper:** The study assembles an annual country panel for IND and 6 comparator economies (BRA, ZAF, IDN, MEX, TUR, CHN) covering 2000--2029.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): The study assembles an annual country panel for IND and 6 comparator economies (BRA, ZAF, IDN, MEX, TUR, CHN) covering 2000--2029.
- **Paper:** The outcome variable is general government gross debt (% of GDP).
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): The outcome variable is general government gross debt (% of GDP).
- **Paper:** All series were retrieved programmatically from IMF DataMapper (WEO); Table lists each series, its unit, coverage and source.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): All series were retrieved programmatically from IMF DataMapper (WEO); Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 6479 country-year observations (2000--2029):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 6479 country-year observations (2000--2029):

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
- **Paper:** Here's a summary and some insights based on the data:

1.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571** (1.0): Here's a summary and some insights based on the data:

1.
- **Paper:** The model competition in the context of forecasting public debt sustainability in emerging markets revealed that the Theta method, a member of the Theta method family, outperformed other models in terms of accuracy.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.918): The model competition for forecasting public debt sustainability in emerging markets revealed that the Theta method, a member of the Theta method family, outperformed other models in terms of accuracy.
- **Paper:** Specifically, the Theta method achieved a mean absolute percentage error (MAPE) of 4.503% over the rolling-origin folds, corresponding to an accuracy of 95.5% as reported by the study.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15** (0.913): Specifically, the Theta method achieved a mean absolute percentage error (MAPE) of 4.503% over the six rolling-origin folds, corresponding to an accuracy of 95.5%.
- **Paper:** This model was selected based on the RMSE of the log outcome, using a blocked time-series cross-validation scheme.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (1.0): This model was selected based on the RMSE of the log outcome using a blocked time-series cross-validation scheme.
- **Paper:** Measured as 100% minus the cross-validated MAPE, the selected forecasting model (Theta) is 95.50% accurate on held-out years, against 93.91% for the naive drift baseline; the selected explanatory model (First-difference OLS) reaches 82.77%; The previous study of this topic (2026-12-25, Theta) reported 95.50%; re-scored on the same test, its model reaches 95.50% (Table).
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-17_cd5705** (0.959): Measured as 100% minus the cross-validated MAPE, the selected forecasting model (Theta) is 95.50% accurate on held-out years, against 93.91% for the naive drift baseline; the selected explanatory model (First-difference OLS) reaches 82.77%; The previous study of this topic (2026-12-15, Theta) reported 95.50%; re-scored on the same test, its model reaches 95.50% (Table).
- **Paper:** It appears you've provided data on debt, growth, and inflation for various countries, along with trend analysis for each country.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571** (1.0): It appears you've provided data on debt, growth, and inflation for various countries, along with trend analysis for each country.
- **Paper:** YEM (Yemen) - Debt of `NaN` and growth of `1.5` with an inflation of `12.0`.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540** (1.0): YEM (Yemen): Debt of 0% (NaN), growth of 1.5%, and inflation of 12%.
- **Paper:** Countries with Low Debt:
LIE (Liechtenstein) - Debt of `0.5` with growth of `1.5` and inflation of `0.7`.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571** (0.892): Countries with Low Debt:
LIE (Liechtenstein): Debt of 0.5% with a growth rate of 1.5% and inflation of 0.7%.
- **Paper:** NRU (Nauru) - Debt of `0.4` with growth of `2.0` and inflation of `2.7`.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571** (0.827): NRU (Nauru): Debt of 0.4% with a growth rate of 2.0% and inflation of 2.7%.
- **Paper:** Countries with High Growth:
BDI (Burundi) - Growth of `4.6`.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): Countries with High Growth:
BDI (Burundi): Growth of 4.6%.
- **Paper:** Countries with High Inflation:
VEN (Venezuela) - Inflation of `174.7`.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): Countries with High Inflation:
VEN (Venezuela): Inflation of 174.7%.
- **Paper:** Positive Trends:
ARE (United Arab Emirates) - Shows a strong positive trend with a slope per year of `1.174` and a recent 10-year slope of `-0.4321`.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-17_cd5705** (0.834): Positive Trends:
ARE (United Arab Emirates): A strong positive trend with a slope of 1.174 and a recent 10-year slope of -0.4321.
- **Paper:** It seems you have provided data and trend analysis for various countries regarding their debt, growth, and inflation.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (0.853): It appears you have provided data and trend analysis for various countries regarding their debt, economic growth, and inflation.
- **Paper:** Here are some key points and insights that can be derived from the data:

1.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (1.0): Here are some key points and insights that can be derived from the data:

1.
- **Paper:** Growth and Inflation:
BDI has the highest growth rate of 4.6% and the highest inflation rate of 12.3%.
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-15_593aa6** (0.87): Economic Growth and Inflation:
"BDI" (Burundi) has the highest growth rate of 4.6%, but also the highest inflation rate of 12.3%.
- **Paper:** Inflation: Inflation rates range from 0.7% (LIE) to 174.7% (VEN).
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-17_cd5705** (1.0): Inflation: Inflation rates range from 0.7% (LIE) to 174.7% (VEN).
- **Paper:** If you need more detailed analysis or specific recommendations for certain countries, please let me know!
  - **own-paper:macroeconomics/public-debt-sustainability/2026-12-11_8ad571** (1.0): If you need more detailed analysis or specific recommendations for certain countries, please let me know!
