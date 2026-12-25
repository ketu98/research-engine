<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Sanitation, Income and Child Stunting in South Asia
Research question: Which factors best explain differences in child stunting across countries and over time?
Country: India
Measures: stunting = Stunting prevalence (under-5, modeled estimate) (%); undernourish = Prevalence of undernourishment (% of population); sanitation = Basic sanitation services (% of population); gdp_pc = GDP per capita (constant 2015 US$) (US$)

Verified findings (the ONLY numbers you may use):
- In India, stunting prevalence (under-5, modeled estimate) fell by 17.2 percentage points, from 50% in 2000 to 32.8% in 2023.
- Among 7 countries compared, India is the 4th-highest; Ethiopia is highest (35.6%) and Indonesia lowest (23.1%).
- For prevalence of undernourishment, the study found no clear link once each country's own differences were taken into account.
- For basic sanitation services, the study found no clear link once each country's own differences were taken into account.
- For GDP per capita, the study found no clear link once each country's own differences were taken into account.
- Forecast for 2033: about 28.7% (likely range 27.2% to 30.2%).

Policy ideas from the paper:
- Increase sanitation access to reduce stunting, as a 1 percentage point increase in sanitation access was associated with a 0.0047 decrease in the log of stunting.
- Address undernourishment, as it is a significant factor in stunting, though its decline is slower than stunting.
- Enhance economic growth, as GDP per capita is associated with a 0.29 decrease in the log of stunting.
- Implement targeted interventions in countries with lower sanitation access, such as Pakistan and Nigeria, to reduce stunting.
- Monitor and improve sanitation services, as they have the strongest impact on reducing stunting.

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
