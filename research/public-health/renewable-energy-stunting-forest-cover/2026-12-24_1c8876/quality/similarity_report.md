# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **35.33%**, largest single source 15.55%, 13 close-paraphrase flag(s).

Words checked: 3139 · Sources compared: 86

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556 | 488 | 15.55 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 471 | 15.0 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 469 | 14.94 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 444 | 14.14 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 381 | 12.14 |
| own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5 | 375 | 11.95 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 370 | 11.79 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 367 | 11.69 |
| own-paper:environment/digital-access-forest-cover-change/2026-12-22_52abc6 | 329 | 10.48 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 327 | 10.42 |
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 327 | 10.42 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 326 | 10.39 |
| own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a | 323 | 10.29 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 323 | 10.29 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 319 | 10.16 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** explores the impact of renewable energy utilization and artificial intelligence in achieving sustainable development goals.
  - **ref:hannan2021impact — Impact of renewable energy utilization and artificial intelligence in achieving ** (0.937): Impact of renewable energy utilization and artificial intelligence in achieving sustainable development goals.
- **Paper:** The outcome variable is prevalence of stunting, height for age (% of children under 5).
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (1.0): The outcome variable is prevalence of stunting, height for age (% of children under 5).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 147 country-year observations (2000--2020):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (0.829): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Table provides a detailed descriptive analysis of the indicators for the selected countries.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (0.852): Table provides a detailed descriptive analysis of the indicators.
- **Paper:** Hypothesis H1, which posits that higher renewable energy consumption is associated with lower stunting rates, is supported by the panel regression model.
  - **own-paper:public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556** (0.842): Hypothesis H1, which posits that higher renewable energy consumption is associated with lower stunting rates, is supported by the data.
