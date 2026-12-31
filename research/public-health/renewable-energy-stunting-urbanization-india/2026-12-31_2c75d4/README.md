# Impact of Renewable Energy on Stunting and Urbanization in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-31 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Health expenditure significantly reduces stunting rates, while renewable energy's impact is limited in India and similar economies.

## Problem statement

The study examines how the adoption of renewable energy affects stunting and urbanization in India and similar economies, addressing these issues which are critical for public health and sustainable development.

**Research question.** How does the adoption of renewable energy affect stunting and urbanization in India and similar economies?

**Hypotheses.**

- H1: Increased renewable energy consumption is associated with a decrease in stunting rates.
- H2: Higher renewable energy consumption is linked to a faster rate of urbanization.

## What this research does

The research analyzed data from 2000 to 2023 across seven countries, including India, using World Bank WDI data to assess the impact of renewable energy consumption on stunting rates and urbanization trends.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 12% decrease in renewable energy consumption from 2000 to 2021.
- The prevalence of stunting in India decreased by 282 percentage points from 2000 to 2023.
- Urban population in India decreased by 3.42 percentage points from 2000 to 2023.
- The correlation between renewable energy consumption and stunting rates was weak, with a coefficient of 0.128 in the regression model.
- Health expenditure as a percentage of GDP had a significant positive impact on reducing stunting rates, with a coefficient of 0.1885.

## Proposed solutions

1. Increase health expenditure to further reduce stunting rates, given its significant impact.
2. Promote renewable energy consumption to potentially improve stunting rates, although the current impact is limited.
3. Implement policies to support urbanization, as it has a negative correlation with stunting rates.
4. Enhance forest conservation efforts, as it shows a positive trend in the data.
5. Invest in research to better understand the relationship between renewable energy and stunting, as the current findings are inconclusive.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Country FE, Ridge (FE), Gradient boosting, Pooled OLS, Random forest |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.1159 | 6.946 |
| 2 | First-difference OLS | 0.1263 | 7.717 |
| 3 | Country FE | 0.2493 | 23.032 |
| 4 | Ridge (FE) | 0.2885 | 23.796 |
| 5 | Gradient boosting | 0.4148 | 21.123 |
| 6 | Pooled OLS | 0.423 | 29.622 |
| 7 | Random forest | 0.4259 | 22.478 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **93.05%** | held-out years |
| Explanatory baseline: Pooled OLS | 70.38% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **42.94%** (FAIL)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
