# research-engine

An autonomous research assistant that turns a topic into a journal-style paper. It:

1. **Plans** the study: research question, hypotheses, indicators, comparator countries.
2. **Pulls the data itself** from World Bank, IMF, OECD, data.gov.in, Our World in Data, Kaggle, Hugging Face or any CSV URL.
3. **Finds the literature** on OpenAlex, Semantic Scholar and arXiv, plus curated, verified references.
4. **Analyses** the data: descriptive statistics, HAC trend tests, growth-rate correlations, two-way fixed-effects
   panel regression, back-tested ETS forecasts, Tapio decoupling, Kaya-LMDI decomposition and target-gap analysis.
5. **Draws publication figures** (300 dpi PNG plus vector PDF, IEEE column widths).
6. **Writes the paper** with a free AI model, using *only* the computed numbers. Every number in the text is fact-checked afterwards.
   Citations are clickable: each [n] jumps to the reference, and each reference links to its DOI or official URL (links are verified).
7. **Typesets it** as an IEEE (or Springer) paper: **PDF**, **Word (.docx)** and **LaTeX/Overleaf** source, plus a
   **Jupyter notebook** that reproduces every number.
8. **Checks it**: a plagiarism/similarity scan, a 36-point IEEE/Springer compliance checklist and a link check.
9. **Files everything** in a topic-wise folder and updates a browsable [research index](research/INDEX.md).
10. **Explains it to everyone**: an animated, narrated explainer video in landscape and vertical formats for readers
    with no technical background, saved with a copy of the paper in [explainers/](explainers/README.md).

It also **runs by itself twice a day** on GitHub Actions (06:47 and 18:47 IST), completely free. Each run picks the most urgent
unsolved problem, publishes a new study into `research/`, and updates the list below.

## Research studies

Every study has a **problem statement**, **what the research does**, **outputs** (PDF, Word, notebook, data),
**the models used** and **the solutions it proposes**. Full details are in each study's own README.

<!-- STUDIES:START -->

_61 completed studies. Auto-updated after every run; full list in [research/INDEX.md](research/INDEX.md)._

### [Impact of Renewable Energy on Stunting and Forest Cover in India and Similar Economies](research/public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876)

`public-health` · 2026-12-24 · [PDF](research/public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876/paper/paper.pdf) · [Word](research/public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876/paper/paper.docx) · [Notebook](research/public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876/README.md) · standards 27/29 · similarity 35.33%

- **Problem:** This study examines the impact of renewable energy consumption on stunting rates and forest cover in India and similar economies, addressing the need for sustainable development strategies.
- **What it does:** We analyzed data from 2000 to 2020 on renewable energy consumption, stunting rates, and forest cover in India and six other countries, using statistical methods like fixed effects OLS regression.
- **Answer:** Higher renewable energy consumption significantly reduces stunting rates and increases forest cover.
- **Proposed solutions:** (1) Increase renewable energy consumption to reduce stunting rates (2) Promote policies that enhance forest cover through renewable energy (3) Invest in health expenditure to further reduce stunting rates (4) Implement sustainable development strategies that balance energy consumption and environmental protection (5) Encourage international cooperation to share best practices in renewable energy and health
- **Models:** forecasting = None (best of 0); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)

### [Evolution of Water Stress in India: Drivers and Productivity Gains, 1995-2022](research/water/water-stress-agriculture/2026-12-24_2980aa)

`water` · 2026-12-24 · [PDF](research/water/water-stress-agriculture/2026-12-24_2980aa/paper/paper.pdf) · [Word](research/water/water-stress-agriculture/2026-12-24_2980aa/paper/paper.docx) · [Notebook](research/water/water-stress-agriculture/2026-12-24_2980aa/notebook/reproduce.ipynb) · [Explainer video](explainers/water/water-stress-agriculture/2026-12-24_2980aa/README.md) · standards 30/32 · similarity 35.16%

- **Problem:** India faces rising water stress, with agricultural water withdrawal contributing significantly. This study examines the evolution of water stress and the impact of agricultural practices on it, using data from 1995 to 2022.
- **What it does:** The research analyzed agricultural water withdrawal, water productivity, population growth, and water stress levels in India and compared them with other countries over 28 years, using World Bank WDI data.
- **Answer:** India's water stress has increased by 9.48 percentage points, driven by agricultural water withdrawal and slow productivity gains.
- **Proposed solutions:** (1) Implement more efficient irrigation techniques to reduce agricultural water withdrawal. (2) Enhance water productivity through technological advancements and better management practices. (3) Develop policies to manage population growth and its impact on water stress. (4) Invest in water conservation and recycling technologies to mitigate stress. (5) Promote water-efficient agricultural practices and crop diversification.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.95%, explanatory 94.42%; previous study 99.95% as reported, 99.95% on the same test

### [India's Economic Growth and CO2 Emissions: Relative Decoupling, Coal Dependence, and Policy Implications, 1990-2025](research/climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868)

`climate-energy` · 2026-12-23 · [PDF](research/climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868/paper/paper.pdf) · [Word](research/climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868/paper/paper.docx) · [Notebook](research/climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868/notebook/reproduce.ipynb) · [Explainer video](explainers/climate-energy/india-growth-emissions-decoupling/2026-12-23_5b1868/README.md) · standards 31/37 · similarity 48.72%

