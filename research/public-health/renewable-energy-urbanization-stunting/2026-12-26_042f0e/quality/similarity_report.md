# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **33.65%**, largest single source 14.83%, 12 close-paraphrase flag(s).

Words checked: 2966 · Sources compared: 90

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 440 | 14.83 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 392 | 13.22 |
| own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a | 367 | 12.37 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 364 | 12.27 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 347 | 11.7 |
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 338 | 11.4 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 338 | 11.4 |
| own-paper:public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876 | 334 | 11.26 |
| own-paper:environment/digital-access-forest-cover-change/2026-12-22_52abc6 | 331 | 11.16 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 323 | 10.89 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 314 | 10.59 |
| own-paper:public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556 | 313 | 10.55 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 309 | 10.42 |
| own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f | 308 | 10.38 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 302 | 10.18 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (China, Brazil, Indonesia, Bangladesh, Viet Nam, Thailand) covering 2000--2023.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (1.0): The study assembles an annual country panel for India and 6 comparator economies (China, Brazil, Indonesia, Bangladesh, Viet Nam, Thailand) covering 2000--2023.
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
- **Paper:** The "Country FE with Trends" model also demonstrated the highest permutation importance for the driver "renewable energy," indicating its critical role in the model's predictive power.
  - **own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a** (0.832): The "Country FE with Trends" model also demonstrated the highest permutation importance for the driver "it_cel_sets_p2," indicating its critical role in the model's predictive power.
- **Paper:** The study's data coverage spans from 2000 to 2023, encompassing seven countries including India, China, Brazil, Indonesia, Bangladesh, Thailand, and Vietnam.
  - **own-paper:economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a** (0.83): The study's data coverage spans from 2000 to 2023, encompassing seven countries: India, China, Brazil, Indonesia, Bangladesh, Vietnam, and Thailand.
