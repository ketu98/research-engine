# India's Economic Growth and CO2 Emissions: Relative Decoupling, Coal Dependence, and Policy Implications, 1990-2025

*Domain:* climate-energy · *Created:* 2026-12-23 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** India's economic growth and CO2 emissions are decoupling relative to GDP, but absolute emissions continue to rise, necessitating more robust policies.

## Problem statement

India's economic growth has been accompanied by rising CO2 emissions, posing a significant challenge to meeting its 2030 emissions-intensity targets. This study investigates the extent of decoupling between economic growth and CO2 emissions in India and other countries, focusing on key drivers such as population, affluence, energy intensity, and carbon intensity of energy.

**Research question.** How far has India's economic growth decoupled from its fossil CO2 emissions since 1990, which drivers (population, affluence, energy intensity, carbon intensity of energy) explain the change, and is the current trajectory consistent with India's 2030 emissions-intensity target?


**Hypotheses.**

- H1: India shows relative (weak) but not absolute decoupling of CO2 from GDP.
- H2: Falling energy intensity of GDP is the main offsetting driver, while carbon intensity of energy has barely improved because of coal dependence.
- H3: On current trends India meets its 2030 intensity target, but absolute emissions keep rising, so the target alone does not bend the emissions curve.

## What this research does

We analyzed CO2 emissions, GDP, population, energy consumption, and other indicators from 1990 to 2025 using panel regression and Kaya identity decomposition. The study employed a two-way fixed effects OLS model and an Additive LMDI-I decomposition to understand the drivers of CO2 emissions.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India shows relative decoupling of CO2 from GDP, but not absolute decoupling, with an elasticity of 0.769 over the 1990-2022 period.
- Falling energy intensity is the main driver, while carbon intensity of energy has barely improved due to coal dependence, contributing to a 5.16% compound annual growth rate in CO2 from coal.
- On current trends, India is projected to meet its 2030 intensity target, but absolute emissions continue to rise, indicating the need for more aggressive policies.
- India's emissions intensity of GDP decreased by 14.5% from 2005 to 2022, falling short of the required 36% reduction by 2020.
- The ensemble model predicts a 20.5% reduction in emissions intensity by 2030, but this is insufficient to meet the 45% reduction target set by India's NDC.

## Proposed solutions

1. Increase the share of low-carbon energy sources to reduce carbon intensity of energy and support decoupling.
2. Implement policies to improve energy efficiency and reduce energy intensity of GDP.
3. Promote renewable energy adoption to decrease reliance on coal and reduce CO2 emissions.
4. Strengthen national policies to ensure the required annual reduction in emissions intensity is achieved.
5. Develop and enforce stricter environmental regulations to control emissions growth.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Ensemble (top 3)** | Theta, Damped ETS(A,Ad,N), Log-linear trend, Holt ETS(A,A,N), Naive drift, Ridge autoregression, Auto-ARIMA, Gradient-boosting AR |
| Explanatory model | **First-difference OLS** | Country FE + trends, Country FE, Ridge (FE), Pooled OLS, Gradient boosting, Random forest |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Decomposition | Kaya identity, additive LMDI-I | — |
| Decoupling | Tapio elasticity | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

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
| Previous study (2026-12-19): Theta, as reported | 94.45% | rolling-origin cross-validation; change +0.30 pp |
| Previous study's model, re-scored on today's identical test | 94.45% | like-for-like change +0.30 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **48.72%** (FAIL)
- Standards checklist: **31/37** passed, 8 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_indexed_growth](figures/fig_indexed_growth.png)
![fig_decoupling](figures/fig_decoupling.png)
![fig_kaya_lmdi](figures/fig_kaya_lmdi.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
![fig_goal_gap](figures/fig_goal_gap.png)