- **Problem:** India's economic growth has been accompanied by rising CO2 emissions, posing a significant challenge to meeting its 2030 emissions-intensity targets. This study investigates the extent of decoupling between economic growth and CO2 emissions in India and other countries, focusing on key drivers such as population, affluence, energy intensity, and carbon intensity of energy.
- **What it does:** We analyzed CO2 emissions, GDP, population, energy consumption, and other indicators from 1990 to 2025 using panel regression and Kaya identity decomposition. The study employed a two-way fixed effects OLS model and an Additive LMDI-I decomposition to understand the drivers of CO2 emissions.
- **Answer:** India's economic growth and CO2 emissions are decoupling relative to GDP, but absolute emissions continue to rise, necessitating more robust policies.
- **Proposed solutions:** (1) Increase the share of low-carbon energy sources to reduce carbon intensity of energy and support decoupling. (2) Implement policies to improve energy efficiency and reduce energy intensity of GDP. (3) Promote renewable energy adoption to decrease reliance on coal and reduce CO2 emissions. (4) Strengthen national policies to ensure the required annual reduction in emissions intensity is achieved. (5) Develop and enforce stricter environmental regulations to control emissions growth.
- **Models:** forecasting = Ensemble (top 3) (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 94.75%, explanatory 98.19%; previous study 94.45% as reported, 94.45% on the same test

### [Out-of-Pocket Health Spending in India: Drivers, Evolution, and Policy Implications](research/public-health/out-of-pocket-health-spending/2026-12-23_95bfd0)

`public-health` · 2026-12-23 · [PDF](research/public-health/out-of-pocket-health-spending/2026-12-23_95bfd0/paper/paper.pdf) · [Word](research/public-health/out-of-pocket-health-spending/2026-12-23_95bfd0/paper/paper.docx) · [Notebook](research/public-health/out-of-pocket-health-spending/2026-12-23_95bfd0/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/out-of-pocket-health-spending/2026-12-23_95bfd0/README.md) · standards 27/32 · similarity 50.59%

- **Problem:** In India, a large share of health care is financed out of pocket, despite some progress. This study examines the drivers and policy levers to reduce this share.
- **What it does:** We analyzed data from 2000 to 2023 on current health expenditure, GDP per capita, urban population, and life expectancy across India and six comparator countries.
- **Answer:** India's out-of-pocket health expenditure has significantly decreased, but policy interventions are needed to further reduce costs.
- **Proposed solutions:** (1) Increase current health expenditure as a share of GDP to further reduce out-of-pocket spending. (2) Promote GDP per capita growth to drive down out-of-pocket health spending. (3) Target policies to reduce urbanization's impact on out-of-pocket health spending. (4) Implement policies that focus on recent trends to accelerate the decline in out-of-pocket health spending. (5) Use machine learning models to forecast and manage out-of-pocket health spending more accurately.
- **Models:** forecasting = Ridge autoregression (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 87.44%, explanatory 91.59%; previous study 87.44% as reported, 87.44% on the same test

### [Impact of Digital Access on Forest Cover Change in India and Similar Economies](research/environment/digital-access-forest-cover-change/2026-12-22_52abc6)

`environment` · 2026-12-22 · [PDF](research/environment/digital-access-forest-cover-change/2026-12-22_52abc6/paper/paper.pdf) · [Word](research/environment/digital-access-forest-cover-change/2026-12-22_52abc6/paper/paper.docx) · [Notebook](research/environment/digital-access-forest-cover-change/2026-12-22_52abc6/notebook/reproduce.ipynb) · [Explainer video](explainers/environment/digital-access-forest-cover-change/2026-12-22_52abc6/README.md) · standards 27/28 · similarity 35.41%

- **Problem:** The study examines how digital access, particularly internet and mobile subscriptions, influences forest cover change in India and similar economies, addressing the relevance of digital infrastructure in environmental sustainability.
- **What it does:** We analyzed data from 2000 to 2023 on forest area, digital access, and renewable energy consumption across India and six other countries, employing statistical methods such as panel regression and machine learning models.
- **Answer:** Higher internet usage and renewable energy consumption correlate with reduced forest cover change.
- **Proposed solutions:** (1) Enhance digital infrastructure to promote sustainable practices and awareness. (2) Implement policies that incentivize renewable energy adoption to reduce deforestation. (3) Target regions with high internet usage for conservation efforts to maximize impact. (4) Develop tailored strategies for countries with significant forest cover changes, such as Brazil and India. (5) Promote renewable energy consumption to mitigate environmental degradation.
- **Models:** forecasting = None (best of 0); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)

### [Impact of Digital Access on Forest Cover Change in India and Similar Economies](research/environment/digital-access-forest-cover/2026-12-22_b08d0f)

`environment` · 2026-12-22 · [PDF](research/environment/digital-access-forest-cover/2026-12-22_b08d0f/paper/paper.pdf) · [Word](research/environment/digital-access-forest-cover/2026-12-22_b08d0f/paper/paper.docx) · [Notebook](research/environment/digital-access-forest-cover/2026-12-22_b08d0f/notebook/reproduce.ipynb) · [Explainer video](explainers/environment/digital-access-forest-cover/2026-12-22_b08d0f/README.md) · standards 27/29 · similarity 30.2%

- **Problem:** The study examines how digital access, particularly Internet and mobile subscriptions, influences forest cover change in India and similar economies, addressing the relevance of digital infrastructure in environmental sustainability.
- **What it does:** The researchers analyzed forest area data alongside indicators of digital access and economic growth from 2000 to 2023, using panel regression and machine learning models to assess the impact of digital access on forest cover change.
- **Answer:** Higher digital access correlates with increased forest cover in India and similar economies.
- **Proposed solutions:** (1) Increase digital access to promote better environmental awareness and conservation practices. (2) Implement policies that leverage digital tools for sustainable forest management and monitoring. (3) Enhance economic incentives for sustainable practices to counteract potential negative impacts of economic growth. (4) Develop targeted interventions to address the specific challenges of forest cover change in India and similar economies. (5) Utilize machine learning models to predict and mitigate negative impacts on forest cover.
- **Models:** forecasting = None (best of 0); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)

