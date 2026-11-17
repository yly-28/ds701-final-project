# Team workflow

This workflow is a team convention; the course requirements are summarized in [docs/PROJECT_REQUIREMENTS.zh-CN.md](docs/PROJECT_REQUIREMENTS.zh-CN.md).

## Work in small branches

```bash
git switch main
git pull --ff-only
git switch -c analysis/short-task-name
# Make and review the change.
git add <specific-files>
git commit -m "Describe the completed change"
git push -u origin analysis/short-task-name
```

Open a pull request with the included template. Ask another member to review the question, evidence, and justification. Update `CONTRIBUTIONS.md` with work actually completed.

## Notebook collaboration

- Coordinate who is editing the main notebook; use separate exploratory notebooks for concurrent work.
- Move reusable data preparation or analysis functions into `src/`.
- Set seeds for stochastic estimators and document split units and timing.
- Before merging notebook changes, restart the kernel and run all cells; inspect the resulting outputs.
- Keep only relevant final outputs in the main notebook. Save small, authored figures and tables under `results/`.
- Record decisions, diagnostics, alternatives, and failed approaches in `docs/DECISIONS.md` as they happen.

## Data and environment

- Use the assignment's data sources through `src/data.py`; do not commit downloaded data or virtual environments.
- Record the selected source, retrieval details, and file hashes in `data/SOURCES.md` before submission.
- Commit the final PDF at `reports/final_report.pdf`; `.gitignore` deliberately permits PDFs and notebooks.
- Use relative paths and document all setup steps and dependency changes.
- Put credentials in local environment variables or local `.env` files; `.env` is ignored.

## Before submission

Use [docs/PROJECT_PLAN.md](docs/PROJECT_PLAN.md) to review every deliverable, then rehearse using [docs/ORAL_PREP.md](docs/ORAL_PREP.md). All members should be able to explain the core method and headline claims.
