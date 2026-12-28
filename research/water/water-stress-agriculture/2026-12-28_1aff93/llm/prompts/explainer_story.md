<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Evolution of Water Stress in India: The Role of Agricultural Withdrawal and Irrigation Expansion
Research question: How is the level of water stress evolving, and how much is explained by agricultural withdrawal and irrigation expansion?
Country: India
Measures: water_stress = Level of water stress (% of available freshwater); agri_withdrawal = Agricultural freshwater withdrawal (% of total); water_productivity = Water productivity (constant 2015 US$ GDP per m3)

Verified findings (the ONLY numbers you may use):
- In India, water stress rose by 9.5 percentage points, from 57% in 1995 to 66.5% in 2022.
- Among 7 countries compared, India is the third-highest; Egypt is highest (141%) and Australia lowest (4.7%).
- For agricultural freshwater withdrawal, the study found no clear link once each country's own differences were taken into account.
- For water productivity, the study found no clear link once each country's own differences were taken into account.
- Forecast for 2032: about 66.5% (likely range 66.4% to 66.7%).

Policy ideas from the paper:
- Implement water-saving technologies and practices in agriculture to reduce withdrawal.
- Enhance water productivity through better irrigation methods and water-efficient crops.
- Develop and enforce water management policies to balance agricultural needs with overall water stress.
- Increase public awareness and promote water conservation practices among farmers and the general public.
- Invest in research and development to improve water-use efficiency in agricultural practices.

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
