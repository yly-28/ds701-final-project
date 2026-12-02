# Contributions

Record each member's actual completed work, with links to the relevant Colab notebook, code, figures, or report sections. Initial repository setup used AI assistance; analysis contributions are still to be completed.

## @yly-28

- Name: Yanlun.
- Work completed: Analyzed how review length relates to receiving at least one useful vote on Yelp. Developed the Q1 causal diagram and evaluated time since a business's first sampled review as a proxy for its age.
- Fitted six models, including a within-reviewer comparison. Estimated the difference in useful-vote probability between 50 and 150 words for the same mix of businesses and publication years, with uncertainty intervals and sensitivity checks.
- Supporting files: [Q1 analysis notebook](final_project_Yanlun.ipynb) and [Q1 research question and causal diagram](QUESTIONS.md).

## @Johannes2755

- Name: John.
- Work completed: final_project_JohnB (early EDA around how a "cool" vote works, early cool share analysis, installation of BERT Module).
- causal_tone_cool (official runnable notebook that asks whether or not cool share declines with less positive reviews. Created an estimate of cool share based on tone change, then re-ran the estimate for four separate adjustments.)
- Supporting files: [Q2 Causal Diagram](QUESTIONS.md), tone_distilbert_sst2.csv. This was the csv that saved all of the tone scores the DistilBERT model gave for all 10,000 reviews in the dataset.

## @xiding-code

- Name: George (Xincheng Ding).
- Work completed: Q3, the predictive question (how well review text predicts the star class low / mid / high, and which words carry the signal). Audited and cleaned the data (duplicates, constant fields, URL normalisation), ran the EDA that fixed the text-pipeline choices (class balance and macro-F1, vocabulary size and min_df, negation and stop words, rating drift over time, business-specific vocabulary) and the evaluation design (5-fold cross-validation grouped by business plus a 2005-2013 / 2014-2015 temporal holdout).
- Built and evaluated the models: majority baseline, TF-IDF (unigrams + bigrams) with class-weighted logistic regression as the main model, ablations (stop words, n-grams, min_df, vocabulary size), linear SVM and an MLP, a 5-class model to justify the 3-class grouping, coefficient analysis of the signal words, and an error analysis of 3-star reviews. Wrote the Q3 section of the report.
- Supporting links / files: [Q3 notebook](final_project_George.ipynb) (runs top to bottom on a fresh kernel in about 3 minutes, seed 701), [Q3 section of Report.md](Report.md), [Q3 entry in QUESTIONS.md](QUESTIONS.md).
