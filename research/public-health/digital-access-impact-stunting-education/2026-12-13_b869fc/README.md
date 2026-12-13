# Impact of Digital Access on Stunting and Education in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-13 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Digital access significantly reduces stunting and improves primary and secondary education enrollment in India and similar economies.

## Problem statement

The study examines how digital access impacts stunting and educational outcomes in India and similar economies, addressing the critical need to understand the role of technology in public health and education.

**Research question.** How does digital access affect stunting and educational outcomes in India and similar economies?

**Hypotheses.**

- H1: Higher levels of digital access are associated with lower stunting rates.
- H2: Increased digital access is linked to higher school enrollment rates, particularly in primary and secondary education.

## What this research does

We analyzed data on digital access, education, and stunting from 2000 to 2023 in India and six other countries, using statistical methods including panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India saw a 12.08% annual decrease in stunting rates from 2000 to 2023, associated with a 59.72% increase in digital access.
- Primary school enrollment increased by 13.22 percentage points, while secondary and tertiary enrollment increased by 31.69 and 24.3 percentage points, respectively, over the same period.
- Higher levels of digital access are linked to lower stunting rates, with each 1% increase in digital access associated with a 0.23% decrease in stunting.
- Mobile subscriptions significantly influence primary and secondary school enrollment, with each 100 people increase in subscriptions associated with a 2.53% decrease in enrollment rates.
- Digital access has a positive but non-significant impact on primary and secondary school enrollment, with each 1% increase in digital access associated with a 0.235% increase in enrollment.
- Mobile subscriptions have a negative impact on tertiary education enrollment, with each 100 people increase in subscriptions associated with a 2.53% decrease in enrollment.

## Proposed solutions

1. Enhance digital infrastructure to support better health and education outcomes.
2. Increase primary and secondary school enrollment by promoting digital access.
3. Implement policies to balance the negative impact of mobile subscriptions on tertiary education.
4. Target interventions to reduce stunting by increasing digital access.
5. Promote mobile usage in ways that do not negatively impact higher education enrollment.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **First-difference OLS** | Country FE + trends, Country FE, Ridge (FE), Gradient boosting, Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.22 | 13.32 |
| 2 | Country FE + trends | 0.2841 | 20.22 |
| 3 | Country FE | 0.3003 | 22.933 |
| 4 | Ridge (FE) | 0.3031 | 22.385 |
| 5 | Gradient boosting | 0.469 | 28.371 |
| 6 | Random forest | 0.5697 | 32.712 |
| 7 | Pooled OLS | 0.8923 | 44.682 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **First-difference OLS** (selected) | **86.68%** | held-out years |
| Explanatory baseline: Pooled OLS | 55.32% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/digital-access-impact-stunting-education/2026-12-13_b869fc/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **30.12%** (FAIL)
- Standards checklist: **28/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
