# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **34.18%**, largest single source 14.6%, 16 close-paraphrase flag(s).

Words checked: 2753 · Sources compared: 63

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 402 | 14.6 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 400 | 14.53 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 398 | 14.46 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 396 | 14.38 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 384 | 13.95 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 378 | 13.73 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 377 | 13.69 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 359 | 13.04 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 348 | 12.64 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 343 | 12.46 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 334 | 12.13 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 311 | 11.3 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 307 | 11.15 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 289 | 10.5 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 282 | 10.24 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The paper makes several contributions to the literature.
  - **own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0** (1.0): This paper makes several contributions to the literature.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is prevalence of stunting, height for age (% of children under 5).
  - **own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5** (1.0): The outcome variable is prevalence of stunting, height for age (% of children under 5).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Table provides a descriptive analysis of the key indicators for each country.
  - **own-paper:water/water-stress-agriculture/2026-12-06_2b1e79** (1.0): Table provides a descriptive analysis of the key indicators for each country.
- **Paper:** In the panel regression analysis, the two-way fixed effects Ordinary Least Squares (OLS) model was used to examine the impact of digital access on stunting, controlling for country and year effects, with standard errors clustered by country Table.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (0.815): In the panel regression analysis, the two-way fixed effects OLS model was used to examine the impact of renewable energy consumption on stunting, controlling for country and year effects, with standard errors clustered by country.
- **Paper:** To address the findings, we propose the following concrete solutions:

1.
  - **own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7** (0.841): Based on these findings, we propose the following concrete solutions:
1.
- **Paper:** Agricultural Extension Services: Integrate digital tools into agricultural extension services to provide farmers with real-time information on weather, market prices, and best practices.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (0.938): Agricultural Extension Services: Integrate digital technologies into agricultural extension services to provide farmers with real-time information on weather, market prices, and best practices.
