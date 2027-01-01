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

_77 completed studies. Auto-updated after every run; full list in [research/INDEX.md](research/INDEX.md)._

### [Evolution of Water Stress in India: Role of Agricultural Withdrawal and Productivity Gains](research/water/water-stress-agriculture/2027-01-01_63e11a)

`water` · 2027-01-01 · [PDF](research/water/water-stress-agriculture/2027-01-01_63e11a/paper/paper.pdf) · [Word](research/water/water-stress-agriculture/2027-01-01_63e11a/paper/paper.docx) · [Notebook](research/water/water-stress-agriculture/2027-01-01_63e11a/notebook/reproduce.ipynb) · [Explainer video](explainers/water/water-stress-agriculture/2027-01-01_63e11a/README.md) · standards 29/32 · similarity 40.92%

- **Problem:** India is experiencing rising freshwater stress, with agricultural water withdrawal contributing significantly. This study examines how agricultural water use impacts water stress levels and productivity gains in India and other countries.
- **What it does:** We analyzed data on water stress, agricultural water withdrawal, water productivity, and population from 1995 to 2022 using panel regression and machine learning models.
- **Answer:** India's water stress has increased by 9.48 percentage points, driven by agricultural water withdrawal and insufficient productivity gains.
- **Proposed solutions:** (1) Implement water-saving irrigation techniques to reduce agricultural water withdrawal. (2) Enhance water productivity through technological and management innovations. (3) Develop policies to balance agricultural water use and environmental sustainability. (4) Increase water conservation efforts to mitigate the impact of rising water stress. (5) Promote water reuse and recycling in agricultural practices.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.95%, explanatory 94.42%; previous study 99.95% as reported, 99.95% on the same test

### [India's Economic Growth and CO2 Emissions: Relative Decoupling and the Coal Gap](research/climate-energy/india-growth-emissions-decoupling/2027-01-01_681451)

`climate-energy` · 2027-01-01 · [PDF](research/climate-energy/india-growth-emissions-decoupling/2027-01-01_681451/paper/paper.pdf) · [Word](research/climate-energy/india-growth-emissions-decoupling/2027-01-01_681451/paper/paper.docx) · [Notebook](research/climate-energy/india-growth-emissions-decoupling/2027-01-01_681451/notebook/reproduce.ipynb) · [Explainer video](explainers/climate-energy/india-growth-emissions-decoupling/2027-01-01_681451/README.md) · standards 34/37 · similarity 48.01%

- **Problem:** India's economic growth has been accompanied by significant increases in CO2 emissions, raising concerns about the sustainability of its development trajectory. This study examines the extent to which India's economic growth has decoupled from CO2 emissions since 1990 and identifies key drivers of this trend.
- **What it does:** The study analyzed India's CO2 emissions, GDP, population, and energy consumption from 1990 to 2025, using panel regression and decomposition methods to understand the drivers of CO2 emissions intensity. It also forecasted future emissions trends and compared them with India's official emissions intensity targets.
- **Answer:** India's CO2 emissions have increased by 448.5% since 1990, despite weak relative decoupling from GDP growth.
- **Proposed solutions:** (1) Increase the share of low-carbon energy sources to reduce the carbon intensity of energy. (2) Implement policies to further improve energy efficiency and reduce energy intensity. (3) Accelerate the transition to renewable energy to decrease reliance on coal. (4) Enhance carbon capture and storage technologies to mitigate the impact of continued coal use. (5) Strengthen regulatory frameworks to enforce emissions standards and incentivize green technologies.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 94.45%, explanatory 98.19%; previous study 94.45% as reported, 94.45% on the same test

### [Out-of-Pocket Health Spending in India: Drivers and Policy Implications](research/public-health/out-of-pocket-health-spending/2026-12-31_14f316)

`public-health` · 2026-12-31 · [PDF](research/public-health/out-of-pocket-health-spending/2026-12-31_14f316/paper/paper.pdf) · [Word](research/public-health/out-of-pocket-health-spending/2026-12-31_14f316/paper/paper.docx) · [Notebook](research/public-health/out-of-pocket-health-spending/2026-12-31_14f316/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/out-of-pocket-health-spending/2026-12-31_14f316/README.md) · standards 28/32 · similarity 44.62%

