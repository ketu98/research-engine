<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Out-of-Pocket Health Spending in India: Drivers, Trends, and Policy Implications
Research question: Why do households in India still finance a large share of health care out of pocket, how is this share evolving, and which public-financing levers are associated with lowering it?
Country: India
Measures: oop_share = Out-of-pocket expenditure (% of current health expenditure); che_gdp = Current health expenditure (% of GDP); gdp_pc = GDP per capita (constant 2015 US$) (US$); urban = Urban population (% of total population)

Verified findings (the ONLY numbers you may use):
- In India, out-of-pocket expenditure fell by 27.8 percentage points, from 71.7% in 2000 to 43.9% in 2023.
- Among 7 countries compared, India is the second-highest; Bangladesh is highest (79.3%) and Thailand lowest (9.9%).
- When current health expenditure rose within a country, out-of-pocket expenditure tended to go up.
- When GDP per capita rose within a country, out-of-pocket expenditure tended to go up.
- When urban population rose within a country, out-of-pocket expenditure tended to go down.
- Forecast for 2033: about 33.9% (likely range 23.2% to 49.5%).

Policy ideas from the paper:
- Increase current health expenditure as a share of GDP to lower out-of-pocket health expenditure.
- Promote economic growth to reduce out-of-pocket health expenditure, as each 1% increase in GDP per capita reduces out-of-pocket expenditure by 0.76 percentage points.
- Target urban populations with policies to reduce out-of-pocket health expenditure, as urban areas have lower out-of-pocket expenditure.
- Implement policies to increase the urban population, as each 1% increase in urban population reduces out-of-pocket expenditure by 0.06 percentage points.
- Enhance public health financing to reduce the reliance on out-of-pocket payments, as current health expenditure as a share of GDP is positively associated with out-of-pocket health expenditure.

Return JSON with exactly these keys:
{"plain_title": "max 8 words, a plain title",
 "measure_name": "2-4 everyday lowercase words for the main measure, e.g. water stress",
 "question": "the research question in plain words, max 20 words",
 "hook": ["2 short sentences that make a viewer care, ending with the question the study asks"],
 "why": {"say": ["2-3 sentences on why this matters to ordinary people"], "points": ["2-3 on-screen phrases, max 6 words each"]},
 "problem": ["2 sentences stating the problem in everyday terms"],
 "meaning": {"say": ["2-3 sentences on what the findings mean together"], "points": ["2-3 phrases, max 6 words"]},
 "glossary": {"<measure id>": "one plain sentence saying what the measure means, with an everyday comparison"},
 "solutions": [{"short": "max 7 words", "because": "the finding it answers, max 12 words", "say": "one sentence on what to do"}  (3 or 4 items, based on the policy ideas and findings)],
 "takeaway": "one sentence: the single thing to remember"}
Rules: do not invent numbers or facts; only use numbers from the verified findings; never claim a cause that the findings do not state; keep every sentence under 25 words.
