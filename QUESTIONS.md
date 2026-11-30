# Yelp research questions

Dataset: **Yelp reviews**.

## Q1 - causal question (answered by Wilson)

Would increasing review length increase the probability of receiving at least one useful vote, or can the observed relationship be explained by differences between reviewers, businesses, and publication times?

- **Treatment/exposure (L):** continuous review word count.
- **Outcome (Y):** 1 if at least one useful vote is recorded, otherwise 0; measured at the dataset snapshot.
- **Base adjustment:** publication year (P), to account for publication-cohort differences and possible accumulated voting opportunities; business ID (B), to account for business-level differences.
- **User analysis:** use repeated `user_id` records to condition out stable additive reviewer differences (R) in a separate conditional logistic model. The conditional likelihood receives slope information only from users with both observed outcomes; its contributing sample and fixed business-intercept penalty are documented in Sections 11-14 of `final_project_Yanlun.ipynb`. The data contain no measured reputation, followers, or elite status. Business/user cluster intervals address dependence and do not constitute reviewer-confounder adjustment.
- **Remaining confounding:** review-specific experience factors (E), time-varying reviewer characteristics, and departures from the common-slope/additive-intercept model remain unresolved. The original combined reviewer/experience node is split below to state exactly which component a user intercept can address. This refinement does not make the causal effect identified.

**Assumed causal diagram:**

```mermaid
flowchart LR
    B["Business context: business ID proxy"] --> L["Review word count"]
    P["Publication year"] --> L
    R["Stable reviewer traits: unmeasured, grouped by user_id"] -.-> L
    E["Unobserved review-specific experience factors"] -.-> L
    L --> Y["At least one recorded useful vote"]
    B --> Y
    P --> Y
    R -.-> Y
    E -.-> Y
```

The L-to-Y arrow is hypothesized; dashed arrows represent unobserved common causes. User conditioning can address stable additive R under the working model, while the path `L <- E -> Y` remains open. Increasing length also requires a specified writing intervention; the snapshot outcome has no known common follow-up duration.

## Q2 - causal question (answered by John)

- Question: What exactly makes a review **cool** as compared to *funny* or *useful?* Among reviews with at least one vote, would the review’s cool share be lower if its text were written in a more negative tone, holding its star rating fixed?
- Treatment: TEXT TONE
- Outcome: COOL VOTESHARE (Cool votes divided by total votes, for all reviews with at least one vote.)
- Assumed causal diagram:

```mermaid
flowchart LR
    B["Star Rating"] --> L["Cool Share"]
    P["Tone"] --> L
    F["Reviewer (partly observed)"] --> P
    F --> L
    P --> G["Review Length"]
    G --> L
    H["Review date (era)"] --> L
    P --> I["Has >= 1 vote (conditioned on)"]
    H --> I
    J["Business"] --> P
    J --> L
    K["Experience"] --> B
    K --> P
    F --> G
    F --> B
    Q["Time Since First Review"] --> P
    Q --> L
    Q --> I
```

Backdoor paths to Cool Share:
 - Tone ← Business → Cool Share
 - Tone ← Experience → Star Rating → Cool Share
 - Tone ← Experience → Star Rating ← Reviewer → Cool Share
 - Tone ← Reviewer → Cool Share
 - Tone ← Reviewer → Review Length → Cool Share
 - Tone ← Reviewer → Star Rating → Cool Share
 - Tone ← Experience → Star Rating ← Reviewer → Review Length → Cool Share

 - Adjust for: Star Rating (blocks 2 backdoor paths to cool share), Business, Review date (selection path), Reviewer as far as can be observed (paths 3, 4, 5 and 7, partly)
 - Conditioned on by design: Has ≥1 vote
 - Don’t adjust for: Review Length (mediator)
 - Can’t adjust for: Experience (unobserved; only path 2 is covered by Star Rating)
 - Remaining bias: reviewer confounding, which stays partly open

## Q3 -- answered by George

Q3

* Question: How well does review text predict the star rating (low 1-2,
  mid 3, high 4-5), and which words carry the signal?

* Method and why: TF-IDF with class-weighted logistic regression against a
  majority-class baseline; we keep stop words and add bigrams because
  negations ("not", "never") flip meaning, and drop words seen in fewer
  than 3 reviews.

* Evaluation, evidence, and limitations: Macro-F1 with 5-fold
  cross-validation grouped by business, plus a train-on-2005-2013,
  test-on-2014-2015 check because ratings drift. Mid (3-star) reviews mix
  praise and complaints, so we expect them to be the hardest class.
