# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **35.91%**, largest single source 23.13%, 14 close-paraphrase flag(s).

Words checked: 2793 · Sources compared: 51

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 646 | 23.13 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 526 | 18.83 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 427 | 15.29 |
| own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5 | 405 | 14.5 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 357 | 12.78 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 348 | 12.46 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 314 | 11.24 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 301 | 10.78 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 299 | 10.71 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 297 | 10.63 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 289 | 10.35 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 287 | 10.28 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 267 | 9.56 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-08_237540 | 263 | 9.42 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 260 | 9.31 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is prevalence of stunting (% of children under 5).
  - **own-paper:public-health/digital-access-child-health/2026-12-09_a344a4** (1.0): The outcome variable is prevalence of stunting (% of children under 5).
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
- **Paper:** The Pearson correlation analysis of annual log-growth rates in Fig.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (1.0): The Pearson correlation analysis of annual log-growth rates in Fig.
- **Paper:** Hypothesis H1, which posits that higher renewable energy consumption is associated with lower stunting rates, is supported by the data.
  - **own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5** (0.845): Hypothesis H1, which posits that higher renewable energy consumption is associated with lower stunting rates among children, is supported by the data.
- **Paper:** The study's data coverage is limited to seven countries, which may not fully represent the diverse economic and social conditions across India and similar economies.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (1.0): The study's data coverage is limited to seven countries, which may not fully represent the diverse economic and social conditions across India and similar economies.
