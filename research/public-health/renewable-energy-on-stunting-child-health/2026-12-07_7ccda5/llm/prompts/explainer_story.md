<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Renewable Energy on Stunting and Child Health in India and Similar Economies
Research question: How does renewable energy consumption affect stunting and child health outcomes in India and similar economies?
Country: India
Measures: sh_sta_stnt_me_zs = Prevalence of stunting, height for age (% of children under 5); sh_sta_airp_p5 = Mortality rate attributed to household and ambient air pollution (per 100,000 live births); eg_fec_rnew_zs = Renewable energy consumption (% of total final energy consumption)

Verified findings (the ONLY numbers you may use):
- In India, prevalence of stunting, height for age fell by 282 percentage points, from 362% in 2000 to 80% in 2023.
- Among 7 countries compared, India is the third-highest; Indonesia is highest (140%) and China lowest (16%).

Policy ideas from the paper:
- Increase renewable energy consumption to reduce stunting rates and improve child health outcomes.
- Invest in renewable energy infrastructure to support long-term health improvements.
- Implement policies that encourage higher renewable energy use to address air pollution and related health issues.
- Enhance health expenditure to support overall child health, despite trends showing a slight decrease.
- Promote life expectancy improvements through a combination of health policies and renewable energy initiatives.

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
