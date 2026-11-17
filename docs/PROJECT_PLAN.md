# Project plan and submission checklist

Dates are from the assignment; roles and internal scheduling should be agreed by the team. A ticked item must reflect completed work, not the existence of a template.

## Before checkpoint: Nov 19 or Nov 23, 2026

- [ ] All three members can access this private repository.
- [ ] Course staff `trgardos` and `Farid-Karimli` have been invited.
- [ ] Confirm our oral appointment in `TEAM.md`.
- [ ] Select one allowed dataset and record the decision.
- [ ] Set `DATASET` and run the actual loading cell; inspect schema, units, missingness, and sampling context.
- [ ] Complete `QUESTIONS.md` with 2-3 specific questions.
- [ ] Complete the causal/counterfactual question's actual diagram, treatment, outcome, and adjustment plan.
- [ ] Push the written check **before our oral appointment**.
- [ ] Rehearse a 5-minute overview and individual explanations of the design and first pass.

The written check is feedback only. Checkpoint individual comprehension is worth **10%**.

## Investigation phase: after checkpoint through Nov 30 target

- [ ] Turn staff feedback into specific revisions.
- [ ] Establish the relevant baseline and evaluation for each question.
- [ ] Run the planned analysis and record modeling choices with diagnostics.
- [ ] Check uncertainty, robustness, leakage, and relevant failure cases.
- [ ] Record unsuccessful attempts and reasons in `docs/DECISIONS.md`.
- [ ] Update contribution records with evidence of each member's actual work.
- [ ] Draft the report using `reports/report_template.md`.
- [ ] Cross-check every report number and figure against notebook outputs.
- [ ] Draft explicit claims and causal limitations.

## Final repository: due Wed Dec 2, 11:59 pm

- [ ] Repository remains private; verify staff access after invitation acceptance.
- [ ] Main notebook actually loads the chosen dataset and runs top to bottom on a fresh kernel.
- [ ] Seeds are fixed for every stochastic operation; paths and setup work on another member's machine.
- [ ] Notebook answers all 2-3 questions with justified methods, evidence, and limitations.
- [ ] Save final notebook and any small authored figures/tables in the repository.
- [ ] Complete each member's section of `CONTRIBUTIONS.md` accurately.
- [ ] Save the report as `reports/final_report.pdf` (our convention).
- [ ] Main report is at most 3 pages including figures; references are excluded from that limit.
- [ ] Report uses question -> approach and why -> evidence -> limitations, with a causal-claims paragraph.
- [ ] Record source provenance in `data/SOURCES.md`.
- [ ] Push all required files and check them on GitHub.

## Gradescope: same final deadline

- [ ] Submit the **report PDF**.
- [ ] Submit the **repository link** with it.
- [ ] Check submission status and group membership using the course's Gradescope instructions.

Pushing to GitHub alone does not complete the required Gradescope submission. The team must complete the submission; repository setup does not submit coursework.

## Final oral: Dec 3 or Dec 4

- [ ] Confirm appointment and prepare the 5-minute summary.
- [ ] Each member can explain their own work, the core method, and all headline claims.
- [ ] Practice changes to assumptions, data, evaluation, and modeling choices using `docs/ORAL_PREP.md`.

Final individual comprehension is worth **20%**. The suggested Nov 30 completion target leaves time before quiz 3 on Dec 2.

## Ownership agreed by the team

| Work item | Lead | Reviewer | Internal target |
| --- | --- | --- | --- |
| Data choice and loading | TODO | TODO | Before checkpoint |
| Q1 design and analysis | TODO | TODO | TODO |
| Causal/counterfactual design and analysis | TODO | TODO | TODO |
| Optional Q3 | TODO | TODO | TODO |
| Notebook integration and reproducibility | TODO | TODO | Nov 30 target |
| Report and evidence cross-check | TODO | TODO | Nov 30 target |
| Gradescope submission check | TODO | TODO | Before Dec 2, 11:59 pm |
