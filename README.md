# research-engine

An autonomous research assistant that turns a topic into a journal-style paper. It:

1. **Plans** the study: research question, hypotheses, indicators, comparator countries.
2. **Pulls the data itself** from World Bank, IMF, OECD, data.gov.in, Our World in Data, Kaggle, Hugging Face or any CSV URL.
3. **Finds the literature** on OpenAlex, Semantic Scholar and arXiv, plus curated, verified references.
4. **Analyses** the data: descriptive statistics, HAC trend tests, growth-rate correlations, two-way fixed-effects
   panel regression, back-tested ETS forecasts, Tapio decoupling, Kaya-LMDI decomposition and target-gap analysis.
5. **Draws publication figures** (300 dpi PNG plus vector PDF, IEEE column widths).
6. **Writes the paper** with a free AI model, using *only* the computed numbers. Every number in the text is fact-checked afterwards.
7. **Typesets it** as an IEEE (or Springer) paper: **PDF**, **Word (.docx)** and **LaTeX/Overleaf** source.
8. **Checks it**: a plagiarism/similarity scan and a 31-point IEEE/Springer compliance checklist.
9. **Files everything** in a topic-wise folder and updates a browsable [research index](research/INDEX.md).

> 📄 **First paper:** [Is India Decoupling Economic Growth from CO₂ Emissions?](research/climate-energy/india-growth-emissions-decoupling/)
> (8 pages, 7 figures, 5 tables, 17 references; 31/31 compliance checks passed)

---

## Quick start (Windows, with Anaconda)

```powershell
git clone https://github.com/ketu98/research-engine
cd research-engine
conda create -n research python=3.11 -y
conda activate research
pip install -e .
copy config.example.yaml config.yaml     # edit your name / affiliation
```

### Choose a free "brain" (pick one)

| Option | Cost | Quality | Setup |
|---|---|---|---|
| **Ollama** (default) | free, offline | good with 7-14B models | install [ollama.com](https://ollama.com), run `ollama pull qwen2.5:7b` (or `qwen2.5:14b` if you have 16 GB+ RAM) |
| **Gemini** free tier | free | very good | get a key at [aistudio.google.com](https://aistudio.google.com) → `setx GEMINI_API_KEY "..."`, set `provider: gemini`, `model: gemini-2.0-flash` |
| **Groq** free tier | free | very good | key at [console.groq.com](https://console.groq.com) → `setx GROQ_API_KEY "..."`, set `provider: groq` |
| **Manual** (use free ChatGPT in the browser) | free | best | `--provider manual` writes prompts to files. Paste each into ChatGPT/Claude, save the reply, run `research resume <folder>` |
| **Template** | free | basic | no AI. Prose comes from templates (useful for testing) |

If the chosen provider is unreachable, the engine falls back to `template` and the run still completes.

### Optional extras

- **PDF via LaTeX** (best typesetting): install [MiKTeX](https://miktex.org). Without it, the PDF is produced from the Word file
  through MS Word (`pip install docx2pdf`) or LibreOffice.
- **Kaggle datasets**: `pip install kaggle` and put `kaggle.json` in `%USERPROFILE%\.kaggle\`.
- **Hugging Face datasets**: `pip install huggingface_hub`.
- **data.gov.in**: free key from [data.gov.in](https://data.gov.in) → `setx DATA_GOV_IN_API_KEY "..."`.

---

## Usage

```bash
research topics                                   # urgent problems in the built-in catalog
research run --auto                               # research the most urgent topic not yet done
research run air-pollution-health-burden          # a catalog topic
research run "groundwater depletion in Punjab"    # any free-text topic (the AI designs the study)
research run water-stress-agriculture --style springer
research run youth-unemployment --provider manual # use free ChatGPT web chat as the writer
research resume research/<domain>/<topic>/<run>   # continue a run
research list                                     # all studies
research index                                    # rebuild research/INDEX.md
```

## Where everything is stored

```
research/
  INDEX.md                         ← every study, grouped by domain, with links
  catalog.json
  climate-energy/                  ← domain
    india-growth-emissions-decoupling/   ← topic
      2026-12-02_3a4074/           ← one run
        README.md                  ← summary, quality scores, figure gallery
        paper/paper.pdf            ← the paper
        paper/paper.docx           ← editable Word version
        paper/main.tex, references.bib, overleaf_upload.zip
        figures/*.png|*.pdf
        analysis/results.json, analysis/tables/*.csv
        data/raw/*.csv, data/processed/panel.csv, data/sources.json (provenance)
        literature/references.bib, corpus.jsonl
        quality/similarity_report.md, quality/compliance_report.md
        llm/                       ← every prompt and reply (audit trail)
        logs/run.log
```

## How the quality checks work, and their limits

- **Similarity / plagiarism.** The paper is compared against every retrieved reference abstract, every earlier
  paper from this engine, and any text you place in `research/_corpus/`. It uses 8-word shingles (verbatim overlap)
  and TF-IDF sentence cosine (close paraphrase). This screens for problems early, but it is **not iThenticate**. Journals run
  their own check against full-text databases.
- **Standards compliance.** The checklist covers abstract length, keywords, required sections, captions and citation of every
  figure and table, resolvable citations, reference count and recency, figure resolution, page limits, data-availability
  statement, the IEEE-required AI-use disclosure, and whether the discussion tests every hypothesis.
- **Numeric fact-check.** Every number the AI writes must match a value in the analysis output. Unmatched numbers are listed.
- **What no software can guarantee:** acceptance. Novelty, peer review and journal fit need a human expert.
  Treat each paper as a strong, fully reproducible first draft, and review it before submission.

## Adding topics and data sources

- Add an entry to `research_engine/catalog/topics.yaml`. Each indicator names its `source` and `code`, for example
  World Bank `SP.POP.TOTL` or an OWID column. Optional `goals` enable target-gap analysis, and `seed_references` add verified citations.
- New data source: write `fetch_<name>(indicator, countries, years)` in `research_engine/sources/__init__.py`
  that returns `(iso3, country, year, value)` rows, and register it in `FETCHERS`.

## Development

```bash
pip install -e .[dev]
pytest -q          # offline tests on synthetic data
```

Licence: MIT. Data remain under their providers' licences (mostly CC BY 4.0); see each study's `data/sources.json`.
