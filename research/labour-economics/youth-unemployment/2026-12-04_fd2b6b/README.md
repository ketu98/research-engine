# Jobless Growth and Youth Unemployment in India and Emerging Economies

*Domain:* labour-economics · *Created:* 2026-12-04 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Economic growth alone does not reduce youth unemployment; aligning education with job market demands is crucial.

## Problem statement

Youth unemployment remains high in India and other emerging economies despite economic growth, a phenomenon known as jobless growth. This issue is critical as it affects young people's economic prospects and social stability, especially in countries like India.

**Research question.** Why does youth unemployment remain high despite economic growth, and what role do tertiary enrolment and female participation play?

**Hypotheses.**

- H1: GDP growth has a weak association with youth unemployment (jobless growth).
- H2: Rising tertiary enrolment without matching demand raises educated youth unemployment.

## What this research does

We analyzed data from 1995 to 2024, focusing on India and six other emerging economies, using World Bank WDI data. We employed statistical methods, including panel regression and machine learning models, to explore the relationship between GDP growth, tertiary school enrolment, and female labour-force participation with youth unemployment.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Youth unemployment in India was 15.75% in 2024, despite a GDP growth rate of 7.10% over the same period.
- Tertiary school enrolment increased by 28.94 percentage points, but its impact on reducing youth unemployment was minimal.
- Female labour-force participation showed a slight increase of 1.08 percentage points, but it did not significantly affect youth unemployment rates.
- GDP growth had a weak negative association with youth unemployment, indicating that economic growth alone does not effectively reduce youth unemployment.
- The panel regression model showed that tertiary school enrolment and female labour-force participation had no significant effect on youth unemployment.

## Proposed solutions

1. Implement policies that align educational programs with job market demands to reduce educated youth unemployment.
2. Increase job creation and training programs to match the growing number of tertiary school graduates.
3. Promote gender equality in the labour market to enhance female participation and reduce gender disparities in employment.
4. Focus on inclusive economic growth strategies that directly address the needs of the youth job market.
5. Develop targeted interventions to improve the employability of tertiary graduates and bridge the skills gap.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Theta** | Ensemble (top 3), Naive drift, Auto-ARIMA, Gradient-boosting AR, Ridge autoregression, Damped ETS(A,Ad,N), Log-linear trend, Holt ETS(A,A,N) |
| Explanatory model | **Gradient boosting** | First-difference OLS, Random forest, Country FE, Country FE + trends, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Theta | 16.507 | 3.794 | 4.496 |
| 2 | Ensemble (top 3) | 17.094 | 3.979 | 4.66 |
| 3 | Naive drift | 17.258 | 4.06 | 4.703 |
| 4 | Auto-ARIMA | 17.558 | 4.094 | 4.795 |
| 5 | Gradient-boosting AR | 17.635 | 4.129 | 4.804 |
| 6 | Ridge autoregression | 17.638 | 4.177 | 4.811 |
| 7 | Damped ETS(A,Ad,N) | 19.376 | 4.422 | 5.222 |
| 8 | Log-linear trend | 19.617 | 4.413 | 5.303 |
| 9 | Holt ETS(A,A,N) | 20.152 | 4.618 | 5.427 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Gradient boosting | 0.2187 | 16.746 |
| 2 | First-difference OLS | 0.2396 | 17.716 |
| 3 | Random forest | 0.2641 | 21.848 |
| 4 | Country FE | 0.2824 | 23.821 |
| 5 | Country FE + trends | 0.2874 | 24.382 |
| 6 | Ridge (FE) | 0.3054 | 26.104 |
| 7 | Pooled OLS | 0.5702 | 41.485 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Theta** (selected) | **83.49%** | CV MAPE 16.51% |
| Forecasting baseline: Naive drift | 82.74% | selected model is +0.75 pp better |
| Explanatory: **Gradient boosting** (selected) | **83.25%** | held-out years |
| Explanatory baseline: Pooled OLS | 58.52% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/labour-economics/youth-unemployment/2026-12-04_fd2b6b/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **17.22%** (REVIEW)
- Standards checklist: **30/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