- **Problem:** In India, a large share of health care is financed out of pocket, despite efforts to reduce this share. This study examines the drivers of out-of-pocket health spending and evaluates the effectiveness of public-financing levers.
- **What it does:** We analyzed data on out-of-pocket health expenditure as a percentage of current health expenditure, current health expenditure as a percentage of GDP, GDP per capita, urban population, and life expectancy from 2000 to 2023 across India and six comparator countries using panel regression and machine learning models.
- **Answer:** India's out-of-pocket health expenditure has significantly decreased, driven by higher current health expenditure as a share of GDP and GDP per capita growth.
- **Proposed solutions:** (1) Increase current health expenditure as a share of GDP to lower out-of-pocket health expenditure. (2) Promote GDP per capita growth to drive down out-of-pocket health expenditure. (3) Target policies to reduce the urban population's out-of-pocket health expenditure. (4) Enhance life expectancy through public health interventions to indirectly reduce out-of-pocket health expenditure. (5) Monitor and adjust policies based on the observed trends and correlations.
- **Models:** forecasting = Ridge autoregression (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 87.44%, explanatory 91.59%; previous study 87.44% as reported, 87.44% on the same test

### [Impact of Renewable Energy on Stunting and Urbanization in India and Similar Economies](research/public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4)

`public-health` · 2026-12-31 · [PDF](research/public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4/paper/paper.pdf) · [Word](research/public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4/paper/paper.docx) · [Notebook](research/public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/renewable-energy-stunting-urbanization-india/2026-12-31_2c75d4/README.md) · standards 27/29 · similarity 42.94%

- **Problem:** The study examines how the adoption of renewable energy affects stunting and urbanization in India and similar economies, addressing these issues which are critical for public health and sustainable development.
- **What it does:** The research analyzed data from 2000 to 2023 across seven countries, including India, using World Bank WDI data to assess the impact of renewable energy consumption on stunting rates and urbanization trends.
- **Answer:** Health expenditure significantly reduces stunting rates, while renewable energy's impact is limited in India and similar economies.
- **Proposed solutions:** (1) Increase health expenditure to further reduce stunting rates, given its significant impact. (2) Promote renewable energy consumption to potentially improve stunting rates, although the current impact is limited. (3) Implement policies to support urbanization, as it has a negative correlation with stunting rates. (4) Enhance forest conservation efforts, as it shows a positive trend in the data. (5) Invest in research to better understand the relationship between renewable energy and stunting, as the current findings are inconclusive.
- **Models:** forecasting = None (best of 0); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)

### [Jobless Growth and Youth Unemployment in India and Emerging Economies](research/labour-economics/youth-unemployment/2026-12-30_981f2a)

`labour-economics` · 2026-12-30 · [PDF](research/labour-economics/youth-unemployment/2026-12-30_981f2a/paper/paper.pdf) · [Word](research/labour-economics/youth-unemployment/2026-12-30_981f2a/paper/paper.docx) · [Notebook](research/labour-economics/youth-unemployment/2026-12-30_981f2a/notebook/reproduce.ipynb) · standards 27/32 · similarity 49.18%

- **Problem:** Youth unemployment remains high in India and emerging economies despite economic growth, a phenomenon known as jobless growth. This study examines the role of tertiary enrolment and female labour-force participation in this issue.
- **What it does:** We analyzed data from 1995 to 2024 on youth unemployment (15-24), GDP growth, tertiary enrolment, and female labour-force participation across India and six other emerging economies, using panel regression and forecasting models.
- **Answer:** Youth unemployment persists despite economic growth due to weak associations with GDP and mismatched tertiary education.
- **Proposed solutions:** (1) Increase job creation in sectors that absorb educated youth, reducing the mismatch between tertiary education and job market demands. (2) Implement policies to enhance the employability of educated youth, such as vocational training and apprenticeships. (3) Promote gender equality in the labour market to fully utilize the potential of female workers. (4) Strengthen the alignment between educational curricula and industry needs to better prepare students for the job market. (5) Develop targeted interventions to address the specific challenges of jobless growth in emerging economies.
- **Models:** forecasting = Theta (best of 9); explanation = Gradient boosting (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 83.49%, explanatory 83.09%; previous study 83.49% as reported, 83.49% on the same test

### [Impact of Renewable Energy on Stunting and Urbanization in India and Similar Economies](research/public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1)

`public-health` · 2026-12-30 · [PDF](research/public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1/paper/paper.pdf) · [Word](research/public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1/paper/paper.docx) · [Notebook](research/public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/renewable-energy-on-stunting-and-urbanization/2026-12-30_0d3eb1/README.md) · standards 26/29 · similarity 41.41%

- **Problem:** This study examines how the adoption of renewable energy influences stunting rates and urbanization in India and similar economies, addressing the relevance of these issues in developing nations.
- **What it does:** The research utilized data from the World Bank WDI to analyze trends in renewable energy consumption, stunting rates, urban population, and other health and economic indicators over two decades in India and six comparable countries.
- **Answer:** Higher renewable energy consumption correlates with reduced stunting rates and increased urbanization in India and similar economies.
- **Proposed solutions:** (1) Increase investment in renewable energy to reduce stunting rates. (2) Promote urban planning strategies that integrate renewable energy. (3) Enhance health expenditure to improve child nutrition and health outcomes. (4) Implement policies that support both renewable energy and urban development. (5) Monitor and adjust policies to ensure sustainable urbanization and health improvements.
- **Models:** forecasting = None (best of 0); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)

