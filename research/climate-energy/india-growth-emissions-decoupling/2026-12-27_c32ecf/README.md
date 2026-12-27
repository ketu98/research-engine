# India's Growth and CO2 Emissions: Relative Decoupling and the Coal Gap

*Domain:* climate-energy · *Created:* 2026-12-27 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** India's CO2 emissions have risen with GDP growth, but relative decoupling suggests potential for more sustainable development.

## Problem statement

India's economic growth has been accompanied by rising CO2 emissions, posing a challenge to achieving sustainable development goals. This study examines how India's CO2 emissions have decoupled from its GDP growth since 1990, identifying key drivers and their impact on emissions intensity.

**Research question.** How far has India's economic growth decoupled from its fossil CO2 emissions since 1990, which drivers (population, affluence, energy intensity, carbon intensity of energy) explain the change, and is the current trajectory consistent with India's 2030 emissions-intensity target?


**Hypotheses.**

- H1: India shows relative (weak) but not absolute decoupling of CO2 from GDP.
- H2: Falling energy intensity of GDP is the main offsetting driver, while carbon intensity of energy has barely improved because of coal dependence.
- H3: On current trends India meets its 2030 intensity target, but absolute emissions keep rising, so the target alone does not bend the emissions curve.

## What this research does

The research analyzed India's CO2 emissions, GDP, population, energy consumption, and other indicators from 1990 to 2025, using panel regression and decomposition methods to understand the drivers of emissions changes.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India shows relative decoupling of CO2 from GDP, with a 76.99% increase in CO2 emissions and a 575.3% increase in GDP from 1990 to 2025.
- Falling energy intensity of GDP is the main driver, while carbon intensity of energy has barely improved due to coal dependence.
- On current trends, India meets its 2030 emissions-intensity target, but absolute emissions keep rising, indicating the need for more aggressive action.
- India's emissions intensity of GDP reduced by 383.05% from 1990 to 2022, but the pace needs to accelerate to meet the 2030 and 2035 targets.
- Coal continues to dominate India's energy mix, contributing significantly to CO2 emissions, with a 481.9% increase from 1990 to 2025.

## Proposed solutions

1. Increase the share of renewables in the energy mix to reduce carbon intensity.
2. Enhance energy efficiency to further reduce energy intensity of GDP.
3. Implement stricter regulations on coal use and promote cleaner alternatives.
4. Boost investment in low-carbon technologies and infrastructure to support sustainable growth.
5. Strengthen policies to ensure that economic growth is more aligned with environmental goals.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Theta** | Ensemble (top 3), Damped ETS(A,Ad,N), Holt ETS(A,A,N), Log-linear trend, Naive drift, Ridge autoregression, Auto-ARIMA, Gradient-boosting AR |
| Explanatory model | **First-difference OLS** | Country FE + trends, Country FE, Ridge (FE), Pooled OLS, Gradient boosting, Random forest |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Decomposition | Kaya identity, additive LMDI-I | — |
| Decoupling | Tapio elasticity | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Theta | 5.546 | 174.478 | 1.784 |
| 2 | Ensemble (top 3) | 6.076 | 197.856 | 1.912 |
| 3 | Damped ETS(A,Ad,N) | 6.722 | 217.354 | 2.132 |
| 4 | Holt ETS(A,A,N) | 8.079 | 252.572 | 2.517 |
| 5 | Log-linear trend | 8.491 | 259.773 | 2.675 |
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
| Forecasting: **Theta** (selected) | **94.45%** | CV MAPE 5.55% |
| Forecasting baseline: Naive drift | 91.48% | selected model is +2.98 pp better |
| Explanatory: **First-difference OLS** (selected) | **98.19%** | held-out years |
| Explanatory baseline: Pooled OLS | 93.69% | |
| Previous study (2026-12-23): Ensemble (top 3), as reported | 94.75% | rolling-origin cross-validation; change -0.30 pp |
| Previous study's model, re-scored on today's identical test | 93.92% | like-for-like change +0.53 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/climate-energy/india-growth-emissions-decoupling/2026-12-27_c32ecf/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **51.74%** (FAIL)
- Standards checklist: **32/37** passed, 8 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_indexed_growth](figures/fig_indexed_growth.png)
![fig_decoupling](figures/fig_decoupling.png)
![fig_kaya_lmdi](figures/fig_kaya_lmdi.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
![fig_goal_gap](figures/fig_goal_gap.png)
