# Impact of Digital Access on Economic Growth and Poverty in India and Similar Economies

*Domain:* economic-development · *Created:* 2026-12-05 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Digital access significantly impacts economic growth and poverty reduction in India and similar economies.

## Problem statement

The study examines how digital access, such as mobile subscriptions and internet usage, impacts economic growth and poverty in India and similar economies, addressing the relevance of digital infrastructure in development.

**Research question.** How does digital access affect economic growth and poverty in India and similar economies?

**Hypotheses.**

- H1: Higher digital access, measured by mobile cellular subscriptions, is associated with higher GDP growth.
- H2: Increased access to the Internet is linked to a reduction in poverty rates.

## What this research does

The research analyzed data on digital access and economic indicators from 2000 to 2023 across India and six comparator countries, using statistical models to assess the relationship between digital access and economic growth and poverty reduction.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Higher mobile subscriptions correlate with a 13.62% increase in GDP growth (per 100 people)
- An increase in internet access by 1% of the population is associated with a 0.77% decrease in GDP growth
- GDP per capita increased by 194.7% over the study period
- Poverty rates in India fell from 46.4% in 2004 to 2.6% in 2023
- India's GDP growth rate was 7.21% in 2023, the highest among the comparator countries

## Proposed solutions

1. Increase investment in mobile infrastructure to boost GDP growth
2. Implement policies to enhance internet access, particularly in rural areas, to mitigate its negative impact on GDP growth
3. Promote digital literacy programs to maximize the benefits of increased digital access
4. Target poverty reduction strategies towards regions with lower internet penetration
5. Encourage innovation and entrepreneurship through improved digital connectivity

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Ridge (FE)** | Country FE, Random forest, Pooled OLS, Country FE + trends, First-difference OLS, Gradient boosting |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Ridge (FE) | 0.4647 | 43.637 |
| 2 | Country FE | 0.4656 | 43.771 |
| 3 | Random forest | 0.5154 | 47.432 |
| 4 | Pooled OLS | 0.5458 | 53.674 |
| 5 | Country FE + trends | 0.5782 | 53.92 |
| 6 | First-difference OLS | 0.6209 | 43.919 |
| 7 | Gradient boosting | 0.6298 | 48.414 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Ridge (FE)** (selected) | **56.36%** | held-out years |
| Explanatory baseline: Pooled OLS | 46.33% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **19.09%** (REVIEW)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
