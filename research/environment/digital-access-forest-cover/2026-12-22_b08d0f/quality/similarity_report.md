# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **30.2%**, largest single source 17.24%, 12 close-paraphrase flag(s).

Words checked: 2685 · Sources compared: 81

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 463 | 17.24 |
| own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a | 403 | 15.01 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 396 | 14.75 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 391 | 14.56 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 384 | 14.3 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 360 | 13.41 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 342 | 12.74 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 335 | 12.48 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 331 | 12.33 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 316 | 11.77 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 309 | 11.51 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 300 | 11.17 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 299 | 11.14 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 293 | 10.91 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 290 | 10.8 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Impact of Digital Access on Forest Cover Change in India and Similar Economies

This study investigates the impact of digital access on forest cover change in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China, using data from 2000 to 2023.
  - **own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666** (0.805): Impact of Digital Access on Forest Cover and Deforestation in India and Similar Economies

The study investigates the impact of digital access on forest cover and deforestation rates in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China, using data from 2000 to 2023.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is forest area (% of land area).
  - **own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666** (1.0): The outcome variable is forest area (% of land area).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