### [Growth, Inflation and Public Debt Sustainability in Emerging Markets](research/macroeconomics/public-debt-sustainability/2026-12-29_73fd7a)

`macroeconomics` · 2026-12-29 · [PDF](research/macroeconomics/public-debt-sustainability/2026-12-29_73fd7a/paper/paper.pdf) · [Word](research/macroeconomics/public-debt-sustainability/2026-12-29_73fd7a/paper/paper.docx) · [Notebook](research/macroeconomics/public-debt-sustainability/2026-12-29_73fd7a/notebook/reproduce.ipynb) · [Explainer video](explainers/macroeconomics/public-debt-sustainability/2026-12-29_73fd7a/README.md) · standards 24/32 · similarity 39.01%

- **Problem:** Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
- **What it does:** Open data were analysed with trend, decomposition, regression and forecasting models selected by cross-validation.
- **Answer:** General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
- **Proposed solutions:** (1) See the Discussion section of the paper.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 95.50%, explanatory 82.77%; previous study 95.50% as reported, 95.50% on the same test

### [Sanitation, Income and Child Stunting in South Asia](research/food-security/child-stunting-food-security/2026-12-29_3ada5f)

`food-security` · 2026-12-29 · [PDF](research/food-security/child-stunting-food-security/2026-12-29_3ada5f/paper/paper.pdf) · [Word](research/food-security/child-stunting-food-security/2026-12-29_3ada5f/paper/paper.docx) · [Notebook](research/food-security/child-stunting-food-security/2026-12-29_3ada5f/notebook/reproduce.ipynb) · [Explainer video](explainers/food-security/child-stunting-food-security/2026-12-29_3ada5f/README.md) · standards 29/32 · similarity 47.77%

- **Problem:** Child stunting, a critical health issue in South Asia, affects millions of children. This study investigates the factors driving stunting across countries and over time, focusing on sanitation, income, and undernourishment.
- **What it does:** We analyzed data from 2000 to 2023 on stunting, undernourishment, sanitation, and GDP per capita for seven South Asian countries, using statistical and machine learning models.
- **Answer:** Sanitation improvements significantly reduce child stunting more than economic growth or undernourishment reduction.
- **Proposed solutions:** (1) Increase access to basic sanitation services to reduce stunting, as it has the strongest negative correlation with stunting. (2) Implement policies to improve undernourishment, which has a positive but weaker correlation with stunting. (3) Promote economic growth, although its impact on stunting is less significant. (4) Target countries with higher stunting rates for more intensive interventions. (5) Monitor progress using machine learning models to forecast future trends in stunting.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.27%, explanatory 97.27%; previous study 99.27% as reported, 99.27% on the same test

### [Impact of Renewable Energy on Stunting and Water Stress in India and Similar Economies](research/public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd)

`public-health` · 2026-12-28 · [PDF](research/public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd/paper/paper.pdf) · [Word](research/public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd/paper/paper.docx) · [Notebook](research/public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/renewable-energy-on-stunting-water-stress/2026-12-28_5681bd/README.md) · standards 26/27 · similarity 29.09%

