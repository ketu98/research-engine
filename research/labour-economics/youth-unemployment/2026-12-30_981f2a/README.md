# Jobless Growth and Youth Unemployment in India and Emerging Economies

*Domain:* labour-economics · *Created:* 2026-12-30 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Youth unemployment persists despite economic growth due to weak associations with GDP and mismatched tertiary education.

## Problem statement

Youth unemployment remains high in India and emerging economies despite economic growth, a phenomenon known as jobless growth. This study examines the role of tertiary enrolment and female labour-force participation in this issue.

**Research question.** Why does youth unemployment remain high despite economic growth, and what role do tertiary enrolment and female participation play?

**Hypotheses.**

- H1: GDP growth has a weak association with youth unemployment (jobless growth).
- H2: Rising tertiary enrolment without matching demand raises educated youth unemployment.

## What this research does

We analyzed data from 1995 to 2024 on youth unemployment (15-24), GDP growth, tertiary enrolment, and female labour-force participation across India and six other emerging economies, using panel regression and forecasting models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Youth unemployment in India decreased by 4.46 percentage points from 1995 to 2024, while GDP growth decreased by 0.38 percentage points annually.
- Tertiary enrolment increased by 28.94 percentage points from 1995 to 2024, but its impact on youth unemployment was weak.
- Female labour-force participation showed a slight increase of 1.08 percentage points from 1995 to 2024, but it had a minimal effect on youth unemployment.
- GDP growth had a weak negative association with youth unemployment, supporting the hypothesis of jobless growth.
- The best predictive model was a gradient boosting algorithm, which accurately forecasted youth unemployment with an accuracy of 83.09%.

## Proposed solutions

1. Increase job creation in sectors that absorb educated youth, reducing the mismatch between tertiary education and job market demands.
2. Implement policies to enhance the employability of educated youth, such as vocational training and apprenticeships.
3. Promote gender equality in the labour market to fully utilize the potential of female workers.
4. Strengthen the alignment between educational curricula and industry needs to better prepare students for the job market.
5. Develop targeted interventions to address the specific challenges of jobless growth in emerging economies.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Theta** | Ensemble (top 3), Naive drift, Auto-ARIMA, Gradient-boosting AR, Ridge autoregression, Damped ETS(A,Ad,N), Log-linear trend, Holt ETS(A,A,N) |
| Explanatory model | **Gradient boosting** | First-difference OLS, Random forest, Country FE + trends, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Theta | 16.507 | 3.794 | 4.496 |
| 2 | Ensemble (top 3) | 17.084 | 3.977 | 4.657 |
| 3 | Naive drift | 17.258 | 4.06 | 4.703 |
| 4 | Auto-ARIMA | 17.532 | 4.089 | 4.789 |
| 5 | Gradient-boosting AR | 17.635 | 4.129 | 4.804 |
| 6 | Ridge autoregression | 17.638 | 4.177 | 4.811 |
| 7 | Damped ETS(A,Ad,N) | 19.376 | 4.422 | 5.222 |
| 8 | Log-linear trend | 19.617 | 4.413 | 5.303 |
| 9 | Holt ETS(A,A,N) | 20.152 | 4.618 | 5.427 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Gradient boosting | 0.2178 | 16.911 |
| 2 | First-difference OLS | 0.2294 | 16.939 |
| 3 | Random forest | 0.2506 | 20.572 |
| 4 | Country FE + trends | 0.2743 | 22.26 |
| 5 | Country FE | 0.285 | 23.6 |
| 6 | Ridge (FE) | 0.2907 | 24.694 |
| 7 | Pooled OLS | 0.5758 | 42.261 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Theta** (selected) | **83.49%** | CV MAPE 16.51% |
| Forecasting baseline: Naive drift | 82.74% | selected model is +0.75 pp better |
| Explanatory: **Gradient boosting** (selected) | **83.09%** | held-out years |
| Explanatory baseline: Pooled OLS | 57.74% | |
| Previous study (2026-12-26): Theta, as reported | 83.49% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 83.49% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **49.18%** (FAIL)
- Standards checklist: **27/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
