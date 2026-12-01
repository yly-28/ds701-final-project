Yelp Reviews Final Project Report 

AUTHORS: John Bestavros, Xincheng Ding (George), Yanlun Li (Wilson)

Link to private GitHub repository: https://github.com/yly-28/ds701-final-project

**Project Description**: The three of us worked together to analyze the Yelp Reviews dataset, a corpus of 10,000 business reviews published on the Yelp website between the years of 2005 and 2015. The data centered around review text, users that gave reviews, the business under review, the number of votes the review got, as well what type of votes the review got. As we explored these features further, we devised three questions (one predictive, two causal) to see how these features related to one another, and whether or not new relationships could be established for Yelp reviews.

**QUESTION 1:** Would increasing review length increase the probability of receiving at least one useful vote, or can the observed relationship be explained by differences between reviewers, businesses, and publication times? (Question was answered by Yanlun (Wilson))
# Q1. Review Length and Useful Votes on Yelp

## 1. Research Question and Exploratory Analysis

Would expanding a 50-word Yelp review to 150 words increase its likelihood of receiving a useful vote? This analysis investigates whether the relationship between review length and useful votes persists after accounting for differences across publication years, businesses, and reviewers.

Our dataset contains 10,000 reviews from 5,679 reviewers across 524 businesses, with 42.39% receiving at least one useful vote. Exploratory analysis reveals a strong positive relationship: the useful-vote rate increases from 23.32% in the shortest review quartile to 62.22% in the longest. However, these observed differences may reflect factors other than review length, motivating further statistical analysis.

## 2. Methodology

To improve comparability, we progressively account for three potential confounding factors:

- **Publication year:** Earlier reviews may have had more time to accumulate votes.
- **Business differences:** Businesses may differ in popularity, customer engagement, and review visibility.
- **Reviewer differences:** Individual writing styles, reputation, and audience engagement may influence both review length and useful votes.

The main modeling sample includes 7,551 reviews from 186 businesses with both short (40–60 words) and long (140–160 words) reviews during 2008–2015.

We transform review length using `log(1 + word_count)` to capture diminishing marginal changes on the log-odds scale. We employ **Firth logistic regression** with business and year fixed effects to address separation caused by businesses where no sampled review received a useful vote, allowing these businesses to remain in the analysis.

Predicted probabilities at 50 and 150 words are standardized over the same distribution of business-year profiles to ensure a comparable evaluation. Confidence intervals account for clustering by business and reviewer.

## 3. Model Comparison and Main Results

We construct six models to progressively account for publication year, business differences, sample composition, and reviewer-specific characteristics.

| Model | Reviews | Odds Ratio | 95% CI |
|---|---:|---:|---:|
| M1. Length | 7,551 | 2.235 | [2.05, 2.44] |
| M2. Length + Year | 7,551 | 2.213 | [2.03, 2.41] |
| M3. Length + Year + Business | 7,551 | 2.286 | [2.10, 2.48] |
| M4. Matched: Year + Business | 2,488 | 1.768 | [1.58, 1.98] |
| M5. Matched: Pooled Business Penalty | 2,488 | 1.830 | [1.62, 2.06] |
| M6. Matched: User Conditional | 2,488 | 1.883 | [1.52, 2.33] |

Models 1–3 progressively introduce year and business fixed effects while maintaining the same sample. Model 4 repeats Model 3 on a restricted sample of 523 reviewers with both voting outcomes. Models 5 and 6 apply the same business penalty, with Model 6 additionally conditioning out reviewer-specific intercepts.

The odds ratios remain significantly above one across all six models. In particular, the similar estimates from Models 5 and 6 (1.830 vs. 1.883) suggest that stable reviewer characteristics do not explain the observed positive association.

To provide a more interpretable measure, we calculate standardized predicted probabilities at 50 and 150 words using the first three models.

| Model | 50 Words | 150 Words | Difference |
|---|---:|---:|---:|
| M1 | 32.07% | 51.34% | +19.27 pp |
| M2 | 29.65% | 46.95% | +17.30 pp |
| M3 | 28.71% | 45.79% | +17.08 pp |

Our main model (M3) estimates that the probability of receiving at least one useful vote increases from **28.71% to 45.79%**, a difference of **17.08 percentage points** (95% CI: 15.35–18.81).

The conditional model (M6) provides complementary evidence through odds ratios rather than absolute predicted probabilities because reviewer-specific intercepts are conditioned out.

## 4. Robustness Checks

We conduct several additional analyses to evaluate the stability of the main findings:

