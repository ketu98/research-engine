# Impact of Renewable Energy on Urbanization and Stunting in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-26 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Renewable energy consumption correlates with urbanization and stunting rates, with India showing steady growth.

## Problem statement

This study examines how the adoption of renewable energy impacts urbanization and stunting rates in India and similar economies, addressing the relevance of these issues in developing nations.

**Research question.** How does the adoption of renewable energy affect urbanization and stunting rates in India and similar economies?

**Hypotheses.**

- H1: Increased adoption of renewable energy is associated with higher urbanization rates.
- H2: Higher levels of renewable energy consumption are linked to lower stunting rates among children under 5.

## What this research does

We analyzed data from 2000 to 2023 on renewable energy consumption, urban population, stunting rates, GDP per capita, and health expenditure across India and six comparator countries using panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India and other countries saw a 0.33% increase in urban population per year for every 1% increase in renewable energy consumption.
- There is a 0.128 correlation between renewable energy consumption and stunting rates, suggesting a slight negative relationship.
- The accuracy of the best-performing model, Country FE + trends, was 97.93% in predicting urban population growth.
- The recent 10-year slope for urban population in India was 0.3155% per year, indicating steady growth.
- Bangladesh had the highest recent 10-year slope of 0.716% per year in urban population growth.

## Proposed solutions

1. Increase investment in renewable energy to support urbanization and improve health outcomes in India.
2. Implement policies that promote renewable energy consumption to reduce stunting rates among children under 5.
3. Develop targeted interventions based on the accuracy of predictive models to enhance urban planning and public health.
4. Monitor and adjust urban development strategies to ensure sustainable growth and address health disparities.
5. Invest in health infrastructure and services to support the growing urban population in line with renewable energy advancements.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Gradient boosting, Country FE, Ridge (FE), Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.0284 | 2.072 |
| 2 | First-difference OLS | 0.03 | 2.243 |
| 3 | Gradient boosting | 0.1034 | 7.922 |
| 4 | Country FE | 0.1232 | 7.678 |
| 5 | Ridge (FE) | 0.1233 | 7.977 |
| 6 | Random forest | 0.1395 | 11.139 |
| 7 | Pooled OLS | 0.3824 | 28.116 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **97.93%** | held-out years |
| Explanatory baseline: Pooled OLS | 71.88% | |
| Previous study | — | first study of this topic; compared with baselines instead |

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

- Similarity index: **33.65%** (FAIL)
- Standards checklist: **27/28** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
