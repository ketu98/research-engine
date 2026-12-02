# Fine Particulate Pollution and Its Mortality Burden: Cross-Country Evidence and Policy Levers

*Domain:* public-health · *Created:* 2026-12-02 · *Status:* complete · *Writer model:* github (openai/gpt-4.1-mini)

> **In one line:** Fine Particulate Pollution and Its Mortality Burden: Cross-Country Evidence and Policy Levers

## Problem statement

How strongly is PM2.5 exposure associated with air-pollution mortality across countries, and how do income growth and clean-energy access modify it?

**Research question.** How strongly is PM2.5 exposure associated with air-pollution mortality across countries, and how do income growth and clean-energy access modify it?

**Hypotheses.**

- H1: Higher mean PM2.5 exposure is associated with higher attributable mortality after controlling for income.
- H2: Access to clean cooking fuels is associated with lower mortality at a given exposure.

## What this research does

Open data were analysed with trend, decomposition, regression and forecasting models selected by cross-validation.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings


## Proposed solutions

1. See the Discussion section of the paper.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Paper writing (LLM) | github (openai/gpt-4.1-mini) | — |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **16.09%** (REVIEW)
- Standards checklist: **21/26** passed, None pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
