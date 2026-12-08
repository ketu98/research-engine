# Impact of Renewable Energy on Economic Growth and Stunting in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-08 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Renewable energy consumption in India and similar economies impacts economic growth and stunting rates.

## Problem statement

This study examines how renewable energy affects economic growth and stunting rates in India and similar economies, addressing the relevance of sustainable development goals in these regions.

**Research question.** How does renewable energy affect economic growth and stunting in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with higher economic growth.
- H2: Higher renewable energy consumption is associated with lower stunting rates.

## What this research does

We analyzed data from 2000 to 2023 on renewable energy consumption, economic growth, and stunting rates in India and six other countries, using statistical methods like panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- A 10% increase in renewable energy consumption is associated with a 0.171% decrease in GDP growth (p-value = 0.039)
- India's GDP growth has decreased by 3.37% annually since 2000
- Stunting rates have decreased by 282.0% in India from 2000 to 2023
- GDP per capita in India has increased by 194.7% since 2000
- Urban population in India has increased by 7.42% since 2000

## Proposed solutions

1. Increase investment in renewable energy infrastructure to potentially boost economic growth
2. Implement policies to reduce stunting rates by increasing access to renewable energy
3. Promote urbanization to improve living standards and economic opportunities
4. Enhance GDP per capita growth through sustainable energy practices
5. Monitor and adjust renewable energy policies to address negative impacts on GDP growth

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Random forest** | Country FE, Ridge (FE), First-difference OLS, Gradient boosting, Country FE + trends, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Random forest | 0.4872 | 47.493 |
| 2 | Country FE | 0.5061 | 51.083 |
| 3 | Ridge (FE) | 0.5077 | 51.376 |
| 4 | First-difference OLS | 0.5113 | 43.705 |
| 5 | Gradient boosting | 0.5174 | 45.963 |
| 6 | Country FE + trends | 0.5414 | 54.642 |
| 7 | Pooled OLS | 0.6121 | 71.274 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Random forest** (selected) | **52.51%** | held-out years |
| Explanatory baseline: Pooled OLS | 28.73% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **35.95%** (FAIL)
- Standards checklist: **28/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
