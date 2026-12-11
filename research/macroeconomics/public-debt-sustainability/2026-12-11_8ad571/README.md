# Sustainability of General Government Debt in Emerging Markets: Evidence from Growth and Inflation Dynamics

*Domain:* macroeconomics · *Created:* 2026-12-11 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.

## Problem statement

Is the general government debt ratio on a sustainable path given growth and inflation dynamics?

**Research question.** Is the general government debt ratio on a sustainable path given growth and inflation dynamics?

**Hypotheses.**

- H1: Nominal growth above interest costs stabilises debt ratios.
- H2: Post-2020 debt levels remain structurally higher.

## What this research does

Open data were analysed with trend, decomposition, regression and forecasting models selected by cross-validation.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
- The best forecasting model projects about 79 by 2039.

## Proposed solutions

1. See the Discussion section of the paper.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Theta** | Ridge autoregression, Ensemble (top 3), Naive drift, Damped ETS(A,Ad,N), Holt ETS(A,A,N), Auto-ARIMA, Log-linear trend, Gradient-boosting AR |
| Explanatory model | **First-difference OLS** | Random forest, Gradient boosting, Ridge (FE), Country FE + trends, Pooled OLS, Country FE |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Theta | 4.503 | 4.124 | 1.643 |
| 2 | Ridge autoregression | 5.011 | 4.548 | 1.831 |
| 3 | Ensemble (top 3) | 5.165 | 4.739 | 1.883 |
| 4 | Naive drift | 6.092 | 5.612 | 2.214 |
| 5 | Damped ETS(A,Ad,N) | 10.492 | 9.296 | 3.838 |
| 6 | Holt ETS(A,A,N) | 10.692 | 9.574 | 3.91 |
| 7 | Auto-ARIMA | 12.538 | 11.883 | 4.574 |
| 8 | Log-linear trend | 13.34 | 11.442 | 4.892 |
| 9 | Gradient-boosting AR | 15.785 | 14.651 | 5.751 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.2542 | 17.23 |
| 2 | Random forest | 0.4839 | 42.083 |
| 3 | Gradient boosting | 0.5242 | 50.625 |
| 4 | Ridge (FE) | 0.5461 | 47.69 |
| 5 | Country FE + trends | 0.7851 | 137.362 |
| 6 | Pooled OLS | 0.7853 | 137.301 |
| 7 | Country FE | 0.7853 | 137.301 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Theta** (selected) | **95.50%** | CV MAPE 4.50% |
| Forecasting baseline: Naive drift | 93.91% | selected model is +1.59 pp better |
| Explanatory: **First-difference OLS** (selected) | **82.77%** | held-out years |
| Explanatory baseline: Pooled OLS | -37.30% | |
| Previous study (2026-12-08): Theta, as reported | 95.50% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 95.50% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/macroeconomics/public-debt-sustainability/2026-12-11_8ad571/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **29.35%** (FAIL)
- Standards checklist: **24/32** passed, 8 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
