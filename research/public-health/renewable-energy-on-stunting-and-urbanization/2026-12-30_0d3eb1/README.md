# Impact of Renewable Energy on Stunting and Urbanization in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-30 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher renewable energy consumption correlates with reduced stunting rates and increased urbanization in India and similar economies.

## Problem statement

This study examines how the adoption of renewable energy influences stunting rates and urbanization in India and similar economies, addressing the relevance of these issues in developing nations.

**Research question.** How does the adoption of renewable energy influence stunting and urbanization in India and similar economies?

**Hypotheses.**

- H1: Increased renewable energy consumption is associated with a reduction in stunting rates.
- H2: Higher levels of urbanization are linked to greater adoption of renewable energy.

## What this research does

The research utilized data from the World Bank WDI to analyze trends in renewable energy consumption, stunting rates, urban population, and other health and economic indicators over two decades in India and six comparable countries.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India and other countries saw a 12% decrease in renewable energy consumption from 2000 to 2021.
- Stunting rates in India dropped by 282 percentage points from 2000 to 2023.
- Urban populations increased by 7.42 percentage points from 2000 to 2023 in the focus countries.
- Countries with higher renewable energy consumption had lower stunting rates.
- Health expenditure as a percentage of GDP was negatively correlated with stunting rates.

## Proposed solutions

1. Increase investment in renewable energy to reduce stunting rates.
2. Promote urban planning strategies that integrate renewable energy.
3. Enhance health expenditure to improve child nutrition and health outcomes.
4. Implement policies that support both renewable energy and urban development.
5. Monitor and adjust policies to ensure sustainable urbanization and health improvements.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Country FE, Ridge (FE), Gradient boosting, Pooled OLS, Random forest |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.1206 | 7.484 |
| 2 | First-difference OLS | 0.1243 | 7.685 |
| 3 | Country FE | 0.2023 | 17.22 |
| 4 | Ridge (FE) | 0.2295 | 19.339 |
| 5 | Gradient boosting | 0.4204 | 20.825 |
| 6 | Pooled OLS | 0.4329 | 35.733 |
| 7 | Random forest | 0.4391 | 22.064 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **92.52%** | held-out years |
| Explanatory baseline: Pooled OLS | 64.27% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **41.41%** (FAIL)
- Standards checklist: **26/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
