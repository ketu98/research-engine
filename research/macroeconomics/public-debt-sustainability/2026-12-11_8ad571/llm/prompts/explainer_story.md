<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Sustainability of General Government Debt in Emerging Markets: Evidence from Growth and Inflation Dynamics
Research question: Is the general government debt ratio on a sustainable path given growth and inflation dynamics?
Country: IND
Measures: debt = General government gross debt (% of GDP); growth = Real GDP growth (%); inflation = Inflation, average consumer prices (%)

Verified findings (the ONLY numbers you may use):
- In IND, general government gross debt rose by 3.5 percentage points, from 74.9% in 2000 to 78.4% in 2029.
- Among 229 countries compared, IND is the 54th-highest; ERI is highest (260%) and YEM lowest (nan%).
- When real GDP growth rose within a country, general government gross debt tended to go down.
- When inflation, average consumer prices rose within a country, general government gross debt tended to go down.
- Forecast for 2039: about 79.2% (likely range 60.7% to 103%).

Policy ideas from the paper:
- See the Discussion section of the paper.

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
