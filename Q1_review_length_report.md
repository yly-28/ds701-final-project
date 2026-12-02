# Q1. Review length and useful votes on Yelp

If a reviewer expanded a 50-word account of a visit to 150 words, would it be more likely to receive at least one useful vote? In the 10,000-review Yelp snapshot, 23.32% of reviews in the shortest quarter (1–49 words) received a useful vote, compared with 62.22% in the longest quarter (165–942 words). We asked how much of this pattern persisted after accounting for when the review appeared, which business it described, and who wrote it.

## Comparing observed reviews

We first compared reviews near 50 words (40–60) and 150 words (140–160). Older reviews may have had more time to collect votes. Among 1,944 reviews from 2008–2015, giving both groups the same mix of publication years reduced the gap from 21.39 to 19.29 percentage points. In a separate check on 1,761 reviews, adding days since each business’s first sampled review changed the year-adjusted gap by only 0.03 points. This proxy measures how long the business appears in the sample.

We then required both length ranges to occur at the same business in the same year. Among the resulting 872 reviews from 120 businesses, the useful-vote rates were 25.29% for short reviews and 49.06% for long reviews after weighting both groups to the same business and year mix. This **23.77-point gap** describes reviews in the two observed ranges.

## Estimating the gap at exactly 50 and 150 words

We fit logistic regressions to all 7,551 reviews from the 186 businesses with both length ranges during 2008–2015. Model 1 used log-transformed word count. Model 2 added a separate baseline for each publication year, and Model 3 added one for each business. Firth’s correction allowed us to retain three businesses where no sampled review received a useful vote.

We predicted at exactly 50 and 150 words in each of the 217 business–year combinations represented by the 872 reviews, using the same weights at both lengths. The estimated gap was 19.27 points with length alone and 17.30 after adding year. With business also included, the predictions were **28.71% at 50 words and 45.79% at 150 words**, a **17.08-point gap** (approximate 95% confidence interval, 15.35 to 18.81 points). The interval allows for correlation among reviews by the same author or about the same business.

```mermaid
---
config:
  xyChart:
    width: 650
    height: 220
---
xychart-beta
    x-axis "Review length (words)" [50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]
    y-axis "Probability of a useful vote (%)" 20 --> 50
    line [28.71, 31.29, 33.56, 35.60, 37.44, 39.12, 40.66, 42.08, 43.41, 44.64, 45.79]
    line [27.56, 29.76, 31.83, 33.79, 35.66, 37.44, 39.14, 40.77, 42.34, 43.85, 45.30]
```

**Figure 1.** The upper curve shows the main model. The lower curve allows the relationship with length to bend more freely and gives a 17.73-point gap. Refitting the main model across all 524 businesses gave a 17.51-point gap for the same reference population.

## Comparing reviews by the same author

Most reviewers (75.1%) appeared only once. For a within-author comparison, we used 2,488 reviews by 523 authors who had reviews both with and without a useful vote. Repeating Model 3 on this subset (Model 4) changed the 150-versus-50-word odds ratio from 2.29 to 1.77 through the sample change alone. Models 5 and 6 used the same reviews and pulled estimates for sparsely reviewed businesses toward a common baseline. Pooling authors gave an odds ratio of 1.83 (Model 5). Comparing each author’s reviews with one another gave **1.88 times the odds** at 150 words (Model 6, 95% interval 1.52 to 2.33). The association persisted after accounting for stable author differences.

## Limitations

Only 48 of the 523 authors wrote in both length ranges. An eventful visit may produce both a longer review and details that readers value, and the snapshot records neither views nor vote dates. Whether adding words itself earns a useful vote remains open. A direct test would randomly show readers short or long versions of the same account with equal exposure and time to vote.