### [Jobless Growth and Youth Unemployment in India and Emerging Economies](research/labour-economics/youth-unemployment/2026-12-21_7d124b)

`labour-economics` · 2026-12-21 · [PDF](research/labour-economics/youth-unemployment/2026-12-21_7d124b/paper/paper.pdf) · [Word](research/labour-economics/youth-unemployment/2026-12-21_7d124b/paper/paper.docx) · [Notebook](research/labour-economics/youth-unemployment/2026-12-21_7d124b/notebook/reproduce.ipynb) · [Explainer video](explainers/labour-economics/youth-unemployment/2026-12-21_7d124b/README.md) · standards 27/32 · similarity 45.37%

- **Problem:** Despite economic growth, youth unemployment remains persistently high in India and other emerging economies. This study investigates the role of tertiary enrolment and female labour-force participation in this phenomenon.
- **What it does:** We analyzed data on GDP growth, tertiary enrolment, female labour-force participation, and youth unemployment from 1995 to 2024 across India and six other emerging economies, using econometric models and forecasting techniques.
- **Answer:** Economic growth and tertiary education expansion do not sufficiently address youth unemployment in India and other emerging economies.
- **Proposed solutions:** (1) Increase job creation in sectors that absorb educated youth to reduce unemployment. (2) Improve the alignment between tertiary education and labor market demands to enhance employability. (3) Promote policies that support female participation in the workforce to indirectly address youth unemployment. (4) Implement targeted interventions to boost economic growth that directly impact youth employment. (5) Develop and refine forecasting models to better predict and manage youth unemployment trends.
- **Models:** forecasting = Theta (best of 9); explanation = Gradient boosting (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 83.49%, explanatory 83.09%; previous study 83.49% as reported, 83.49% on the same test

### [Growth, Inflation, and Debt Dynamics in Emerging Markets: The Case of IND](research/macroeconomics/public-debt-sustainability/2026-12-21_cb3b31)

`macroeconomics` · 2026-12-21 · [PDF](research/macroeconomics/public-debt-sustainability/2026-12-21_cb3b31/paper/paper.pdf) · [Word](research/macroeconomics/public-debt-sustainability/2026-12-21_cb3b31/paper/paper.docx) · [Notebook](research/macroeconomics/public-debt-sustainability/2026-12-21_cb3b31/notebook/reproduce.ipynb) · [Explainer video](explainers/macroeconomics/public-debt-sustainability/2026-12-21_cb3b31/README.md) · standards 25/32 · similarity 36.72%

- **Problem:** Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
- **What it does:** Open data were analysed with trend, decomposition, regression and forecasting models selected by cross-validation.
- **Answer:** General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
- **Proposed solutions:** (1) See the Discussion section of the paper.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 95.50%, explanatory 82.77%; previous study 95.50% as reported, 95.50% on the same test

### [Sanitation, Income and Child Stunting in South Asia](research/food-security/child-stunting-food-security/2026-12-20_d03fe1)

`food-security` · 2026-12-20 · [PDF](research/food-security/child-stunting-food-security/2026-12-20_d03fe1/paper/paper.pdf) · [Word](research/food-security/child-stunting-food-security/2026-12-20_d03fe1/paper/paper.docx) · [Notebook](research/food-security/child-stunting-food-security/2026-12-20_d03fe1/notebook/reproduce.ipynb) · [Explainer video](explainers/food-security/child-stunting-food-security/2026-12-20_d03fe1/README.md) · standards 25/32 · similarity 45.63%

- **Problem:** Child stunting remains a significant public health issue in South Asia, particularly in countries like India, where over 30% of under-5 children are stunted. This study investigates the factors driving stunting, focusing on sanitation access, income, and undernourishment.
- **What it does:** We analyzed data from 2000 to 2023 for seven South Asian countries, including India, using a panel regression model to understand the impact of sanitation, income, and undernourishment on stunting prevalence.
- **Answer:** Improving sanitation access is the most effective strategy to reduce child stunting in South Asia.
- **Proposed solutions:** (1) Increase investment in sanitation infrastructure to achieve the 1% decrease in stunting for every 1% increase in sanitation services. (2) Implement targeted nutrition programs to address the 25.3% correlation between undernourishment and stunting. (3) Promote economic growth, though more robust measures are needed to significantly reduce stunting rates. (4) Focus on improving sanitation services, as they have the strongest impact on reducing stunting rates. (5) Monitor and evaluate the effectiveness of sanitation and nutrition interventions to ensure they meet their targets.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.27%, explanatory 97.27%; previous study 99.27% as reported, 99.27% on the same test

### [Evolution and Drivers of Water Stress in India: A Panel Regression and Forecasting Analysis](research/water/water-stress-agriculture/2026-12-20_89df92)

`water` · 2026-12-20 · [PDF](research/water/water-stress-agriculture/2026-12-20_89df92/paper/paper.pdf) · [Word](research/water/water-stress-agriculture/2026-12-20_89df92/paper/paper.docx) · [Notebook](research/water/water-stress-agriculture/2026-12-20_89df92/notebook/reproduce.ipynb) · [Explainer video](explainers/water/water-stress-agriculture/2026-12-20_89df92/README.md) · standards 30/32 · similarity 39.32%

- **Problem:** India faces increasing water stress, with agricultural withdrawal contributing significantly. The study examines how water stress has evolved and whether productivity gains can offset water usage growth.
- **What it does:** We analyzed agricultural water withdrawal, water productivity, and population data from 1995 to 2022 in India and compared it with other countries. Statistical methods, including regression and machine learning, were used to forecast future water stress levels.
- **Answer:** India's water stress is projected to remain high, despite productivity gains.
- **Proposed solutions:** (1) Implement water-saving technologies in agriculture to reduce withdrawal rates. (2) Enhance water productivity through better irrigation practices and crop selection. (3) Develop alternative water sources and improve water management systems. (4) Promote water-efficient policies and regulations to curb excessive water use. (5) Invest in research and development to improve water use efficiency in agriculture.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.95%, explanatory 94.42%; previous study 99.95% as reported, 99.95% on the same test

### [India's Economic Growth and Fossil CO2 Emissions: Relative Decoupling and the Coal Gap](research/climate-energy/india-growth-emissions-decoupling/2026-12-19_34b854)

`climate-energy` · 2026-12-19 · [PDF](research/climate-energy/india-growth-emissions-decoupling/2026-12-19_34b854/paper/paper.pdf) · [Word](research/climate-energy/india-growth-emissions-decoupling/2026-12-19_34b854/paper/paper.docx) · [Notebook](research/climate-energy/india-growth-emissions-decoupling/2026-12-19_34b854/notebook/reproduce.ipynb) · [Explainer video](explainers/climate-energy/india-growth-emissions-decoupling/2026-12-19_34b854/README.md) · standards 32/37 · similarity 40.81%

- **Problem:** India's economic growth has been accompanied by rising CO2 emissions, challenging the goal of decoupling economic growth from environmental impact. This study examines the extent of decoupling and the drivers behind India's CO2 emissions trajectory, using data from 1990 to 2025.
- **What it does:** The study analyzed India's CO2 emissions, GDP, population, energy consumption, and other factors, employing econometric models and decomposition techniques to understand the drivers of emissions changes. It also forecasted future emissions trends.
- **Answer:** India's CO2 emissions have increased by 448.5% since 1990, despite a 76.99% increase in GDP, highlighting the need for stronger mitigation measures.
- **Proposed solutions:** (1) Increase the share of low-carbon energy sources to reduce carbon intensity of energy. (2) Implement policies to improve energy efficiency and reduce energy intensity of GDP. (3) Promote sustainable urban planning and transportation to reduce overall energy demand. (4) Enhance the use of renewable energy sources to meet the 2030 and 2035 targets. (5) Strengthen international cooperation and technology transfer to support the transition to a low-carbon economy.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 94.45%, explanatory 98.19%; previous study 94.45% as reported, 94.45% on the same test

### [Impact of Renewable Energy on Stunting and Urbanization in India and Similar Economies](research/public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556)

`public-health` · 2026-12-18 · [PDF](research/public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556/paper/paper.pdf) · [Word](research/public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556/paper/paper.docx) · [Notebook](research/public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556/README.md) · standards 26/29 · similarity 36.2%

- **Problem:** The study examines the impact of renewable energy consumption on stunting and urbanization in India and similar economies, addressing the critical health and development issues in these regions.
- **What it does:** The research utilized World Bank WDI data from 2000 to 2023, employing panel regression and machine learning models to analyze the relationship between renewable energy consumption and stunting rates, as well as urbanization trends.
- **Answer:** Higher health expenditure significantly reduces stunting rates, while renewable energy's impact is minimal.
- **Proposed solutions:** (1) Increase health expenditure to reduce stunting rates, as higher spending is linked to lower stunting. (2) Implement policies to boost renewable energy consumption, despite its minimal direct impact on stunting. (3) Promote urbanization strategies that do not rely heavily on renewable energy consumption, given the negative correlation observed. (4) Focus on other factors, such as forest area and land use, which showed positive correlations with stunting rates. (5) Enhance the accuracy of stunting rate predictions through advanced machine learning models, particularly gradient boosting.
- **Models:** forecasting = None (best of 0); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)

