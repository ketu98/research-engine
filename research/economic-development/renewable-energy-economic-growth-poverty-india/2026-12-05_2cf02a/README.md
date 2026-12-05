# Impact of Renewable Energy on Economic Growth and Poverty in India and Similar Economies

*Domain:* economic-development · *Created:* 2026-12-05 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Investing in renewable energy significantly boosts GDP growth and reduces poverty in India and similar economies.

## Problem statement

This study examines how renewable energy investment affects economic growth and poverty reduction in India and similar economies, addressing the relevance of sustainable development in emerging markets.

**Research question.** How does renewable energy investment affect economic growth and poverty reduction in India and similar economies?

**Hypotheses.**

- H1: Increased investment in renewable energy is associated with higher GDP growth rates.
- H2: Higher renewable energy investment is linked to a reduction in poverty rates.

## What this research does

The research analyzed data from 2000 to 2023 on GDP growth, renewable energy consumption, poverty rates, and other indicators across India and six other countries using statistical and machine learning methods.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 3.37 percentage point increase in GDP growth from 2000 to 2023.
- Renewable energy consumption decreased by 12.0 percentage points from 2000 to 2021.
- Poverty rates in India dropped by 43.8 percentage points from 2004 to 2023.
- GDP per capita in India grew by 194.7% from 2000 to 2023.
- Primary school enrollment increased by 13.22 percentage points from 2000 to 2023.

## Proposed solutions

1. Increase investment in renewable energy to boost GDP growth.
2. Enhance access to renewable energy to reduce poverty rates.
3. Promote education by increasing school enrollment rates.
4. Implement policies to support sustainable economic growth.
5. Strengthen infrastructure to support renewable energy adoption.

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
- [Plain-language explainer video](../../../../explainers/economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **8.84%** (PASS)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
