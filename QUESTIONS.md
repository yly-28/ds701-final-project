# Research questions and checkpoint causal design

**Status: TEMPLATE - complete this document before our Nov 19 or Nov 23 oral checkpoint.**

The assignment requires **2-3 concrete questions** about **one** menu dataset. At least one must be causal or counterfactual. The Q2 position below is a repository convention, not a course rule.

## Project and dataset

- Working title: **TODO**.
- Selected dataset (Yelp / MovieLens-100k / Political blogs / NSW): **TODO**.
- Why this dataset fits our questions: **TODO**.
- Observational unit, relevant time span, and population: **TODO**.
- Data source and loading instructions: **TODO**; update [data/SOURCES.md](data/SOURCES.md).
- Oral checkpoint appointment: **TODO**.

## Q1 - descriptive, predictive, or structural question

- **Concrete question:** TODO.
- **Outcome or quantity of interest:** TODO.
- **Proposed technique and why it fits:** TODO.
- **Baseline or meaningful comparison:** TODO.
- **Evaluation, split design, and leakage prevention:** TODO; explain if a split is not applicable.
- **Evidence we will produce:** TODO (specific plot, table, metric, or diagnostic).
- **Limitations and plausible failure modes:** TODO.

## Q2 - required causal or counterfactual question

- **Concrete question:** TODO; state the intervention or alternative world.
- **Treatment / intervention (T):** TODO; define its units, timing, and comparison.
- **Outcome (Y):** TODO; define its units and measurement time.
- **Population and target contrast:** TODO; name the estimand or graph intervention quantity.
- **Assumed causal diagram:** replace the illustrative diagram below with our actual variables and justified arrows.

```text
ILLUSTRATIVE ONLY - not the team's causal model

C -> T -> Y
C ------> Y

C = a pre-treatment common cause; T = treatment; Y = outcome.
```

- **Arrow-by-arrow rationale and timing:** TODO.
- **Planned adjustment set and why:** TODO; connect it to the diagram. If adjustment is not appropriate to the question, explain why and define the alternative analysis.
- **Variables we will not adjust for and why:** TODO; consider post-treatment variables, mediators, and colliders when relevant.
- **Unobserved variables, selection, and measurement limitations:** TODO.
- **Identification assumptions:** TODO; state which assumptions the data cannot verify.
- **Analysis plan and uncertainty / robustness checks:** TODO.
- **What this design could support:** TODO.
- **What it cannot support:** TODO; say precisely why causal identification may fail.
- **Additional data or study design that would strengthen the claim:** TODO.

For Political blogs, distinguish the effect of removing nodes on the observed graph from a claim about influence or real-world political behavior. For NSW, distinguish randomized comparisons from estimates using observational controls.

## Q3 - optional third question

Delete this section if we choose two questions.

- **Concrete question:** TODO.
- **Technique and justification:** TODO.
- **Comparison and evaluation:** TODO.
- **Evidence and limitations:** TODO.

## Written-check readiness

- [ ] One allowed dataset is selected and the loading cell works.
- [ ] There are exactly 2 or 3 concrete questions.
- [ ] At least one question is causal or counterfactual, with its diagram, treatment, outcome, and adjustment plan.
- [ ] Every member can explain the core design and its limitations.
- [ ] This completed file is pushed before our scheduled checkpoint.