- **Problem:** The study examines how the adoption of renewable energy affects stunting and water stress in India and similar economies, addressing the critical health and environmental issues in these regions.
- **What it does:** We analyzed data on renewable energy consumption, stunting rates, and water stress indicators from 2000 to 2023, using panel regression and fixed effects models to identify correlations and causations.
- **Answer:** Higher renewable energy consumption correlates with lower stunting rates and reduced water stress in India and similar economies.
- **Proposed solutions:** (1) Increase renewable energy consumption to reduce stunting rates in India and similar economies. (2) Implement policies to enhance agricultural irrigation efficiency to mitigate water stress. (3) Invest in health expenditure to further reduce stunting rates, complementing renewable energy efforts. (4) Promote sustainable agricultural practices to reduce water usage and improve water stress levels. (5) Strengthen water management systems to balance the benefits of renewable energy and water resource sustainability.
- **Models:** forecasting = None (best of 0); explanation = None (best of 0); writer = ollama (qwen2.5:7b)

### [Evolution of Water Stress in India: The Role of Agricultural Withdrawal and Irrigation Expansion](research/water/water-stress-agriculture/2026-12-28_1aff93)

`water` · 2026-12-28 · [PDF](research/water/water-stress-agriculture/2026-12-28_1aff93/paper/paper.pdf) · [Word](research/water/water-stress-agriculture/2026-12-28_1aff93/paper/paper.docx) · [Notebook](research/water/water-stress-agriculture/2026-12-28_1aff93/notebook/reproduce.ipynb) · [Explainer video](explainers/water/water-stress-agriculture/2026-12-28_1aff93/README.md) · standards 29/32 · similarity 33.66%

- **Problem:** India faces rising freshwater stress, with agricultural water withdrawal contributing significantly. Understanding this trend is crucial for sustainable water management and policy-making.
- **What it does:** We analyzed agricultural water withdrawal and its impact on water stress in India over 28 years, comparing it with other countries like Pakistan, China, and Mexico. Data were sourced from the World Bank WDI.
- **Answer:** India's water stress increased by 9.48 percentage points from 1995 to 2022, driven by high agricultural water withdrawal.
- **Proposed solutions:** (1) Implement water-saving technologies and practices in agriculture to reduce withdrawal. (2) Enhance water productivity through better irrigation methods and water-efficient crops. (3) Develop and enforce water management policies to balance agricultural needs with overall water stress. (4) Increase public awareness and promote water conservation practices among farmers and the general public. (5) Invest in research and development to improve water-use efficiency in agricultural practices.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.95%, explanatory 94.42%; previous study 99.95% as reported, 99.95% on the same test

### [India's Growth and CO2 Emissions: Relative Decoupling and the Coal Gap](research/climate-energy/india-growth-emissions-decoupling/2026-12-27_c32ecf)

`climate-energy` · 2026-12-27 · [PDF](research/climate-energy/india-growth-emissions-decoupling/2026-12-27_c32ecf/paper/paper.pdf) · [Word](research/climate-energy/india-growth-emissions-decoupling/2026-12-27_c32ecf/paper/paper.docx) · [Notebook](research/climate-energy/india-growth-emissions-decoupling/2026-12-27_c32ecf/notebook/reproduce.ipynb) · [Explainer video](explainers/climate-energy/india-growth-emissions-decoupling/2026-12-27_c32ecf/README.md) · standards 32/37 · similarity 51.74%

- **Problem:** India's economic growth has been accompanied by rising CO2 emissions, posing a challenge to achieving sustainable development goals. This study examines how India's CO2 emissions have decoupled from its GDP growth since 1990, identifying key drivers and their impact on emissions intensity.
- **What it does:** The research analyzed India's CO2 emissions, GDP, population, energy consumption, and other indicators from 1990 to 2025, using panel regression and decomposition methods to understand the drivers of emissions changes.
- **Answer:** India's CO2 emissions have risen with GDP growth, but relative decoupling suggests potential for more sustainable development.
- **Proposed solutions:** (1) Increase the share of renewables in the energy mix to reduce carbon intensity. (2) Enhance energy efficiency to further reduce energy intensity of GDP. (3) Implement stricter regulations on coal use and promote cleaner alternatives. (4) Boost investment in low-carbon technologies and infrastructure to support sustainable growth. (5) Strengthen policies to ensure that economic growth is more aligned with environmental goals.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 94.45%, explanatory 98.19%; previous study 94.75% as reported, 93.92% on the same test

