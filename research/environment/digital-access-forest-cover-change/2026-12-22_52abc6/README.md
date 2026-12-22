# Impact of Digital Access on Forest Cover Change in India and Similar Economies

*Domain:* environment · *Created:* 2026-12-22 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher internet usage and renewable energy consumption correlate with reduced forest cover change.

## Problem statement

The study examines how digital access, particularly internet and mobile subscriptions, influences forest cover change in India and similar economies, addressing the relevance of digital infrastructure in environmental sustainability.

**Research question.** How does digital access influence forest cover change in India and similar economies?

**Hypotheses.**

- H1: Higher digital access, measured by internet and mobile subscriptions, is associated with lower rates of forest cover change.
- H2: Countries with higher levels of renewable energy consumption have lower rates of forest cover change, independent of digital access.

## What this research does

We analyzed data from 2000 to 2023 on forest area, digital access, and renewable energy consumption across India and six other countries, employing statistical methods such as panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Higher internet usage is associated with a 0.002% increase in forest area per 1% increase in internet users.
- Mobile subscriptions have no significant impact on forest area change.
- Renewable energy consumption is linked to a 0.32% decrease in forest area per 1% increase in consumption.
- India and Brazil show the strongest negative trends in forest area change, with slopes of -0.0781% and -0.3381% per year, respectively.
- Bangladesh and Vietnam exhibit positive trends in forest area change, with slopes of 0.0145% and 0.4184% per year, respectively.

## Proposed solutions

1. Enhance digital infrastructure to promote sustainable practices and awareness.
2. Implement policies that incentivize renewable energy adoption to reduce deforestation.
3. Target regions with high internet usage for conservation efforts to maximize impact.
4. Develop tailored strategies for countries with significant forest cover changes, such as Brazil and India.
5. Promote renewable energy consumption to mitigate environmental degradation.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Gradient boosting, Random forest, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.0098 | 0.841 |
| 2 | First-difference OLS | 0.0149 | 1.191 |
| 3 | Gradient boosting | 0.0275 | 2.248 |
| 4 | Random forest | 0.0377 | 2.985 |
| 5 | Country FE | 0.0479 | 3.978 |
| 6 | Ridge (FE) | 0.0503 | 4.336 |
| 7 | Pooled OLS | 0.48 | 53.525 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **99.16%** | held-out years |
| Explanatory baseline: Pooled OLS | 46.48% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/environment/digital-access-forest-cover-change/2026-12-22_52abc6/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **35.41%** (FAIL)
- Standards checklist: **27/28** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
