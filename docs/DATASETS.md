# Allowed dataset menu

Source: [the assignment](../final-project.pdf), pp. 2-4. Choose **one**. The three question directions for each dataset below paraphrase the assignment's starter questions; they are options, not three mandatory questions.

`src/data.py` implements the loading formats specified by the assignment. All four loaders were checked against the live assignment sources during repository setup; row counts matched the brief, and Political blogs retained its directed edges. This checks loading, not the validity of an analysis or dataset selection. Sizes and descriptions below come from the assignment.

## Yelp reviews (`DATASET = "yelp"`)

- 10,000 reviews, 524 businesses, 5,679 users, 2005-2015; about 9.1 MB.
- JSON Lines: <https://tools4ds.github.io/ds701/data/review.json>.
- Fields include star ratings, text, dates, and funny/useful/cool votes.
- Loader returns `tables["reviews"]` using `pd.read_json(..., lines=True)`.
- Q direction 1: TF-IDF rating prediction against a sensible baseline; inspect informative terms.
- Q direction 2: Interpretable review clusters/topics, their ratings, and temporal drift.
- Causal direction: Does greater review length cause more useful votes, or do user, business, and review-age confounds explain the relationship? What is unidentifiable from the snapshot?
- Defend tokenization, minimum document frequency, stop words, and n-grams.

## MovieLens-100k (`DATASET = "movielens"`)

- 100,000 ratings, 943 users, 1,682 movies; about 4.9 MB ZIP.
- Source: <https://files.grouplens.org/datasets/movielens/ml-100k.zip>.
- `u.data`: tab-separated user, item, rating, timestamp. Read the ZIP's README for metadata definitions and dataset conditions.
- Loader returns `tables["ratings"]`, `tables["users"]`, and `tables["movies"]`; genre flags follow the bundled MovieLens column order.
- Q direction 1: Compare global/user/item means, item-item collaborative filtering, and matrix factorization using an honest split.
- Q direction 2: Evaluate short-history users and discuss genuinely new users.
- Causal direction: User choice makes ratings non-randomly missing; consider popularity bias and feedback after deployment. State what logged ratings alone can support.
- Evaluate per user and consider ranking, rather than relying only on overall RMSE. Explain what the split permits you to conclude.

## Political blogs (`DATASET = "polblogs"`)

- 2004 directed network: 1,490 blogs and approximately 19,000 links, with liberal/conservative labels; about 951 KB.
- GML: <https://tools4ds.github.io/ds701/data/polblogs.gml>.
- Loader returns `tables["graph"]` using `nx.read_gml(...)`; node attribute `value` is 0 for liberal and 1 for conservative.
- **Requires the optional Graphs II module** on centrality and community detection.
- Q direction 1: Degree distributions, components, clustering, and agreement among centrality measures.
- Q direction 2: Detect communities without labels, then quantify agreement with political sides and inspect disagreements.
- Counterfactual direction: Remove top bridge blogs and quantify changes in cross-side connectivity; a hyperlink does not establish influence.
- Preserve and justify treatment of directed edges; do not infer label agreement from a picture alone.

## NSW job training (`DATASET = "nsw"`)

- Experimental treated: 185; experimental control: 260; CPS controls: 15,992; PSID controls: 2,490. Under 2 MB total.
- Source page: <https://users.nber.org/~rdehejia/nswdata2.html>.
- Files: [treated](https://users.nber.org/~rdehejia/data/nswre74_treated.txt), [experimental controls](https://users.nber.org/~rdehejia/data/nswre74_control.txt), [CPS controls](https://users.nber.org/~rdehejia/data/cps_controls.txt), [PSID controls](https://users.nber.org/~rdehejia/data/psid_controls.txt).
- Whitespace-separated with no header; columns: treatment, age, education, black, hispanic, married, nodegree, earnings 1974, earnings 1975, earnings 1978.
- Loader returns `tables["experimental_treated"]`, `tables["experimental_control"]`, `tables["cps_control"]`, `tables["psid_control"]`; earnings columns are named `re74`, `re75`, `re78`.
- Q direction 1: Estimate the experimental training effect with uncertainty.
- Q direction 2: Replace experimental controls with CPS controls; compare naive estimates with covariate adjustment or propensity-score matching/stratification against the experimental benchmark.
- Counterfactual direction: For whom might training change earnings? State the assumptions behind subgroup claims and where unmeasured confounding is most plausible.
- Report which adjustments move toward the experimental benchmark, which do not, and why.

## Selection record

- Selected option and date: **TODO**.
- Why the team selected it: **TODO**.
- Two or three final questions: complete [QUESTIONS.md](../QUESTIONS.md).
- Main feasibility concern and how we will check it: **TODO**.