### [Out-of-Pocket Health Spending in India: Drivers, Trends, and Policy Implications](research/public-health/out-of-pocket-health-spending/2026-12-27_e167fe)

`public-health` · 2026-12-27 · [PDF](research/public-health/out-of-pocket-health-spending/2026-12-27_e167fe/paper/paper.pdf) · [Word](research/public-health/out-of-pocket-health-spending/2026-12-27_e167fe/paper/paper.docx) · [Notebook](research/public-health/out-of-pocket-health-spending/2026-12-27_e167fe/notebook/reproduce.ipynb) · [Explainer video](explainers/public-health/out-of-pocket-health-spending/2026-12-27_e167fe/README.md) · standards 26/32 · similarity 46.38%

- **Problem:** In India, a large share of health care is financed out-of-pocket, despite global trends suggesting this share should be decreasing. This study examines the drivers and policy levers that can lower this share, focusing on India and comparing it with other countries.
- **What it does:** We analyzed data on out-of-pocket health expenditure, current health expenditure as a share of GDP, GDP per capita, urban population, and life expectancy from 2000 to 2023, using panel regression and machine learning models.
- **Answer:** Higher government health expenditure and economic development correlate with lower out-of-pocket health spending in India.
- **Proposed solutions:** (1) Increase government health expenditure to reduce out-of-pocket spending. (2) Implement policies that promote income growth, but focus on complementary measures to reduce out-of-pocket spending. (3) Invest in urban infrastructure and services to lower out-of-pocket health spending. (4) Enhance public health systems to improve life expectancy and reduce out-of-pocket spending. (5) Promote economic development to increase GDP per capita and lower out-of-pocket health expenditure.
- **Models:** forecasting = Ridge autoregression (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 87.44%, explanatory 91.59%; previous study 87.44% as reported, 87.44% on the same test

### [Impact of Renewable Energy on Urbanization and Stunting in India and Similar Economies](research/public-health/renewable-energy-urbanization-stunting/2026-12-26_042f0e)

`public-health` · 2026-12-26 · [PDF](research/public-health/renewable-energy-urbanization-stunting/2026-12-26_042f0e/paper/paper.pdf) · [Word](research/public-health/renewable-energy-urbanization-stunting/2026-12-26_042f0e/paper/paper.docx) · [Notebook](research/public-health/renewable-energy-urbanization-stunting/2026-12-26_042f0e/notebook/reproduce.ipynb) · standards 27/28 · similarity 33.65%

- **Problem:** This study examines how the adoption of renewable energy impacts urbanization and stunting rates in India and similar economies, addressing the relevance of these issues in developing nations.
- **What it does:** We analyzed data from 2000 to 2023 on renewable energy consumption, urban population, stunting rates, GDP per capita, and health expenditure across India and six comparator countries using panel regression and machine learning models.
- **Answer:** Renewable energy consumption correlates with urbanization and stunting rates, with India showing steady growth.
- **Proposed solutions:** (1) Increase investment in renewable energy to support urbanization and improve health outcomes in India. (2) Implement policies that promote renewable energy consumption to reduce stunting rates among children under 5. (3) Develop targeted interventions based on the accuracy of predictive models to enhance urban planning and public health. (4) Monitor and adjust urban development strategies to ensure sustainable growth and address health disparities. (5) Invest in health infrastructure and services to support the growing urban population in line with renewable energy advancements.
- **Models:** forecasting = None (best of 0); explanation = Country FE + trends (best of 7); writer = ollama (qwen2.5:7b)

### [Jobless Growth and Youth Unemployment in India and Emerging Economies](research/labour-economics/youth-unemployment/2026-12-26_325e1d)

`labour-economics` · 2026-12-26 · [PDF](research/labour-economics/youth-unemployment/2026-12-26_325e1d/paper/paper.pdf) · [Word](research/labour-economics/youth-unemployment/2026-12-26_325e1d/paper/paper.docx) · [Notebook](research/labour-economics/youth-unemployment/2026-12-26_325e1d/notebook/reproduce.ipynb) · standards 31/32 · similarity 55.25%

- **Problem:** Youth unemployment remains high in India and emerging economies despite economic growth, a phenomenon known as 'jobless growth'. This study examines the role of tertiary enrolment and female labour-force participation in explaining this trend.
- **What it does:** We analyzed data from 1995 to 2024 for India and six other emerging economies, using World Bank WDI data to explore the relationship between GDP growth, tertiary enrolment, female labour-force participation, and youth unemployment.
- **Answer:** Youth unemployment persists in emerging economies despite economic growth due to mismatched tertiary education and weak GDP impact.
- **Proposed solutions:** (1) Implement policies that ensure higher education aligns with job market demands to reduce educated youth unemployment. (2) Increase job creation and training programs to support female participation in the labour market. (3) Strengthen economic growth to indirectly benefit youth employment, despite weak direct correlation. (4) Promote gender equality in the workforce to reduce the impact of female labour-force participation on youth unemployment. (5) Develop more accurate forecasting models to better predict and manage youth unemployment trends.
- **Models:** forecasting = Theta (best of 9); explanation = Gradient boosting (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 83.49%, explanatory 83.09%; previous study 83.49% as reported, 83.49% on the same test

### [Growth, Inflation and Public Debt Sustainability in Emerging Markets](research/macroeconomics/public-debt-sustainability/2026-12-25_8fdd70)

`macroeconomics` · 2026-12-25 · [PDF](research/macroeconomics/public-debt-sustainability/2026-12-25_8fdd70/paper/paper.pdf) · [Word](research/macroeconomics/public-debt-sustainability/2026-12-25_8fdd70/paper/paper.docx) · [Notebook](research/macroeconomics/public-debt-sustainability/2026-12-25_8fdd70/notebook/reproduce.ipynb) · [Explainer video](explainers/macroeconomics/public-debt-sustainability/2026-12-25_8fdd70/README.md) · standards 26/32 · similarity 39.4%

- **Problem:** Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
- **What it does:** Open data were analysed with trend, decomposition, regression and forecasting models selected by cross-validation.
- **Answer:** General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
- **Proposed solutions:** (1) See the Discussion section of the paper.
- **Models:** forecasting = Theta (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 95.50%, explanatory 82.77%; previous study 95.50% as reported, 95.50% on the same test

### [Sanitation, Income and Child Stunting in South Asia](research/food-security/child-stunting-food-security/2026-12-25_7be830)

`food-security` · 2026-12-25 · [PDF](research/food-security/child-stunting-food-security/2026-12-25_7be830/paper/paper.pdf) · [Word](research/food-security/child-stunting-food-security/2026-12-25_7be830/paper/paper.docx) · [Notebook](research/food-security/child-stunting-food-security/2026-12-25_7be830/notebook/reproduce.ipynb) · [Explainer video](explainers/food-security/child-stunting-food-security/2026-12-25_7be830/README.md) · standards 29/32 · similarity 48.46%

- **Problem:** Child stunting is a critical public health issue in South Asia, with high prevalence rates across several countries. Understanding the factors that contribute to stunting is essential for developing effective interventions.
- **What it does:** We analyzed data on sanitation access, income, and undernourishment from 2000 to 2023 in South Asian countries, including India, Bangladesh, Pakistan, Nepal, Indonesia, Nigeria, and Ethiopia, to identify key drivers of stunting.
- **Answer:** Improving sanitation access significantly reduces child stunting, with a 1 percentage point increase in sanitation access associated with a 0.0047 decrease in the log of stunting.
- **Proposed solutions:** (1) Increase sanitation access to reduce stunting, as a 1 percentage point increase in sanitation access was associated with a 0.0047 decrease in the log of stunting. (2) Address undernourishment, as it is a significant factor in stunting, though its decline is slower than stunting. (3) Enhance economic growth, as GDP per capita is associated with a 0.29 decrease in the log of stunting. (4) Implement targeted interventions in countries with lower sanitation access, such as Pakistan and Nigeria, to reduce stunting. (5) Monitor and improve sanitation services, as they have the strongest impact on reducing stunting.
- **Models:** forecasting = Gradient-boosting AR (best of 9); explanation = First-difference OLS (best of 7); writer = ollama (qwen2.5:7b)
- **Accuracy:** forecasting 99.27%, explanatory 97.27%; previous study 99.27% as reported, 99.27% on the same test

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
