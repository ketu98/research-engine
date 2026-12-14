# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **33.96%**, largest single source 19.76%, 13 close-paraphrase flag(s).

Words checked: 2465 · Sources compared: 62

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 487 | 19.76 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 438 | 17.77 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 412 | 16.71 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 380 | 15.42 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 328 | 13.31 |
| own-paper:food-security/child-stunting-food-security/2026-12-14_68849e | 314 | 12.74 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 312 | 12.66 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 310 | 12.58 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 304 | 12.33 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 294 | 11.93 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 293 | 11.89 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 291 | 11.81 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 284 | 11.52 |
| own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74 | 281 | 11.4 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 278 | 11.28 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (China, Indonesia, Brazil, Bangladesh, Viet Nam, Thailand) covering 2000--2023.
  - **own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c** (0.857): The study assembles an annual country panel for India and 6 comparator economies (China, Brazil, Indonesia, Bangladesh, Viet Nam, Thailand) covering 2000--2023.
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
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Table provides a descriptive analysis of the key indicators.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (1.0): Table provides a descriptive analysis of the key indicators.
- **Paper:** In the panel regression analysis, a two-way fixed effects ordinary least squares (OLS) model was employed, with standard errors clustered by country, to estimate the impact of renewable energy consumption on youth unemployment.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (0.812): In the panel regression analysis, a two-way fixed effects ordinary least squares (OLS) model was employed, with standard errors clustered by country, to estimate the impact of renewable energy consumption on log GDP growth over the period 2000 to 2021.
- **Paper:** Furthermore, incorporating causal inference methods, such as instrumental variables or difference-in-differences, could help address the limitations of observational data.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (0.915): Additionally, incorporating causal inference methods, such as instrumental variables or difference-in-differences, could help address the limitations of observational data.