### [Out-of-Pocket Health Spending in India: Drivers, Evolution, and Policy Implications](research/public-health/out-of-pocket-health-spending/2026-12-18_ade66c)

`public-health` · 2026-12-18 · [PDF](research/public-health/out-of-pocket-health-spending/2026-12-18_ade66c/paper/paper.pdf) · [Word](research/public-health/out-of-pocket-health-spending/2026-12-18_ade66c/paper/paper.docx) · [Notebook](research/public-health/out-of-pocket-health-spending/2026-12-18_ade66c/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/out-of-pocket-health-spending/2026-12-18_ade66c/README.md) · standards 29/32 · similarity 41.83%

- **Problem:** In India, a large share of health care is financed out of pocket, despite global trends showing a decrease. This study examines why this share remains high and how public financing can be improved.
- **What it does:** The researchers used World Bank data from 2000 to 2023 to analyze out-of-pocket health expenditure as a percentage of current health expenditure, alongside GDP per capita and other indicators, across several countries including India.
- **Answer:** India's out-of-pocket health expenditure has significantly decreased, but public health financing needs improvement.
- **Proposed solutions:** (1) Increase government health expenditure to lower the out-of-pocket share, as seen in other countries. (2) Implement policies that accelerate income growth to reduce the out-of-pocket share more effectively. (3) Enhance public health financing mechanisms to better support lower-income households. (4) Focus on improving life expectancy through public health interventions, even though it has not significantly reduced out-of-pocket spending. (5) Continue monitoring and adjusting policies to ensure a faster reduction in out-of-pocket health expenditure.
- **Models:** forecasting = Ridge autoregression (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 87.44%, explanatory 91.38%; previous study 87.44% as reported, 87.44% on the same test

### [Jobless Growth and Youth Unemployment in India and Emerging Economies](research/labour-economics/youth-unemployment/2026-12-17_4cb42f)

`labour-economics` · 2026-12-17 · [PDF](research/labour-economics/youth-unemployment/2026-12-17_4cb42f/paper/paper.pdf) · [Word](research/labour-economics/youth-unemployment/2026-12-17_4cb42f/paper/paper.docx) · [Notebook](research/labour-economics/youth-unemployment/2026-12-17_4cb42f/notebook/reproduce.ipynb) · [Explainer video](explainers/labour-economics/youth-unemployment/2026-12-17_4cb42f/README.md) · standards 30/32 · similarity 48.36%

- **Problem:** Youth unemployment remains high in India and emerging economies despite economic growth, a phenomenon known as jobless growth. This issue is particularly critical as it affects the future workforce and social stability.
- **What it does:** We analyzed data from 1995 to 2024, using World Bank WDI to examine the relationship between GDP growth, tertiary education enrolment, and female labour-force participation on youth unemployment rates in India and six other emerging economies.
- **Answer:** Jobless growth persists in India and emerging economies, driven by weak GDP-youth unemployment link and rising tertiary enrolment.
- **Proposed solutions:** (1) Implement policies that link educational programs to job creation to reduce educated youth unemployment. (2) Increase female labour-force participation to leverage the potential of female workers. (3) Focus on economic growth strategies that directly impact youth employment. (4) Develop targeted interventions to address the specific challenges faced by emerging economies. (5) Enhance predictive models to better forecast and mitigate youth unemployment trends.
- **Models:** forecasting = Theta (best of 9); explanation = Gradient boosting (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 83.49%, explanatory 83.25%; previous study 83.49% as reported, 83.49% on the same test

### [Growth, Inflation, and Debt Sustainability in Emerging Markets: Evidence from IND](research/macroeconomics/public-debt-sustainability/2026-12-17_cd5705)

`macroeconomics` · 2026-12-17 · [PDF](research/macroeconomics/public-debt-sustainability/2026-12-17_cd5705/paper/paper.pdf) · [Word](research/macroeconomics/public-debt-sustainability/2026-12-17_cd5705/paper/paper.docx) · [Notebook](research/macroeconomics/public-debt-sustainability/2026-12-17_cd5705/notebook/reproduce.ipynb) · [Explainer video](explainers/macroeconomics/public-debt-sustainability/2026-12-17_cd5705/README.md) · standards 24/32 · similarity 39.52%

- **Problem:** Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
- **What it does:** Open data were analysed with trend, decomposition, regression and forecasting models selected by cross-validation.
- **Answer:** General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
- **Proposed solutions:** (1) See the Discussion section of the paper.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 95.50%, explanatory 82.77%; previous study 95.50% as reported, 95.50% on the same test

### [Sanitation, Income and Child Stunting in South Asia](research/food-security/child-stunting-food-security/2026-12-16_7597c6)

`food-security` · 2026-12-16 · [PDF](research/food-security/child-stunting-food-security/2026-12-16_7597c6/paper/paper.pdf) · [Word](research/food-security/child-stunting-food-security/2026-12-16_7597c6/paper/paper.docx) · [Notebook](research/food-security/child-stunting-food-security/2026-12-16_7597c6/notebook/reproduce.ipynb) · [Explainer video](explainers/food-security/child-stunting-food-security/2026-12-16_7597c6/README.md) · standards 28/32 · similarity 40.4%

- **Problem:** Child stunting remains a critical issue in South Asia, with high prevalence rates. Understanding the factors that drive stunting is essential for developing effective interventions.
- **What it does:** We analyzed data on sanitation, income, and undernourishment across seven South Asian countries from 2000 to 2023 using panel regression and machine learning models.
- **Answer:** Sanitation improvements significantly reduce child stunting, with a 0.47 percentage point decrease per 100 percentage point increase in coverage.
- **Proposed solutions:** (1) Increase access to basic sanitation services to reduce stunting by 0.47 percentage points for every 100 percentage point increase in sanitation coverage. (2) Improve nutrition programs to reduce undernourishment, which has a positive but weak correlation with stunting. (3) Boost economic growth to reduce stunting, as indicated by the negative coefficient of -0.2907 for GDP per capita. (4) Target interventions in countries like Pakistan, where the impact of sanitation on stunting is less pronounced, to ensure more equitable outcomes. (5) Implement machine learning models for accurate forecasting and better resource allocation.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.27%, explanatory 97.27%; previous study 99.27% as reported, 99.27% on the same test

### [Rising Water Stress in India: The Role of Agricultural Withdrawal and Irrigation Expansion](research/water/water-stress-agriculture/2026-12-16_542d29)

`water` · 2026-12-16 · [PDF](research/water/water-stress-agriculture/2026-12-16_542d29/paper/paper.pdf) · [Word](research/water/water-stress-agriculture/2026-12-16_542d29/paper/paper.docx) · [Notebook](research/water/water-stress-agriculture/2026-12-16_542d29/notebook/reproduce.ipynb) · [Explainer video](explainers/water/water-stress-agriculture/2026-12-16_542d29/README.md) · standards 29/32 · similarity 30.57%

- **Problem:** India faces increasing freshwater stress, with agricultural water withdrawal accounting for nearly 90% of total withdrawals. This study examines how agricultural practices and population growth impact water stress levels in India and other countries.
- **What it does:** The research analyzed data from 1995 to 2022 on water stress, agricultural water withdrawal, water productivity, and population for India and six comparator countries using panel regression and machine learning models.
- **Answer:** India's water stress has increased by 9.48 percentage points, driven by high agricultural withdrawal and population growth.
- **Proposed solutions:** (1) Implement more efficient irrigation techniques to reduce agricultural water withdrawal. (2) Enhance water productivity through technological and management improvements. (3) Develop policies to manage population growth and its impact on water stress. (4) Increase water conservation efforts to mitigate the effects of high agricultural withdrawal. (5) Invest in infrastructure to improve water distribution and reduce losses.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.95%, explanatory 94.42%; previous study 99.95% as reported, 99.95% on the same test

### [India's Growth and CO2 Emissions: Relative Decoupling and the Coal Gap](research/climate-energy/india-growth-emissions-decoupling/2026-12-16_381edb)

`climate-energy` · 2026-12-16 · [PDF](research/climate-energy/india-growth-emissions-decoupling/2026-12-16_381edb/paper/paper.pdf) · [Word](research/climate-energy/india-growth-emissions-decoupling/2026-12-16_381edb/paper/paper.docx) · [Notebook](research/climate-energy/india-growth-emissions-decoupling/2026-12-16_381edb/notebook/reproduce.ipynb) · [Explainer video](explainers/climate-energy/india-growth-emissions-decoupling/2026-12-16_381edb/README.md) · standards 30/37 · similarity 44.08%

- **Problem:** India's rapid economic growth and increasing CO2 emissions raise concerns about the sustainability of its development trajectory. This study evaluates the extent to which India's economic growth has decoupled from CO2 emissions since 1990, identifying key drivers and assessing whether the current trajectory aligns with India's 2030 emissions-intensity target.
- **What it does:** The study analyzed India's CO2 emissions, GDP, population, and energy consumption from 1990 to 2025, using panel regression and decomposition methods to identify the relative decoupling of CO2 from GDP and the role of energy intensity and carbon intensity of energy.
- **Answer:** India's CO2 emissions have increased, but relative decoupling from GDP growth is observed, highlighting the need for stronger emission reduction measures.
- **Proposed solutions:** (1) Increase the share of low-carbon energy sources to reduce carbon intensity of energy and mitigate the coal gap. (2) Implement policies to improve energy efficiency and reduce energy intensity of GDP further. (3) Promote sustainable economic growth that prioritizes decoupling CO2 emissions from GDP growth. (4) Enhance the enforcement of existing emission reduction targets and set more stringent interim goals. (5) Invest in renewable energy and green technologies to support the transition to a low-carbon economy.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 94.45%, explanatory 98.19%; previous study 94.45% as reported, 94.45% on the same test

### [Out-of-Pocket Health Spending in India: Drivers, Evolution, and Policy Levers](research/public-health/out-of-pocket-health-spending/2026-12-16_86bb96)

`public-health` · 2026-12-16 · [PDF](research/public-health/out-of-pocket-health-spending/2026-12-16_86bb96/paper/paper.pdf) · [Word](research/public-health/out-of-pocket-health-spending/2026-12-16_86bb96/paper/paper.docx) · [Notebook](research/public-health/out-of-pocket-health-spending/2026-12-16_86bb96/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/out-of-pocket-health-spending/2026-12-16_86bb96/README.md) · standards 30/32 · similarity 42.07%

- **Problem:** In India, a significant portion of health care is financed out of pocket, despite global efforts to reduce this burden. This study examines the drivers and policy levers affecting out-of-pocket health spending to understand its evolution and identify effective interventions.
- **What it does:** The research analyzed data from 2000 to 2023, using panel regression and machine learning models to forecast trends in out-of-pocket health spending. Comparisons were made with other countries like Bangladesh, Indonesia, and Vietnam.
- **Answer:** India's out-of-pocket health spending has significantly reduced, but policy interventions are needed to further decrease financial burden on households.
- **Proposed solutions:** (1) Increase government health expenditure as a share of GDP to further reduce out-of-pocket health spending. (2) Implement targeted subsidies and insurance schemes to protect vulnerable populations from high health costs. (3) Enhance primary health care services to improve access and reduce the need for expensive treatments. (4) Promote health savings accounts and community-based health financing mechanisms to improve financial protection. (5) Strengthen health information systems to monitor and evaluate the effectiveness of health financing policies.
- **Models:** forecasting = Ridge autoregression (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 87.44%, explanatory 91.38%; previous study 87.44% as reported, 87.44% on the same test

### [Jobless Growth and Youth Unemployment in India and Emerging Economies](research/labour-economics/youth-unemployment/2026-12-15_c88cc3)

`labour-economics` · 2026-12-15 · [PDF](research/labour-economics/youth-unemployment/2026-12-15_c88cc3/paper/paper.pdf) · [Word](research/labour-economics/youth-unemployment/2026-12-15_c88cc3/paper/paper.docx) · [Notebook](research/labour-economics/youth-unemployment/2026-12-15_c88cc3/notebook/reproduce.ipynb) · [Explainer video](explainers/labour-economics/youth-unemployment/2026-12-15_c88cc3/README.md) · standards 30/32 · similarity 38.12%

- **Problem:** Youth unemployment remains high in India and other emerging economies despite economic growth, a phenomenon known as jobless growth. This issue is particularly critical as it affects the future economic and social stability of these countries.
- **What it does:** We analyzed data on GDP growth, tertiary school enrolment, and female labour-force participation from 1995 to 2024 across India and six other emerging economies. Using statistical methods, we tested hypotheses and developed models to understand the drivers of youth unemployment.
- **Answer:** Youth unemployment in emerging economies remains high despite economic growth, driven by mismatched tertiary education and weak GDP growth associations.
- **Proposed solutions:** (1) Increase job creation in sectors that absorb educated youth, reducing the mismatch between tertiary enrolment and job demand. (2) Promote policies that enhance the employability of female graduates, leveraging their participation in the labour force. (3) Strengthen economic growth drivers to indirectly reduce youth unemployment, as GDP growth has a weak but positive impact. (4) Implement targeted interventions to improve the skills of youth, making them more attractive to employers. (5) Develop and implement predictive models to forecast youth unemployment trends, enabling proactive policy responses.
- **Models:** forecasting = Theta (best of 9); explanation = Gradient boosting (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 83.49%, explanatory 83.25%; previous study 83.49% as reported, 83.49% on the same test

<!-- STUDIES:END -->

## Models and algorithms

No single method is assumed to be right. Every study runs competitions and keeps the winner. All candidates and
their scores are recorded in the paper (model-competition figure and table), in the study README, in
`analysis/model_selection.json` and in the notebook.

| Task | Candidates tried | How the best is chosen |
|---|---|---|
| Forecasting | naive drift · log-linear trend · Holt ETS(A,A,N) · damped ETS(A,Ad,N) · auto-ARIMA (AIC grid, d=1 + drift) · Theta · ridge autoregression · gradient-boosting autoregression · ensemble of the top 3 | lowest mean MAPE in rolling-origin cross-validation (6 origins, 1-5-year horizons); intervals are split-conformal (or model-based) |
| Explaining the outcome | pooled OLS · country fixed effects · country FE + country trends · first-difference OLS · ridge · random forest · gradient boosting | lowest RMSE in blocked time-series cross-validation |
| Inference (elasticities) | two-way fixed effects, country-clustered SE | kept for interpretation |
| Driver importance | permutation importance on the best levels model | — |
| Decomposition | Kaya identity, additive LMDI-I (residual-free) | — |
| Decoupling | Tapio elasticity, 5-year periods and full window | — |
| Association | Pearson and Spearman on growth rates | — |
| Target gap | same forecasting competition on emissions intensity | lowest CV MAPE |
| Writing (LLM) | Actions: Gemini → Groq (if a free key is set) → Qwen 2.5 7B on the runner via Ollama (free, no key) → GitHub Models. Locally: Ollama, Gemini, Groq or manual web chat | first provider that passes a live probe; others are fallbacks |
| Methods wording | AI paraphrase of the standard methods text per paper, accepted only if every equation, citation and number survives | avoids text recycling across studies |

## Reproducing a study

Every study folder has `notebook/reproduce.ipynb`. It re-runs the whole analysis from the archived raw data,
draws every candidate model's forecast, redraws all figures, and ends with a check that prints
**REPRODUCED ✓** when its numbers match the paper. Open it on GitHub to see the outputs, or run it:

```bash
pip install -e ".[notebook]"
jupyter lab research/<domain>/<topic>/<run>/notebook/reproduce.ipynb
```

## Explainer videos

Every study also gets an animated, narrated explainer for people with no technical background, in
`explainers/<domain>/<topic>/<run>/` (browse them in [explainers/README.md](explainers/README.md)):

- `explainer.mp4`: landscape 1920x1080 for YouTube; `explainer_vertical.mp4`: portrait 1080x1920 for phones, Shorts and Reels
- `captions.srt` (subtitles), `script.md` (the narration as text), thumbnails and a copy of `paper.pdf`

The video tells the research as a story: **the problem** (with its headline numbers), why it matters, **the research
question**, **what the study did** step by step, plain definitions, **the findings** (charts that draw themselves in step
with the narration: the trend, the country comparison, the causes, the official target, the forecast and the contest
between forecasting models), **what it means**, **the solutions, each tied to the finding it answers**, the limits and the
takeaway. Captions light up word by word; soft music and sound effects are synthesised in code (no copyright issues).

- **Every number, ranking and direction comes straight from `analysis/results.json`**, so the video cannot contradict the
  data. The AI model only writes the framing; any sentence it writes with a number not found in the results is dropped.
- Narration: [Kokoro](https://github.com/hexgrad/kokoro) (open-source, Apache-2.0), voice **TARA** (`af_heart`) at a calm
  pace by default; set `explainer.voice: reginald` for REGINALD (`bm_george`). The model downloads once (~350 MB).
  Drawing uses Skia; `ffmpeg` is needed on the PATH.

```bash
pip install -e ".[video]"                          # plus ffmpeg on the PATH
research explain                                   # every completed study that has no video yet
research explain research/<domain>/<topic>/<run>   # one study
research explain --force                           # re-make all
```

## Automation (GitHub Actions)

`.github/workflows/daily-research.yml` runs at 01:17 and 13:17 UTC (06:47 and 18:47 IST). Each run:
installs LaTeX (official IEEEtran and llncs classes), runs the offline tests, researches one topic, and commits the
new study plus the updated README and index.

- **Topic choice:** the most urgent catalog topic not yet studied. When the catalog is exhausted, the AI proposes a
  new problem using only verified World Bank indicator codes. Without an AI, the oldest study is refreshed with new data.
- **AI model: free, no key needed.** The workflow installs [Ollama](https://ollama.com) on the GitHub runner and
  runs the open-source **Qwen 2.5 (7B)** model there. Actions minutes are free for public repositories, so nothing
  costs money and no account or key is required. Running on CPU, a paper takes roughly 1-1.5 hours.
  *Optional upgrade (also free):* add a free `GEMINI_API_KEY` ([aistudio.google.com](https://aistudio.google.com)) or
  `GROQ_API_KEY` ([console.groq.com](https://console.groq.com)) repository secret. They are used first when present
  (faster, stronger writing), and the newest model is discovered automatically.
  The engine never commits a paper written by templates: if no model works, the run stops and publishes nothing.
- **Data checks:** a topic whose outcome series has fewer than 15 years of data is skipped automatically, and auto
  mode moves on to the next topic.
- Optional secrets: `DATA_GOV_IN_API_KEY` (India open-data portal), `S2_API_KEY` (Semantic Scholar rate limits).
- **Run it now:** go to *Actions → Daily research → Run workflow*. You can type a topic or leave it empty.
- **Change the schedule:** edit the two `cron` lines (times are UTC).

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
research explain                                  # explainer videos for studies that have none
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
        notebook/reproduce.ipynb   ← reproduces everything
        llm/                       ← every prompt and reply (audit trail)
        logs/run.log
explainers/
  README.md                        ← every explainer video, newest first
  <domain>/<topic>/<run>/          ← same layout as research/
    explainer.mp4, explainer_vertical.mp4, captions.srt, script.md, thumbnails, paper.pdf
```

## How the quality checks work, and their limits

- **Similarity / plagiarism.** The paper is compared against every retrieved reference abstract, every earlier
  paper from this engine, and any text you place in `research/_corpus/`. It uses 8-word shingles (verbatim overlap)
  and TF-IDF sentence cosine (close paraphrase). This screens for problems early, but it is **not iThenticate**. Journals run
  their own check against full-text databases.
- **Standards compliance.** The checklist covers abstract length, keywords, required sections, captions and citation of every
  figure and table, resolvable citations, reference count and recency, figure resolution, page limits, data-availability
  statement, the IEEE-required AI-use disclosure, and whether the discussion tests every hypothesis.
- **Link check.** Every reference DOI/URL is requested, and broken links are listed. In-text citations must be clickable in both PDF and Word.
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
