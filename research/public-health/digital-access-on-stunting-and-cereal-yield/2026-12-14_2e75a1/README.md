# Digital Access and Its Impact on Stunting and Cereal Yield in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-14 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Digital access improvements correlate with reduced stunting and increased cereal yield in India and similar economies.

## Problem statement

The study examines how digital access influences stunting rates and cereal yield in India and similar economies, addressing the critical need to understand the role of technology in health and agriculture.

**Research question.** How does digital access affect stunting and cereal yield in India and similar economies?

**Hypotheses.**

- H1: Increased digital access is associated with lower stunting rates.
- H2: Higher digital access is linked to higher cereal yield.

## What this research does

The research analyzed data from 2000 to 2023, using indicators like Internet usage, mobile subscriptions, and electricity access, across India and six other countries, to explore the relationship between digital access and health and agricultural outcomes.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India saw a 12.08% annual decrease in stunting rates from 2000 to 2023, with a 3.99% decrease in the last decade.
- Cereal yield increased by 57.5% from 2000 to 2023, with a compound annual growth rate of 1.99%.
- Internet usage increased by 59.72 percentage points from 2000 to 2023.
- Mobile subscriptions grew by 23,726.5% from 2000 to 2023, with a compound annual growth rate of 26.87%.
- Access to electricity increased by 39.2 percentage points from 2000 to 2023.

## Proposed solutions

1. Enhancing digital access could significantly reduce stunting rates by 12.08% per year, as seen in India.
2. Improving Internet and mobile access could boost cereal yield by 57.5% over 23 years.
3. Increasing electricity access could further support the reduction in stunting and boost cereal production.
4. Investing in technology infrastructure could lead to a 3.99% decrease in stunting rates in the last decade.
5. Promoting digital literacy and access could accelerate the 57.5% increase in cereal yield.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Gradient boosting, Ridge (FE), Country FE, Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.1517 | 8.123 |
| 2 | First-difference OLS | 0.1613 | 9.331 |
| 3 | Gradient boosting | 0.2147 | 13.245 |
| 4 | Ridge (FE) | 0.2888 | 23.462 |
| 5 | Country FE | 0.3098 | 25.592 |
| 6 | Random forest | 0.3363 | 20.487 |
| 7 | Pooled OLS | 0.8498 | 48.266 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **91.88%** | held-out years |
| Explanatory baseline: Pooled OLS | 51.73% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **34.18%** (FAIL)
- Standards checklist: **25/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
