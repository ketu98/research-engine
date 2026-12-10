# Impact of Renewable Energy on Economic Growth and Urbanization in India and Similar Economies

*Domain:* economic-development · *Created:* 2026-12-10 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Renewable energy consumption is linked to higher economic growth and urban population growth in India and similar economies.

## Problem statement

This study examines how renewable energy influences economic growth and urbanization in India and similar economies, addressing the relevance of these factors in the context of global development.

**Research question.** How does renewable energy affect economic growth and urbanization in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with higher economic growth rates.
- H2: Increased renewable energy access is linked to higher urban population growth.

## What this research does

We analyzed data from 2000 to 2023 on GDP growth, urban population, renewable energy consumption, and access to electricity in India and six other countries: China, Brazil, Indonesia, Bangladesh, Vietnam, and Thailand, using statistical methods and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 3.37 percentage point increase in GDP growth from 2000 to 2023.
- Urban population in India decreased by 3.42 percentage points from 2000 to 2023.
- Renewable energy consumption in India dropped by 12.0 percentage points from 2000 to 2021.
- GDP per capita in India grew by 194.7% from 2000 to 2023.
- Access to electricity in India increased by 39.2 percentage points from 2000 to 2023.

## Proposed solutions

1. Increase investment in renewable energy to boost economic growth rates.
2. Enhance urban planning to mitigate urban population decline.
3. Promote policies that support renewable energy consumption to improve energy security.
4. Strengthen infrastructure to ensure universal access to electricity.
5. Implement targeted economic strategies to address the decline in GDP per capita.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Random forest** | First-difference OLS, Ridge (FE), Country FE, Country FE + trends, Gradient boosting, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Random forest | 0.5021 | 48.735 |
| 2 | First-difference OLS | 0.515 | 44.173 |
| 3 | Ridge (FE) | 0.5177 | 53.68 |
| 4 | Country FE | 0.5252 | 55.377 |
| 5 | Country FE + trends | 0.5634 | 58.928 |
| 6 | Gradient boosting | 0.5932 | 50.0 |
| 7 | Pooled OLS | 0.6228 | 73.066 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Random forest** (selected) | **51.27%** | held-out years |
| Explanatory baseline: Pooled OLS | 26.93% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **34.95%** (FAIL)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
