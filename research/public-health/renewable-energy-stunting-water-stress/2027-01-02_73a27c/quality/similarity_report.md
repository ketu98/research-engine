# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **43.57%**, largest single source 21.95%, 15 close-paraphrase flag(s).

Words checked: 2396 · Sources compared: 103

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 526 | 21.95 |
| own-paper:public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4 | 491 | 20.49 |
| own-paper:public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1 | 483 | 20.16 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 462 | 19.28 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 460 | 19.2 |
| own-paper:public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876 | 447 | 18.66 |
| own-paper:public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556 | 436 | 18.2 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 389 | 16.24 |
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 384 | 16.03 |
| own-paper:public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd | 381 | 15.9 |
| own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5 | 381 | 15.9 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 380 | 15.86 |
| own-paper:public-health/renewable-energy-urbanization-stunting/2026-12-26_042f0e | 365 | 15.23 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 365 | 15.23 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 356 | 14.86 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Impact of Renewable Energy on Stunting and Water Stress in India and Similar Economies

The study investigates the impact of renewable energy consumption on stunting and water stress in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd** (0.882): Impact of Renewable Energy on Stunting and Water Stress in India and Similar Economies

This study investigates the impact of renewable energy consumption on stunting and water stress in India and similar economies, including China, Brazil, Indonesia, Bangladesh, Vietnam, and Thailand.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is prevalence of stunting, height for age (% of children under 5).
  - **own-paper:public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd** (1.0): The outcome variable is prevalence of stunting, height for age (% of children under 5).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 139 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:environment/digital-access-forest-cover-change/2026-12-22_52abc6** (0.893): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-14_68849e** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** To address the findings, the following concrete solutions are proposed:

1.
  - **own-paper:public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1** (1.0): To address these findings, the following concrete solutions are proposed:

1.
- **Paper:** The study's data coverage spans from 2000 to 2023, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc** (1.0): The study's data coverage spans from 2000 to 2023, encompassing seven countries: India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
- **Paper:** Moreover, incorporating causal inference methods, such as instrumental variables or difference-in-differences, could help address the limitations of observational data.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (0.963): Additionally, incorporating causal inference methods, such as instrumental variables or difference-in-differences, could help address the limitations of observational data.
