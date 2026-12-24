<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Renewable Energy on Stunting and Forest Cover in India and Similar Economies
Research question: How does renewable energy consumption affect stunting and forest cover in India and similar economies?
Country: India
Measures: sh_sta_stnt_me_zs = Prevalence of stunting, height for age (% of children under 5); ag_lnd_frst_zs = Forest area (% of land area); eg_fec_rnew_zs = Renewable energy consumption (% of total final energy consumption)

Verified findings (the ONLY numbers you may use):
- In India, prevalence of stunting, height for age fell by 261 percentage points, from 362% in 2000 to 101% in 2020.
- Among 7 countries compared, India is the highest; India is highest (101%) and Poland lowest (3%).
- When renewable energy consumption rose within a country, prevalence of stunting, height for age tended to go up.

Policy ideas from the paper:
- Increase renewable energy consumption to reduce stunting rates
- Promote policies that enhance forest cover through renewable energy
- Invest in health expenditure to further reduce stunting rates
- Implement sustainable development strategies that balance energy consumption and environmental protection
- Encourage international cooperation to share best practices in renewable energy and health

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
