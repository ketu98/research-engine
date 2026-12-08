<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
Write the title for this research paper. Rules: 7-12 words; specific and informative, naming the
place, the subject and the main finding or method; journal style (IEEE / Springer); no question marks, no quotation
marks, no clickbait, and at most one colon. Reply with the title only.

Working title: Growth, Inflation and Public Debt Sustainability in Emerging Markets
Research question: Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
Headline finding: General government gross debt in IND changed by +3.50 percentage points between 2000 and 2029.
Abstract: It looks like you have a dataset containing debt, growth, and inflation data for various countries, along with trend analysis for each country. Let's break down the information and provide some insights:
Columns:
`iso3`: ISO 3166-1 alpha-3 country code
`country`: Country name
`debt`: Debt as a percentage of GDP
`debt_year`: Year for which the debt data is relevant
`growth`: Annual growth rate
`inflation`: Annual inflation rate
Trend Analysis:
`slope_per_year`: The slope of the linear regression line per year
`ci95`: 95% confidence interval for the slope
`p_value`: Statistical significance of the slope
`r2`: Coefficient of determination (R-squared) indicating the goodness of fit
`recent10_slope`: Slope for the most recent 10 years
`years`: Range of years for the trend analysis

1. High Debt Countries:
Countries with high debt include:
VEN (Venezuela): Debt of 0% (NaN), growth of 7%, and inflation of 174.7%.
YEM (Yemen): Debt of 0% (NaN), growth of 1.5%, and inflation of 12%.

2. Low Debt Countries:
Countries with low debt include:
NRU (Nauru): Debt of 0.4%, growth of 2%, and inflation of 2.7%.
MAC (Macau): Debt of 0.0%, growth of 3%, and inflation of 2.1%.

3. Trend Analysis:
Positi
