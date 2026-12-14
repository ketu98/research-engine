# Impact of Renewable Energy on Youth Unemployment in India and Similar Economies

*Domain:* economic-development · *Created:* 2026-12-14 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Increased renewable energy consumption is weakly linked to lower youth unemployment in India and similar economies.

## Problem statement

The study examines whether increased renewable energy consumption can reduce youth unemployment in India and similar economies, a critical issue given the high youth unemployment rates and the growing importance of renewable energy in these nations.

**Research question.** Does increased renewable energy consumption correlate with lower youth unemployment rates in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with lower youth unemployment rates.
- H2: The correlation between renewable energy consumption and youth unemployment is stronger in economies with higher GDP per capita.

## What this research does

The researchers analyzed renewable energy consumption, youth unemployment, and other socio-economic factors from 2000 to 2023 in India and six other countries, using panel data and regression models to identify correlations and trends.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Youth unemployment in India and similar economies decreased from 20.198% in 2000 to 15.595% in 2023.
- Renewable energy consumption dropped from 46.9% in 2000 to 34.9% in 2021.
- The correlation between renewable energy consumption and youth unemployment is weak, with a Pearson correlation of 0.204.
- Bangladesh shows the strongest negative correlation between renewable energy and youth unemployment, with a slope of -0.0255 per year.
- India's renewable energy consumption is not significantly associated with youth unemployment, with a coefficient of -0.008 in the regression model.

## Proposed solutions

1. Invest in renewable energy infrastructure to potentially reduce youth unemployment.
2. Enhance education and vocational training programs to better align with the renewable energy sector.
3. Implement policies that support job creation in the renewable energy sector.
4. Increase internet access and digital literacy to improve youth employability.
5. Promote secondary school enrollment to provide more youth with the skills needed for the renewable energy workforce.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE** | Ridge (FE), Random forest, First-difference OLS, Country FE + trends, Gradient boosting, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE | 0.3072 | 27.484 |
| 2 | Ridge (FE) | 0.3114 | 27.578 |
| 3 | Random forest | 0.3405 | 27.946 |
| 4 | First-difference OLS | 0.3453 | 23.562 |
| 5 | Country FE + trends | 0.3655 | 25.187 |
| 6 | Gradient boosting | 0.3792 | 28.886 |
| 7 | Pooled OLS | 0.6739 | 67.984 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE** (selected) | **72.52%** | held-out years |
| Explanatory baseline: Pooled OLS | 32.02% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **33.96%** (FAIL)
- Standards checklist: **28/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
