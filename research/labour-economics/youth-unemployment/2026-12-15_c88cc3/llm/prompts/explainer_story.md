<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Jobless Growth and Youth Unemployment in India and Emerging Economies
Research question: Why does youth unemployment remain high despite economic growth, and what role do tertiary enrolment and female participation play?
Country: India
Measures: youth_unemp = Youth unemployment (15-24) (% of labour force); gdp_growth = GDP growth (% annual); tertiary = Tertiary school enrolment (% gross); female_lfp = Female labour-force participation (% of female pop 15+)

Verified findings (the ONLY numbers you may use):
- In India, youth unemployment (15-24) fell by 4.5 percentage points, from 20.2% in 1995 to 15.7% in 2024.
- Among 7 countries compared, India is the third-highest; South Africa is highest (60.2%) and Vietnam lowest (6.3%).
- For GDP growth, the study found no clear link once each country's own differences were taken into account.
- For tertiary school enrolment, the study found no clear link once each country's own differences were taken into account.
- For female labour-force participation, the study found no clear link once each country's own differences were taken into account.
- Forecast for 2034: about 15.8% (likely range 11.2% to 22.3%).

Policy ideas from the paper:
- Increase job creation in sectors that absorb educated youth, reducing the mismatch between tertiary enrolment and job demand.
- Promote policies that enhance the employability of female graduates, leveraging their participation in the labour force.
- Strengthen economic growth drivers to indirectly reduce youth unemployment, as GDP growth has a weak but positive impact.
- Implement targeted interventions to improve the skills of youth, making them more attractive to employers.
- Develop and implement predictive models to forecast youth unemployment trends, enabling proactive policy responses.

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
