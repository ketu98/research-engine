<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the numbers precisely, refer to every listed figure and table token at least once, and interpret statistical uncertainty honestly. Do not speculate about causes beyond the evidence. Subsection: Trends and Cross-Country Position.

FIGURE/TABLE TOKENS YOU MUST USE: {fig:fig_target_trends}, {tab:tab_descriptive}

FACTS (the only numbers you may use):
{
 "descriptive": {
  "focus": [
   {
    "indicator": "co2",
    "label": "CO2 emissions",
    "unit": "Mt CO2",
    "first_year": 1990,
    "first_value": 584.082,
    "last_year": 2025,
    "last_value": 3203.406,
    "change_pct": 448.5,
    "cagr_pct": 4.98,
    "mean": 1628.439,
    "sd": 828.518,
    "n": 36
   },
   {
    "indicator": "gdp",
    "label": "GDP (PPP, constant int-$)",
    "unit": "int-$",
    "first_year": 1990,
    "first_value": 1750993000000.0,
    "last_year": 2022,
    "last_value": 10476248645535.0,
    "change_pct": 498.3,
    "cagr_pct": 5.75,
    "mean": 4891528457878.0,
    "sd": 2764508926762.934,
    "n": 33
   },
   {
    "indicator": "population",
    "label": "Population",
    "unit": "persons",
    "first_year": 1990,
    "first_value": 864972221.0,
    "last_year": 2025,
    "last_value": 1463865527.0,
    "change_pct": 69.2,
    "cagr_pct": 1.51,
    "mean": 1186971260.222,
    "sd": 184665903.757,
    "n": 36
   },
   {
    "indicator": "energy",
    "label": "Primary energy consumption",
    "unit": "TWh",
    "first_year": 1990,
    "first_value": 2300.701,
    "last_year": 2024,
    "last_value": 11336.057,
    "change_pct": 392.7,
    "cagr_pct": 4.8,
    "mean": 5804.678,
    "sd": 2720.787,
    "n": 35
   },
   {
    "indicator": "coal_co2",
    "label": "CO2 from coal",
    "unit": "Mt CO2",
    "first_year": 1990,
    "first_value": 366.505,
    "last_year": 2025,
    "last_value": 2132.609,
    "change_pct": 481.9,
    "cagr_pct": 5.16,
    "mean": 1033.333,
    "sd": 558.927,
    "n": 36
   },
   {
    "indicator": "co2_per_capita",
    "label": "CO2 per capita",
    "unit": "t CO2/person",
    "first_year": 1990,
    "first_value": 0.675,
    "last_year": 2025,
    "last_value": 2.188,
    "change_pct": 224.1,
    "cagr_pct": 3.42,
    "mean": 1.301,
    "sd": 0.485,
    "n": 36
   },
   {
    "indicator": "renew_share",
    "label": "Renewables share of primary energy",
    "unit": "%",
    "first_year": 1990,
    "first_value": 8.068,
    "last_year": 2024,
    "last_value": 9.146,
    "change_pp": 1.08,
    "mean": 7.108,
    "sd": 1.103,
    "n": 35
   },
   {
    "indicator": "coal_share",
    "label": "Coal share of primary energy",
    "unit": "%",
    "first_year": 1990,
    "first_value": 55.76,
    "last_year": 2024,
    "last_value": 56.578,
    "change_pp": 0.82,
    "mean": 54.605,
    "sd": 1.843,
    "n": 35
   },
   {
    "indicator": "lowcarbon_elec",
    "label": "Low-carbon share of electricity",
    "unit": "%",
    "first_year": 1990,
    "first_value": 25.319,
    "last_year": 2025,
    "last_value": 26.653,
    "change_pp": 1.33,
    "mean": 19.576,
    "sd": 2.777,
    "n": 36
   }
  ],
  "latest_by_country": [
   {
    "iso3": "CHN",
    "country": "China",
    "co2": 12417.493,
    "co2_year": 2025,
    "gdp": 26966016991166.0,
    "population": 1416096093.0,
    "energy": 48987.102,
    "coal_co2": 8843.185,
    "co2_per_capita": 8.769,
    "renew_share": 17.472,
    "coal_share": 52.807,
    "lowcarbon_elec": 41.651
   },
   {
    "iso3": "USA",
    "country": "United States",
    "co2": 5035.562,
    "co2_year": 2025,
    "gdp": 19493170182843.0,
    "population": 347275809.0,
    "energy": 26528.611,
    "coal_co2": 756.769,
    "co2_per_capita": 14.5,
    "renew_share": 12.05,
    "coal_share": 8.333,
    "lowcarbon_elec": 43.002
   },
   {
    "iso3": "IND",
    "country": "India",
    "co2": 3203.406,
    "co2_year": 2025,
    "gdp": 10476248645535.0,
    "population": 1463865527.0,
    "energy": 11336.057,
    "coal_co2": 2132.609,
    "co2_per_capita": 2.188,
    "renew_share": 9.146,
    "coal_share": 56.578,
    "lowcarbon_elec": 26.653
   },
   {
    "iso3": "IDN",
    "country": "Indonesia",
    "co2": 821.803,
    "co2_year": 2025,
    "gdp": 3500093638879.0,
    "population": 285721230.0,
    "energy": 2984.731,
    "coal_co2": 462.812,
    "co2_per_capita": 2.876,
    "renew_share": 10.954,
    "coal_share": 43.848,
    "lowcarbon_elec": 18.09
   },
   {
    "iso3": "DEU",
    "country": "Germany",
    "co2": 573.466,
    "co2_year": 2025,
    "gdp": 3909612753939.0,
    "population": 84075075.0,
    "energy": 3195.441,
    "coal_co2": 160.174,
    "co2_per_capita": 6.821,
    "renew_share": 23.968,
    "coal_share": 13.88,
    "lowcarbon_elec": 59.092
   },
   {
    "iso3": "BRA",
    "country": "Brazil",
    "co2": 496.686,
    "co2_year": 2025,
    "gdp": 3187412907763.0,
    "population": 212812397.0,
    "energy": 3919.054,
    "coal_co2": 55.048,
    "co2_per_capita": 2.334,
    "renew_share": 49.616,
    "coal_share": 3.863,
    "lowcarbon_elec": 88.716
   },
   {
    "iso3": "GBR",
    "country": "United Kingdom",
    "co2": 319.884,
    "co2_year": 2025,
    "gdp": 2615230634906.0,
    "population": 69551334.0,
    "energy": 1936.96,
    "coal_co2": 5.279,
    "co2_per_capita": 4.599,
    "renew_share": 21.293,
    "coal_share": 2.45,
    "lowcarbon_elec": 64.418
   }
  ]
 },
 "trend": {
  "BRA": {
   "country": "Brazil",
   "slope_per_year": 8.776,
   "ci95": [
    7.045,
    10.507
   ],
   "p_value": 0.0,
   "r2": 0.864,
   "recent10_slope": 0.655,
   "years": [
    1990,
    2025
   ]
  },
  "CHN": {
   "country": "China",
   "slope_per_year": 323.043,
   "ci95": [
    296.684,
    349.402
   ],
   "p_value": 0.0,
   "r2": 0.962,
   "recent10_slope": 316.251,
   "years": [
    1990,
    2025
   ]
  },
  "DEU": {
   "country": "Germany",
   "slope_per_year": -10.957,
   "ci95": [
    -12.913,
    -9.001
   ],
   "p_value": 0.0,
   "r2": 0.91,
   "recent10_slope": -27.062,
   "years": [
    1990,
    2025
   ]
  },
  "GBR": {
   "country": "United Kingdom",
   "slope_per_year": -9.075,
   "ci95": [
    -10.732,
    -7.418
   ],
   "p_value": 0.0,
   "r2": 0.877,
   "recent10_slope": -10.383,
   "years": [
    1990,
    2025
   ]
  },
  "IDN": {
   "country": "Indonesia",
   "slope_per_year": 17.394,
   "ci95": [
    15.43,
    19.359
   ],
   "p_value": 0.0,
   "r2": 0.959,
   "recent10_slope": 30.31,
   "years": [
    1990,
    2025
   ]
  },
  "IND": {
   "country": "India",
   "slope_per_year": 76.987,
   "ci95": [
    68.085,
    85.888
   ],
   "p_value": 0.0,
   "r2": 0.958,
   "recent10_slope": 97.653,
   "years": [
    1990,
    2025
   ]
  },
  "USA": {
   "country": "United States",
   "slope_per_year": -15.417,
   "ci95": [
    -34.001,
    3.168
   ],
   "p_value": 0.104,
   "r2": 0.169,
   "recent10_slope": -37.905,
   "years": [
    1990,
    2025
   ]
  }
 },
 "coverage": {
  "co2": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "co2_per_capita": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "coal_co2": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "coal_share": {
   "countries": 7,
   "years": [
    1990,
    2024
   ],
   "obs": 245
  },
  "energy": {
   "countries": 7,
   "years": [
    1990,
    2024
   ],
   "obs": 245
  },
  "gdp": {
   "countries": 7,
   "years": [
    1990,
    2022
   ],
   "obs": 231
  },
  "lowcarbon_elec": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 251
  },
  "population": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "renew_share": {
   "countries": 7,
   "years": [
    1990,
    2024
   ],
   "obs": 245
  }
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

