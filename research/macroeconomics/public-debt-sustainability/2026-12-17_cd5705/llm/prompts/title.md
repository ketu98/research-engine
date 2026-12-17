<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
Write the title for this research paper. Rules: 7-12 words; specific and informative, naming the
place, the subject and the main finding or method; journal style (IEEE / Springer); no question marks, no quotation
marks, no clickbait, and at most one colon. Reply with the title only.

Working title: Growth, Inflation and Public Debt Sustainability in Emerging Markets
Research question: Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
Headline finding: General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
Abstract: It appears you have a dataset with country debt information and a trend analysis for each country. Let's break down the information and analyze it in a structured way:

The dataset includes the following fields for each country:
`iso3`: ISO 3166-1 alpha-3 country code
`country`: Full country name
`debt`: Debt level as a percentage of GDP
`debt_year`: Year when the debt level was recorded
`growth`: Annual growth rate
`inflation`: Annual inflation rate

The trend analysis provides the following fields for each country:
`country`: Full country name
`slope_per_year`: Slope of the linear regression line per year
`ci95`: 95% confidence interval for the slope
`p_value`: P-value for the significance of the slope
`r2`: Coefficient of determination (R²)
`recent10_slope`: Slope of the linear regression line for the last 10 years
`years`: Years covered in the analysis

1. High Debt Countries:
Countries with high debt levels include:
VEN (Venezuela): Debt level is `NaN`, growth is 7.0%, and inflation is 174.7%.
YEM (Yemen): Debt level is `NaN`, growth is 1.5%, and inflation is 12.0%.

2. Countries with High Growth and Low Inflation:
BDI (Burundi): Debt level is 37.6%, growth is 4.6%, and inflat
