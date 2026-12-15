# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **27.3%**, largest single source 13.13%, 11 close-paraphrase flag(s).

Words checked: 2894 · Sources compared: 64

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 380 | 13.13 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 380 | 13.13 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 374 | 12.92 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 363 | 12.54 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 351 | 12.13 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 349 | 12.06 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 348 | 12.02 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 344 | 11.89 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 340 | 11.75 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 336 | 11.61 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 322 | 11.13 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 315 | 10.88 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 313 | 10.82 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 310 | 10.71 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 307 | 10.61 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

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
- **Paper:** Based on the findings, several concrete policy solutions can be proposed:

1.
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (1.0): Based on these findings, several concrete policy solutions can be proposed:

1.
