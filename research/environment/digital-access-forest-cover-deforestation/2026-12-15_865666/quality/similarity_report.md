# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **32.44%**, largest single source 17.59%, 14 close-paraphrase flag(s).

Words checked: 2586 · Sources compared: 65

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a | 455 | 17.59 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 407 | 15.74 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 363 | 14.04 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 363 | 14.04 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 351 | 13.57 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 348 | 13.46 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 347 | 13.42 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 342 | 13.23 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 338 | 13.07 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 336 | 12.99 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 335 | 12.95 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 326 | 12.61 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 310 | 11.99 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 308 | 11.91 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 297 | 11.48 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is forest area (% of land area).
  - **own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a** (1.0): The outcome variable is forest area (% of land area).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** The model included country and year fixed effects, with standard errors clustered by country to account for potential unobserved heterogeneity.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (1.0): The model included country and year fixed effects, with standard errors clustered by country to account for potential unobserved heterogeneity.
- **Paper:** Based on these findings, the following concrete solutions are proposed:

1.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00** (1.0): Based on these findings, the following concrete solutions are proposed:

1.
- **Paper:** The study's data coverage is limited to seven countries, including India, and spans from 2000 to 2023.
  - **own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a** (1.0): The study's data coverage is limited to seven countries, including India, and spans from 2000 to 2023.
