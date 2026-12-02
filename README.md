# DS701 Final Project - Yelp

Private repository for our DS701 Fall 2026 group project. We selected **Yelp reviews** and will work individually in **Google Colab**.

## Team and Colab notebooks

| Member | Colab link |
| --- | --- |
| [@yly-28](https://github.com/yly-28) | [Open Q1 in Colab](https://colab.research.google.com/github/yly-28/ds701-final-project/blob/main/final_project_Yanlun.ipynb) |
| [@Johannes2755](https://github.com/Johannes2755) | [final_project_JohnB.ipynb](final_project_JohnB.ipynb) [causal_tone_cool.ipynb](causal_tone_cool.ipynb) (run locally in Jupyter; no Colab link) |
| [@xiding-code](https://github.com/xiding-code) | [final_project_George.ipynb](final_project_George.ipynb) (run locally in Jupyter; no Colab link) |

Each member can use their own Colab notebook. Add its link above and record actual work in [CONTRIBUTIONS.md](CONTRIBUTIONS.md). Team details and oral appointments are in [TEAM.md](TEAM.md).

## Data

The assignment provides 10,000 Yelp reviews from 2005-2015, including review text, star ratings, dates, and useful/funny/cool votes. Load the data directly in Colab:

```python
import random
import numpy as np
import pandas as pd

SEED = 701
random.seed(SEED)
np.random.seed(SEED)
reviews = pd.read_json("https://tools4ds.github.io/ds701/data/review.json", lines=True)
reviews.head()
```

Use `random_state=SEED` for stochastic models and data splits. Keep downloaded data out of Git.

Quick exploration: [yelp_exploration.ipynb](yelp_exploration.ipynb). Open a copy in Colab to inspect ratings, review length, votes, publication years, and rating-associated words; the closing section suggests questions for discussion.

## Requirements and dates

- Complete [QUESTIONS.md](QUESTIONS.md) with **2-3 questions**, including at least one **causal or counterfactual** question. Include its causal diagram, treatment, outcome, and planned adjustment variables.
- **Before our Nov 19 or Nov 23 checkpoint oral:** push the completed `QUESTIONS.md`.
- **By Dec 2, 2026, 11:59 pm:** put the submission notebook, report PDF, and completed `CONTRIBUTIONS.md` in this repository; submit the **PDF and repository link on Gradescope**. Export the submission notebook from Colab with a working data-loading cell, fixed seeds, and a successful fresh-runtime run. A Colab link alone does not replace the notebook file required in the repository.
- The report is **at most 3 pages including figures**, excluding references. For each question, explain the question, approach and why, evidence, and limitations, including what can and cannot be claimed causally.
- **Final oral: Dec 3 or Dec 4.** Each oral starts with a 5-minute summary. Grading: team 70%, checkpoint individual 10%, final individual 20%. Everyone must understand and justify their work, including AI-assisted work.

Original instructions: [final-project.pdf](final-project.pdf). Recommended completion target: Nov 30. Research questions, task ownership, and oral appointment times are still to be agreed by the team.

Keep this repository **private**.
