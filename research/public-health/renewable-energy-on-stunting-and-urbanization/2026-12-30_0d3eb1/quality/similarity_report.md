# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **41.41%**, largest single source 17.18%, 15 close-paraphrase flag(s).

Words checked: 2683 · Sources compared: 97

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556 | 461 | 17.18 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 446 | 16.62 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 431 | 16.06 |
| own-paper:public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876 | 414 | 15.43 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 411 | 15.32 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 401 | 14.95 |
| own-paper:public-health/renewable-energy-urbanization-stunting/2026-12-26_042f0e | 394 | 14.69 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 390 | 14.54 |
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 376 | 14.01 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 376 | 14.01 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 371 | 13.83 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 365 | 13.6 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 358 | 13.34 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 357 | 13.31 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 342 | 12.75 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is prevalence of stunting, height for age (% of children under 5).
  - **own-paper:public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876** (1.0): The outcome variable is prevalence of stunting, height for age (% of children under 5).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** The renewable energy consumption, as a percentage of total final energy consumption, decreased from 46.9% in 2000 to 34.9% in 2021, a reduction of 12 percentage points.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (0.814): For instance, India's renewable energy consumption as a percentage of total final energy consumption decreased from 46.9% in 2000 to 34.9% in 2021, a decline of 12.0 percentage points.
- **Paper:** The Pearson correlation analysis of annual log-growth rates in Fig.
  - **own-paper:food-security/child-stunting-food-security/2026-12-16_7597c6** (1.0): The Pearson correlation analysis of annual log-growth rates in Fig.
- **Paper:** To address these findings, the following concrete solutions are proposed:

1.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (0.81): Based on these findings, the following concrete solutions are proposed:

1.
- **Paper:** The study's data coverage spans from 2000 to 2023, with observations for seven countries: India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (0.866): The study's findings are limited by the data coverage, which spans from 2000 to 2023, with observations for seven countries: India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
