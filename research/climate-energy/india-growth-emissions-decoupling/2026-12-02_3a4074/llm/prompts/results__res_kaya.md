<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the numbers precisely, refer to every listed figure and table token at least once, and interpret statistical uncertainty honestly. Do not speculate about causes beyond the evidence. Subsection: Drivers of Change: Kaya-LMDI Decomposition.

FIGURE/TABLE TOKENS YOU MUST USE: {fig:fig_kaya_lmdi}, {tab:tab_kaya}

FACTS (the only numbers you may use):
{
 "kaya_lmdi": {
  "method": "Additive LMDI-I decomposition of the Kaya identity C = P·(G/P)·(E/G)·(C/E) (Ang, 2005)",
  "factors": {
   "population": "Population",
   "affluence": "Affluence (GDP per capita)",
   "energy_intensity": "Energy intensity of GDP",
   "carbon_intensity": "Carbon intensity of energy"
  },
  "by_country": [
   {
    "iso3": "BRA",
    "country": "Brazil",
    "start": 1990,
    "end": 2022,
    "target_start": 218.66,
    "target_end": 480.65,
    "total_change": 261.99,
    "population": 114.31,
    "affluence": 214.68,
    "energy_intensity": -39.51,
    "carbon_intensity": -27.49,
    "residual": -0.0
   },
   {
    "iso3": "CHN",
    "country": "China",
    "start": 1990,
    "end": 2022,
    "target_start": 2488.3,
    "target_end": 11695.01,
    "total_change": 9206.71,
    "population": 1257.81,
    "affluence": 11087.84,
    "energy_intensity": -2088.28,
    "carbon_intensity": -1050.65,
    "residual": -0.0
   },
   {
    "iso3": "DEU",
    "country": "Germany",
    "start": 1990,
    "end": 2022,
    "target_start": 1054.8,
    "target_end": 670.02,
    "total_change": -384.78,
    "population": 45.34,
    "affluence": 516.44,
    "energy_intensity": -725.74,
    "carbon_intensity": -220.81,
    "residual": 0.0
   },
   {
    "iso3": "GBR",
    "country": "United Kingdom",
    "start": 1990,
    "end": 2022,
    "target_start": 601.95,
    "target_end": 310.4,
    "total_change": -291.55,
    "population": 76.0,
    "affluence": 167.03,
    "energy_intensity": -340.55,
    "carbon_intensity": -194.03,
    "residual": 0.0
   },
   {
    "iso3": "IDN",
    "country": "Indonesia",
    "start": 1990,
    "end": 2022,
    "target_start": 157.38,
    "target_end": 751.75,
    "total_change": 594.38,
    "population": 159.03,
    "affluence": 442.79,
    "energy_intensity": -23.36,
    "carbon_intensity": 15.92,
    "residual": 0.0
   },
   {
    "iso3": "IND",
    "country": "India",
    "start": 1990,
    "end": 2022,
    "target_start": 584.08,
    "target_end": 2821.41,
    "total_change": 2237.33,
    "population": 709.61,
    "affluence": 1831.68,
    "energy_intensity": -445.53,
    "carbon_intensity": 141.56,
    "residual": -0.0
   },
   {
    "iso3": "USA",
    "country": "United States",
    "start": 1990,
    "end": 2022,
    "target_start": 5129.97,
    "target_end": 5065.99,
    "total_change": -63.99,
    "population": 1522.15,
    "affluence": 2277.83,
    "energy_intensity": -2988.09,
    "carbon_intensity": -875.88,
    "residual": 0.0
   }
  ],
  "focus_periods": [
   {
    "period": "1990-1995",
    "population": 70.18,
    "affluence": 79.85,
    "energy_intensity": 19.82,
    "carbon_intensity": 12.71,
    "total_change": 182.54
   },
   {
    "period": "1995-2000",
    "population": 83.22,
    "affluence": 129.55,
    "energy_intensity": -15.98,
    "carbon_intensity": -3.61,
    "total_change": 193.19
   },
   {
    "period": "2000-2005",
    "population": 93.36,
    "affluence": 217.35,
    "energy_intensity": -83.78,
    "carbon_intensity": -5.15,
    "total_change": 221.78
   },
   {
    "period": "2005-2010",
    "population": 104.91,
    "affluence": 400.22,
    "energy_intensity": -74.2,
    "carbon_intensity": 66.7,
    "total_change": 497.63
   },
   {
    "period": "2010-2015",
    "population": 127.72,
    "affluence": 495.77,
    "energy_intensity": -169.79,
    "carbon_intensity": 97.12,
    "total_change": 550.82
   },
   {
    "period": "2015-2020",
    "population": 126.96,
    "affluence": 316.3,
    "energy_intensity": -192.46,
    "carbon_intensity": -61.87,
    "total_change": 188.94
   },
   {
    "period": "2020-2022",
    "population": 42.18,
    "affluence": 370.95,
    "energy_intensity": -61.02,
    "carbon_intensity": 50.33,
    "total_change": 402.43
   }
  ],
  "focus_end_year": 2022
 }
}

REFERENCES (cite as [@key]):
- friedlingstein2023gcb: Global Carbon Budget 2023 (2023)
- owid2024co2: CO2 and Greenhouse Gas Emissions (2023)
- ei2025review: Statistical Review of World Energy (2025)
- kaya1997: Environment, Energy, and Economy: Strategies for Sustainability (1997)
- ang2005lmdi: The LMDI approach to decomposition analysis: a practical guide (2005)
- tapio2005: Towards a theory of decoupling: degrees of decoupling in the EU and the case of road traffic in Finland between 1970 and 2001 (2005)
- haberl2020decoupling: A systematic review of the evidence on decoupling of GDP, resource use and GHG emissions, part II: synthesizing the insights (2020)
- hubacek2021decoupling: Evidence of decoupling consumption-based CO2 emissions from economic growth (2021)
- raupach2007drivers: Global and regional drivers of accelerating CO2 emissions (2007)
- lequere2019drivers: Drivers of declining CO2 emissions in 18 developed economies (2019)
- peters2017indicators: Key indicators to track current progress and future ambition of the Paris Agreement (2017)
- ipcc2022wg3: Climate Change 2022: Mitigation of Climate Change. Contribution of Working Group III to the Sixth Assessment Report of the Intergovernmental Panel on Climate Change (2022)
- indiandc2022: India's Updated First Nationally Determined Contribution Under Paris Agreement (2021--2030) (2022)
- indiandc2026: India's Nationally Determined Contribution (2031--2035) (2026)
- indiabur4: India: Fourth Biennial Update Report to the United Nations Framework Convention on Climate Change (2024)
- hyndman2021fpp3: Forecasting: Principles and Practice (2021)
- maddison2023: Maddison Project Database 2023 (2023)

