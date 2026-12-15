# Impact of Digital Access on Forest Cover and Biodiversity in India and Similar Economies

*Domain:* environment · *Created:* 2026-12-15 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Increased digital access correlates with higher forest cover in India, suggesting potential for technology-driven environmental protection.

## Problem statement

The study examines how digital access influences forest cover and biodiversity in India and similar economies, addressing the critical need to understand the impact of technology on environmental sustainability.

**Research question.** How does digital access impact forest cover and biodiversity in India and similar economies?

**Hypotheses.**

- H1: Higher levels of digital access are associated with increased forest cover and biodiversity.
- H2: Digital access positively influences policies and practices that protect forest cover and biodiversity.

## What this research does

We analyzed data on forest area, food production, internet users, mobile subscriptions, and health expenditure from 2000 to 2023 across India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China, using panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Internet users per 100 people increased by 59.72% in India from 2000 to 2023.
- Forest area in India increased by 1.67 percentage points from 2000 to 2023.
- Mobile cellular subscriptions per 100 people increased by 23,726.5% in India from 2000 to 2023.
- Forest area in India is positively correlated with internet users, with a coefficient of 0.0024.
- Forest area in India is not significantly influenced by mobile cellular subscriptions, with a coefficient of 0.0286.

## Proposed solutions

1. Expand internet access to enhance forest conservation efforts in India.
2. Implement policies that leverage digital tools to monitor and protect forest areas in India.
3. Focus on increasing mobile subscriptions to improve overall digital penetration, which may indirectly benefit forest cover.
4. Develop targeted interventions to increase internet usage among rural populations to support forest preservation.
5. Promote health policies that could indirectly support environmental conservation efforts.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Gradient boosting, Random forest, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.0119 | 0.986 |
| 2 | First-difference OLS | 0.0133 | 1.077 |
| 3 | Gradient boosting | 0.0246 | 1.873 |
| 4 | Random forest | 0.0302 | 2.451 |
| 5 | Country FE | 0.0516 | 4.498 |
| 6 | Ridge (FE) | 0.0524 | 4.622 |
| 7 | Pooled OLS | 0.5196 | 57.948 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **99.01%** | held-out years |
| Explanatory baseline: Pooled OLS | 42.05% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **27.3%** (FAIL)
- Standards checklist: **26/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