- **Reviewer fixed effects:** Conditional logistic regression on 2,488 reviews from 523 reviewers produces an odds ratio of 1.88 (95% CI: 1.52–2.33), compared with 1.83 in the corresponding pooled model. The association therefore persists when comparing reviews written by the same author.
- **Model specification:** A flexible spline model produces a probability difference of 17.73 percentage points, indicating that the main finding is not dependent on the log-transformed functional form.
- **Sample selection:** Including all businesses within eligible publication years produces a similar difference of 17.51 percentage points.
- **Business maturity:** Adding a proxy for business review history changes the year-adjusted probability difference by only 0.03 percentage points.

Together, these checks demonstrate that the positive association is robust across alternative model specifications, sample restrictions, and adjustment strategies.

## 5. Conclusion and Limitations

Longer Yelp reviews are consistently associated with a higher probability of receiving useful votes, even after accounting for business, publication year, and stable reviewer characteristics.

However, the relationship should not be interpreted as causal.

**QUESTION 2:** What exactly makes a review cool as compared to funny or useful? Among reviews with at least one vote, would the review’s cool share be lower if its text were written in a more negative tone, holding its star rating fixed? (Question was answered by **John**)

Prior research links cool votes to more positive reviews, and useful and funny votes to more negative ones (Bakhshi et al., 2014). Raw cool counts mostly track how many people saw a review, so I used **cool share** = cool / (funny + useful + cool). Reviews with zero votes have no share and are excluded, since "not cool" and "never seen" look the same. This leaves 4,767 reviews, with a mean cool share of 20.7%. **Tone** is the log-odds of "positive." It comes from DistilBERT fine-tuned on SST-2, a binary positive/negative model. A 1–5 star sentiment model would largely repeat the rating; a binary score can vary among reviews with the same rating. The treatment is **tone relative to rating:** log-odds standardized within each star level, using all 10,000 reviews as the reference. One unit is one standard deviation (SD) more positive than a typical review with the same rating. In my causal diagram (see QUESTIONS.md), the reviewer's unobserved experience drives both tone and stars; business and reviewer affect tone, stars and cool share; and review age affects whether a review gets any vote. We adjust for:
• Star rating (one indicator per level), which blocks the paths through stars. Stars is also a collider (Experience → Stars ← Reviewer), so adjusting opens a path that only reviewer adjustment can close.
• Business, through a within-business comparison (business fixed effects). The data has only business_id, but this still absorbs every stable business trait.
• Business age, years since the business's first review in the sample. It changes within a business, so fixed effects miss it. Business age plus review age is constant within a business, so this also adjusts for review age, blocking the path opened by keeping only voted reviews.
• Reviewer, as far as the data allows: summaries of the reviewer's other reviews (count, usual rating, usual tone, usual cool share). Most reviewers wrote only one review, so this adjustment is partial.

We do not adjust for review length, a mediator (tone → length → cool share), so the estimate is a total effect. We estimate by using Least Squares, so the coefficient reads as percentage points of cool share per SD of tone. 95% intervals come from a cluster bootstrap over businesses (1,000 replicates, seed 701), since reviews of one business are not independent.

Under the assumptions of my causal diagram, the main model estimates a cool share 0.94 percentage points higher per SD of more positive tone (95% CI 0.27 to 1.65). A review 2 SD more negative than typical for its rating has an estimated 1.9 percentage point lower cool share (0.5 to 3.3), about 9% of the 20.7% average. The estimate is fairly stable across adjustments. Unadjusted, it is 0.67 and its interval includes 0; every adjusted estimate excludes 0. Star rating moved it most (+0.29, to 0.96): leaving out stars made tone's effect look smaller. Business (0.84) and business age (0.78) lowered it slightly, and reviewer summaries raised it to 0.94. Among repeat reviewers only, the main model gives 1.06 and a model with user and business fixed effects gives 1.10. The reviewer summaries appear to capture most reviewer confounding among repeat reviewers; for one-time reviewers this cannot be checked. Every robustness check agrees in direction and excludes 0: residualized treatment (0.91), at least 3 votes (0.82), without the top 10 cool-vote users (0.85), review-year indicators (0.88) and no truncated reviews (0.94). As a yes/no treatment, reviews more than 1 SD more negative than typical have a 2.4 point lower cool share (−4.54 to −0.35). Several lower bounds sit near 0 (0.09 for at least 3 votes), so the evidence is consistent but not strong. Bear in mind that this evidence is limited in its scope. A linear model on a share can predict values outside 0 to 1; I use it for an average effect, not predictions. Business age is measured from the first review in our 10,000-review sample, not the business's true first Yelp review. Bootstrap intervals reflect sampling noise only, not bias from confounders the model misses.

