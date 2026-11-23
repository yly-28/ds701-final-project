# Yelp research questions

Dataset: **Yelp reviews**.

## Q1 - causal question (answered by Wilson)

Would increasing review length increase the probability of receiving at least one useful vote, or can the observed relationship be explained by differences between reviewers, businesses, and publication times?

- **Treatment/exposure (L):** continuous review word count.
- **Outcome (Y):** 1 if at least one useful vote is recorded, otherwise 0; measured at the dataset snapshot.
- **Planned adjustment:** publication year (P), to account for publication-cohort differences and possible accumulated voting opportunities; business ID (B), to account for business-level differences. Unobserved reviewer/experience factors (U) remain a limitation to causal interpretation.

**Assumed causal diagram:**

```mermaid
flowchart LR
    B["Business context: business ID proxy"] --> L["Review word count"]
    P["Publication year"] --> L
    U["Unobserved reviewer/experience factors"] -.-> L
    L --> Y["At least one recorded useful vote"]
    B --> Y
    P --> Y
    U -.-> Y
```

The L-to-Y arrow is hypothesized; dashed arrows represent unobserved common causes.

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
    H["Review age"] --> L
    P --> I["Has >= 1 vote (conditioned on)"]
    H --> I
    J["Business"] --> P
    J --> L
    K["Experience"] --> B
    K --> P
    H --> Q["Exposure time"]
    Q --> I
    F --> G
    F --> B
```

- Variables to adjust for, and why: Review length. Some of my analysis indicates a possible relationship between review length and tone, so any relationship tone has with voteshare could be affected by the length of the review.
- Method and assumptions: TODO.
- What we can and cannot conclude: TODO.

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
