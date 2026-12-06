# Evolution of Water Stress and Agricultural Withdrawal in India: 1995 to 2022

*Domain:* water · *Created:* 2026-12-06 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** India's water stress increased by 9.48 percentage points from 1995 to 2022, driven by agricultural withdrawal and slow productivity gains.

## Problem statement

India faces increasing water stress, with agricultural water withdrawal contributing significantly. This study examines trends and drivers of water stress in India and other countries, highlighting the need for sustainable water management.

**Research question.** How is the level of water stress evolving, and how much is explained by agricultural withdrawal and irrigation expansion?

**Hypotheses.**

- H1: Water stress rises with the agricultural share of withdrawals.
- H2: Water productivity gains are too slow to offset withdrawal growth.

## What this research does

We analyzed data on agricultural water withdrawal, water productivity, population, and water stress from 1995 to 2022 using statistical and machine learning methods.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India's water stress increased by 9.48 percentage points from 1995 to 2022.
- Agricultural freshwater withdrawal remained high at 90.407% of total withdrawals in 2022.
- Water productivity improved by 330.2% from 1995 to 2022, but was insufficient to offset the growth in withdrawal.
- The level of water stress in India was 66.492% in 2022, higher than the global average.
- The correlation between water stress and agricultural withdrawal is weak, suggesting other factors are more influential.

## Proposed solutions

1. Implement water-saving irrigation techniques to reduce agricultural withdrawal.
2. Enhance water productivity through technological and policy interventions.
3. Develop and enforce water management policies to address the increasing water stress.
4. Promote water-efficient agricultural practices and crop diversification.
5. Strengthen monitoring and forecasting of water stress to inform timely interventions.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Gradient-boosting AR** | Damped ETS(A,Ad,N), Ensemble (top 3), Theta, Ridge autoregression, Auto-ARIMA, Naive drift, Holt ETS(A,A,N), Log-linear trend |
| Explanatory model | **Country FE + trends** | First-difference OLS, Country FE, Ridge (FE), Gradient boosting, Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Gradient-boosting AR | 0.046 | 0.034 | 0.052 |
| 2 | Damped ETS(A,Ad,N) | 0.173 | 0.119 | 0.198 |
| 3 | Ensemble (top 3) | 0.422 | 0.307 | 0.482 |
| 4 | Theta | 1.054 | 0.775 | 1.204 |
| 5 | Ridge autoregression | 1.78 | 1.31 | 2.034 |
| 6 | Auto-ARIMA | 2.418 | 1.781 | 2.764 |
| 7 | Naive drift | 2.42 | 1.782 | 2.765 |
| 8 | Holt ETS(A,A,N) | 2.973 | 2.095 | 3.398 |
| 9 | Log-linear trend | 5.082 | 3.449 | 5.808 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.0744 | 5.585 |
| 2 | First-difference OLS | 0.0805 | 5.799 |
| 3 | Country FE | 0.2004 | 15.257 |
| 4 | Ridge (FE) | 0.2356 | 19.084 |
| 5 | Gradient boosting | 0.2643 | 12.323 |
| 6 | Random forest | 0.373 | 15.953 |
| 7 | Pooled OLS | 0.5182 | 34.315 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Gradient-boosting AR** (selected) | **99.95%** | CV MAPE 0.05% |
| Forecasting baseline: Naive drift | 97.58% | selected model is +2.37 pp better |
| Explanatory: **Country FE + trends** (selected) | **94.42%** | held-out years |
| Explanatory baseline: Pooled OLS | 65.69% | |
| Previous study (2026-12-03): Gradient-boosting AR, as reported | 99.95% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 99.95% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/water/water-stress-agriculture/2026-12-06_2b1e79/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **27.4%** (FAIL)
- Standards checklist: **30/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