We can claim that, among voted reviews, a more negative tone than is typical for a review's rating goes with a modestly lower cool share, after adjusting for stars, business, time and, partly, the reviewer. We cannot claim that rewriting a review more negatively would lower its cool share. That would require our diagram to be right and its adjustments complete, and several gaps remain. The reviewer's actual experience is unobserved; stars stand in for it only partly, and adjusting for stars opens the path Tone ← Experience → Stars ← Reviewer → Cool share, which reviewer summaries close only partly. Reviewer traits and audience are only partly adjusted for, and barely at all for one-time reviewers. We analyze only reviews with at least one vote and never observe how many people saw a review. Tone is measured with error (a movie-review model, cut off at 512 tokens), which usually pulls estimates toward 0. The estimate also includes any effect working through review length. Finally, a 2005–2015 snapshot compares different reviews, never the same review rewritten.

**QUESTION 3:** Question: How well does review text predict the star rating (low 1-2, mid 3, high 4-5), and which words carry the signal? (Question was answered by Xincheng (George))
We group stars into low (1–2 stars), mid (3) and high (4–5) and ask how accurately the text alone predicts the class and which terms the model relies on. A 5-class model confirms the grouping: 39% of its errors fall between 4 and 5 stars (macro-F1 0.536). The notebook is `final_project_George.ipynb`.

**Approach and why.** Features are TF-IDF over unigrams and bigrams with min_df = 3 and stop words kept; the classifier is class-weighted multinomial logistic regression, chosen because it handles sparse text well and its coefficients answer the "which words" half of the question. Each pipeline choice came from the EDA and was then tested by ablation: the standard stop-word list removes "not", "no" and "never", which appear in 87% of low but 63% of high reviews, and negation phrases flip meaning (the weight of "good" on the low class is −4.25 while "not good" is +1.98). Classes are imbalanced (62.7% high), so macro-F1 is the primary metric. Cross-validation folds are grouped by business, because 123 terms such as dish, staff and venue names occur almost only at one business and a random split would let the model recognise businesses instead of reading sentiment; a temporal holdout (train 2005–2013, test 2014–2015) checks the rise in low ratings from 20% to 24%.

**Evidence.** The main model reaches macro-F1 0.697 against 0.257 for the majority baseline (table below). Removing stop words or bigrams costs the most (0.673 and 0.676); restricting the vocabulary to the 10,000 most frequent terms costs little (0.690). Neither a linear SVM (0.688) nor an MLP on the same features (0.666 with 640,192 weights, versus 210,549 for logistic regression) beats it, and both lose on the mid class. The temporal holdout scores 0.707, so rating drift does not hurt prediction. High-class weights are praise (great, amazing, delicious), low-class weights are complaints and negation (worst, terrible, not, rude), and mid-class weights are hedges (but, however, ok, decent, not bad).

| Model | Macro-F1 | Accuracy | F1 low / mid / high |
|---|---:|---:|---:|
| Majority class (baseline) | 0.257 | 0.627 | 0.00 / 0.00 / 0.77 |
| **TF-IDF (1,2) + logistic regression (main)** | **0.697** | **0.787** | **0.76 / 0.45 / 0.88** |
| – stop words removed | 0.673 | 0.766 | 0.74 / 0.42 / 0.86 |
| – unigrams only | 0.676 | 0.757 | 0.74 / 0.44 / 0.85 |
| – 10,000 most frequent features | 0.690 | 0.772 | 0.75 / 0.45 / 0.87 |
| Linear SVM | 0.688 | 0.799 | 0.77 / 0.41 / 0.89 |
| MLP, 64 units, 10,000 features | 0.666 | 0.791 | 0.75 / 0.36 / 0.88 |
| Main model, train 2005–13, test 2014–15 | 0.707 | 0.809 | 0.79 / 0.44 / 0.89 |

Grouped 5-fold cross-validation by business; last row is the temporal holdout.

**Limitations.** The mid class is the bottleneck (F1 0.45): of 1,571 three-star reviews, 576 are predicted high and 310 low, and the misclassified ones read as praise with one reservation, a weighing of pros and cons that bag-of-words features cannot represent beyond bigrams. Star labels are noisy, the 10,000 reviews cover Pittsburgh-area businesses only ("pittsburgh" itself is a high-class term), and the predictive terms are associations with a rating, not causes of it; this question is predictive and makes no causal claim.
