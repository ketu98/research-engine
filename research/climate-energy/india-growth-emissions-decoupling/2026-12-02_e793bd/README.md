# India's Growth and CO2 Emissions: Relative Decoupling and the Coal Gap

*Domain:* climate-energy · *Created:* 2026-12-02 · *Status:* complete · *Writer model:* Claude (Anthropic), used in manual mode for this demonstration

> **In one line:** India's growth is only relatively decoupled from CO2: emissions keep rising toward about 4,663 Mt by 2035, and cleaning up coal-heavy energy is the missing lever.

## Problem statement

India is the world's third-largest emitter of fossil CO2 and one of its fastest-growing major economies. Whether it can keep raising living standards while bending its emissions curve, and whether its emissions-intensity targets (45% by 2030, 47% by 2035, from 2005) are on track, matters for India and for the world's climate goals.

**Research question.** How far has India's economic growth decoupled from its fossil CO2 emissions since 1990, which drivers (population, affluence, energy intensity, carbon intensity of energy) explain the change, and is the current trajectory consistent with India's 2030 emissions-intensity target?


**Hypotheses.**

- H1: India shows relative (weak) but not absolute decoupling of CO2 from GDP.
- H2: Falling energy intensity of GDP is the main offsetting driver, while carbon intensity of energy has barely improved because of coal dependence.
- H3: On current trends India meets its 2030 intensity target, but absolute emissions keep rising, so the target alone does not bend the emissions curve.

## What this research does

We built an annual panel of India and six comparator economies (1990-2025) from Our World in Data, measured decoupling, split emissions growth into population, income, energy-efficiency and fuel-mix effects (Kaya-LMDI), and compared nine forecasting and seven explanatory models by cross-validation before projecting emissions and intensity against the targets.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India's emissions rose 448.5% to 3,203 Mt in 2025; GDP grew faster (elasticity 0.77, weak decoupling) but emissions never fell in any period.
- Rising affluence added 1,832 Mt and population 710 Mt between 1990 and 2022; falling energy intensity offset 446 Mt, while a worsening carbon intensity of energy added 142 Mt.
- Coal still supplies 56.58% of primary energy and only 26.65% of electricity is low-carbon, versus 88.7% in Brazil and 64.4% in the United Kingdom.
- The best forecasting model (an ensemble of Theta, damped ETS and log-linear trend, CV MAPE 5.25%) projects about 4,663 Mt by 2035.
- On fossil CO2 per PPP dollar, intensity fell 14.5% (2005-2022) and is projected to reach only 20.5% by 2030, against 36% by 2020 in India's official inventory, so the target gap depends heavily on the metric.

## Proposed solutions

1. Make power-sector decarbonisation the central lever, because carbon intensity of energy is the only Kaya factor that worked against India: set firm coal-transition milestones alongside storage and grid integration for renewables.
2. Sustain and deepen the 2015-2020 efficiency gains, the period with the largest energy-intensity reduction, through industrial standards, efficient appliances and electrified transport.
3. Pair intensity targets with an absolute indicator such as a peaking year or emissions budget, since meeting the 45% target on this metric still means roughly 2,814 Mt in 2030.
4. Publish intensity progress under several metrics (CO2-only and all GHGs; PPP and national-accounts GDP) with an explicit reconciliation.
5. Adopt open, automated monitoring so the decomposition and target gap update with every data release.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Ensemble (top 3)** | Theta, Damped ETS(A,Ad,N), Log-linear trend, Holt ETS(A,A,N), Naive drift, Ridge autoregression, Auto-ARIMA, Gradient-boosting AR |
| Explanatory model | **First-difference OLS** | Country FE + trends, Country FE, Ridge (FE), Pooled OLS, Gradient boosting, Random forest |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Decomposition | Kaya identity, additive LMDI-I | — |
| Decoupling | Tapio elasticity | — |
| Paper writing (LLM) | Claude (Anthropic), used in manual mode for this demonstration | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Ensemble (top 3) | 5.254 | 173.263 | 1.624 |
| 2 | Theta | 5.546 | 174.478 | 1.784 |
| 3 | Damped ETS(A,Ad,N) | 6.722 | 217.354 | 2.132 |
| 4 | Log-linear trend | 8.491 | 259.773 | 2.675 |
| 5 | Holt ETS(A,A,N) | 8.508 | 265.626 | 2.651 |
| 6 | Naive drift | 8.523 | 265.992 | 2.655 |
| 7 | Ridge autoregression | 8.595 | 268.126 | 2.68 |
| 8 | Auto-ARIMA | 10.027 | 312.729 | 3.195 |
| 9 | Gradient-boosting AR | 13.111 | 417.87 | 4.251 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.0267 | 1.812 |
| 2 | Country FE + trends | 0.0434 | 3.496 |
| 3 | Country FE | 0.0549 | 4.214 |
| 4 | Ridge (FE) | 0.0566 | 4.628 |
| 5 | Pooled OLS | 0.0818 | 6.307 |
| 6 | Gradient boosting | 0.0947 | 7.471 |
| 7 | Random forest | 0.1496 | 12.603 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Ensemble (top 3)** (selected) | **94.75%** | CV MAPE 5.25% |
| Forecasting baseline: Naive drift | 91.48% | selected model is +3.27 pp better |
| Explanatory: **First-difference OLS** (selected) | **98.19%** | held-out years |
| Explanatory baseline: Pooled OLS | 93.69% | |
| Previous study (2026-12-02): Damped ETS(A,Ad,N), as reported | 89.76% | first version of this study: damped ETS alone, single hold-out back-test 2021-2025 (MAPE 10.24%); change +4.99 pp |
| Previous study's model, re-scored on today's identical test | 93.28% | like-for-like change +1.47 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **8.03%** (REVIEW)
- Standards checklist: **35/37** passed, 9 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_indexed_growth](figures/fig_indexed_growth.png)
![fig_decoupling](figures/fig_decoupling.png)
![fig_kaya_lmdi](figures/fig_kaya_lmdi.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
![fig_goal_gap](figures/fig_goal_gap.png)
