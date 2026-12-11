# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **30.4%**, largest single source 15.31%, 15 close-paraphrase flag(s).

Words checked: 2816 · Sources compared: 53

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 431 | 15.31 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 424 | 15.06 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 400 | 14.2 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 365 | 12.96 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 357 | 12.68 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 343 | 12.18 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 338 | 12.0 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 304 | 10.8 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 302 | 10.72 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 298 | 10.58 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 295 | 10.48 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 289 | 10.26 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 287 | 10.19 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 283 | 10.05 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 282 | 10.01 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** (2) Is improved digital access linked to a reduction in stunting rates?
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (0.815): H2 suggests that improved digital access is linked to a reduction in stunting rates.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Table provides a detailed descriptive analysis of these indicators for each country.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (0.912): Table provides a detailed descriptive analysis of the indicators.
- **Paper:** This model was selected based on the RMSE of the log outcome, using a blocked time-series cross-validation scheme with a 4-year block.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.893): This model was selected based on the RMSE of the log outcome using a blocked time-series cross-validation scheme.
- **Paper:** The study's data coverage, spanning from 2000 to 2023, includes seven countries: India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5** (1.0): The study's data coverage, spanning from 2000 to 2023, includes seven countries: India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
- **Paper:** While this provides a comprehensive temporal and geographical scope, it is limited to the World Bank's World Development Indicators, which may not capture all nuances of digital access and agricultural productivity.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (0.919): While this provides a comprehensive temporal and geographical scope, it is limited to the World Bank's World Development Indicators, which may not capture all nuances of digital access and economic indicators.
