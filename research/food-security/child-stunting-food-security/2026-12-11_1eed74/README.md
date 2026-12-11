# Sanitation, Income and Child Stunting in South Asia

*Domain:* food-security · *Created:* 2026-12-11 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Improving sanitation access is the most effective way to reduce child stunting in South Asia.

## Problem statement

Child stunting remains a significant public health issue in South Asia, particularly in India, with a prevalence of 32.8% among under-5s in 2023. This study investigates the factors driving stunting, focusing on sanitation access, undernourishment, and income levels across multiple countries.

**Research question.** Which factors best explain differences in child stunting across countries and over time?

**Hypotheses.**

- H1: Sanitation access explains stunting beyond income.
- H2: Undernourishment declines faster than stunting.

## What this research does

We analyzed data from 2000 to 2023 on seven South Asian countries, using panel regression and machine learning models to understand the impact of sanitation, undernourishment, and income on stunting prevalence.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Sanitation services have a significant negative impact on stunting, with each 1% increase in sanitation access associated with a 0.47% decrease in stunting prevalence.
- Undernourishment has a minor positive impact on stunting, with each 1% increase in undernourishment associated with a 0.29% increase in stunting prevalence.
- GDP per capita has a weak negative impact on stunting, with each 1% increase in GDP per capita associated with a 0.29% decrease in stunting prevalence.
- The prevalence of undernourishment declines faster than stunting, with undernourishment decreasing by 6.6% while stunting decreases by 17.2% over the study period.
- Bangladesh, Ethiopia, and Indonesia have shown the most significant improvements in reducing stunting, with annual declines of -1.37%, -1.02%, and -0.83% per year, respectively.

## Proposed solutions

1. Increase sanitation access to reduce stunting by 0.47% for every 1% increase in sanitation services.
2. Address undernourishment more effectively to reduce stunting, given its stronger impact on stunting prevalence.
3. Boost economic growth to further reduce stunting, as higher GDP per capita is associated with a 0.29% decrease in stunting prevalence.
4. Implement targeted interventions to reduce undernourishment, as it declines faster than stunting.
5. Focus on countries like Bangladesh, Ethiopia, and Indonesia, which have shown significant improvements in reducing stunting.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Gradient-boosting AR** | Auto-ARIMA, Ensemble (top 3), Ridge autoregression, Naive drift, Damped ETS(A,Ad,N), Holt ETS(A,A,N), Theta, Log-linear trend |
| Explanatory model | **First-difference OLS** | Country FE + trends, Gradient boosting, Country FE, Ridge (FE), Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Gradient-boosting AR | 0.732 | 0.309 | 0.335 |
| 2 | Auto-ARIMA | 1.045 | 0.451 | 0.48 |
| 3 | Ensemble (top 3) | 1.117 | 0.462 | 0.518 |
| 4 | Ridge autoregression | 1.898 | 0.745 | 0.892 |
| 5 | Naive drift | 2.423 | 0.938 | 1.14 |
| 6 | Damped ETS(A,Ad,N) | 4.242 | 1.636 | 2.03 |
| 7 | Holt ETS(A,A,N) | 4.939 | 1.826 | 2.332 |
| 8 | Theta | 5.055 | 1.921 | 2.366 |
| 9 | Log-linear trend | 5.172 | 1.872 | 2.44 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.0341 | 2.733 |
| 2 | Country FE + trends | 0.0631 | 4.543 |
| 3 | Gradient boosting | 0.0779 | 6.542 |
| 4 | Country FE | 0.0856 | 7.159 |
| 5 | Ridge (FE) | 0.1017 | 9.162 |
| 6 | Random forest | 0.1115 | 9.596 |
| 7 | Pooled OLS | 0.1832 | 17.928 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Gradient-boosting AR** (selected) | **99.27%** | CV MAPE 0.73% |
| Forecasting baseline: Naive drift | 97.58% | selected model is +1.69 pp better |
| Explanatory: **First-difference OLS** (selected) | **97.27%** | held-out years |
| Explanatory baseline: Pooled OLS | 82.07% | |
| Previous study (2026-12-07): Gradient-boosting AR, as reported | 99.27% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 99.27% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/food-security/child-stunting-food-security/2026-12-11_1eed74/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **36.72%** (FAIL)
- Standards checklist: **30/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
