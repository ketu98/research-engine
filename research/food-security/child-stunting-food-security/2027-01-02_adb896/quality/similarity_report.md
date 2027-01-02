# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **49.29%**, largest single source 25.2%, 22 close-paraphrase flag(s).

Words checked: 2968 · Sources compared: 104

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:food-security/child-stunting-food-security/2026-12-20_d03fe1 | 748 | 25.2 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 727 | 24.49 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 726 | 24.46 |
| own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6 | 725 | 24.43 |
| own-paper:food-security/child-stunting-food-security/2026-12-29_3ada5f | 713 | 24.02 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 711 | 23.96 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 659 | 22.2 |
| own-paper:food-security/child-stunting-food-security/2026-12-25_7be830 | 653 | 22.0 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 434 | 14.62 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-31_14f316 | 423 | 14.25 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-23_95bfd0 | 420 | 14.15 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 415 | 13.98 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 414 | 13.95 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-16_86bb96 | 411 | 13.85 |
| own-paper:water/water-stress-agriculture/2026-12-20_89df92 | 404 | 13.61 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Sanitation, Income and Child Stunting in South Asia

This study investigates the factors explaining differences in child stunting across South Asian countries, focusing on India, Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, and Ethiopia.
  - **own-paper:food-security/child-stunting-food-security/2026-12-20_d03fe1** (1.0): Sanitation, Income and Child Stunting in South Asia

This study investigates the factors explaining differences in child stunting across South Asian countries, focusing on India, Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, and Ethiopia.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, Ethiopia) covering 2000--2023.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, Ethiopia) covering 2000--2023.
- **Paper:** The outcome variable is stunting prevalence (under-5, modeled estimate) (%).
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): The outcome variable is stunting prevalence (under-5, modeled estimate) (%).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 161 country-year observations (2001--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 161 country-year observations (2001--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
- **Paper:** Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
- **Paper:** The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are split-conformal (95th percentile of absolute rolling-origin CV errors).
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): The model with the lowest MAPE produces the forecast; its 95\% prediction intervals are split-conformal (95th percentile of absolute rolling-origin CV errors).
- **Paper:** The same competition selects the projection model for emissions intensity.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): The same competition selects the projection model for emissions intensity.
- **Paper:** illustrates the trends in stunting, undernourishment, sanitation services, and GDP per capita across South Asian countries from 2000 to 2023.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (1.0): illustrates the trends in stunting, undernourishment, sanitation services, and GDP per capita across South Asian countries from 2000 to 2023.
- **Paper:** Table provides a detailed overview of the latest values for each indicator by country.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (1.0): Table provides a detailed overview of the latest values for each indicator by country.
- **Paper:** The panel regression analysis, employing a two-way fixed effects ordinary least squares (OLS) model, further elucidated the relationships.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-16_86bb96** (0.819): The panel regression analysis, employing a two-way fixed effects ordinary least squares (OLS) model with country and year effects, further elucidated the relationships.
- **Paper:** The model competition for forecasting child stunting in South Asia revealed that the gradient-boosting autoregression model, selected based on mean MAPE over rolling-origin folds, outperformed other models.
  - **own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6** (0.931): The model competition conducted for forecasting child stunting in South Asia revealed that the gradient-boosting autoregression model, selected based on the mean MAPE over rolling-origin folds, outperformed other models.
- **Paper:** This model outperformed other candidates, including an ARIMA model (MAPE 1.104%), an ensemble model (MAPE 1.134%), and a naive drift model (MAPE 2.423%).
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.896): This model outperformed other candidates, including an ARIMA model with a MAPE of 1.104%, and an ensemble model with a MAPE of 1.134%.
- **Paper:** In India, for instance, the stunting prevalence has declined from 50.0% in 2000 to 32.8% in 2023, a reduction of 17.2 percentage points.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (0.805): In India, for instance, stunting prevalence has decreased from 50.0% in 2000 to 32.8% in 2023, a reduction of 17.2 percentage points.
