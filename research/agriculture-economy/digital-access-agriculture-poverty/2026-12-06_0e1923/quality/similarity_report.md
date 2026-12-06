# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **28.47%**, largest single source 23.69%, 11 close-paraphrase flag(s).

Words checked: 1925 · Sources compared: 36

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 456 | 23.69 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 375 | 19.48 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 363 | 18.86 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 272 | 14.13 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 265 | 13.77 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 256 | 13.3 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 231 | 12.0 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 223 | 11.58 |
| own-paper:economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a | 91 | 4.73 |
| ref:bhavnani2008role — The role of mobile phones in sustainable rural poverty reduction | 10 | 0.52 |
| own-paper:water/water-stress-agriculture/2026-12-03_f431b1 | 8 | 0.42 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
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
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Table provides a detailed overview of the descriptive statistics for these indicators.
  - **own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b** (0.813): Table provides a detailed overview of the descriptive statistics for the key indicators.
