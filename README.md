# DS701 Final Team Project - Fall 2026

Private working repository for our DS701 final project.

**Status: project scaffold. The dataset, research questions, analyses, and final report are still to be completed by the team.** The notebook runs in scaffold mode until a dataset is selected; that is a setup check, not a completed investigation.

Team: [@yly-28](https://github.com/yly-28), [@Johannes2755](https://github.com/Johannes2755), and [@xiding-code](https://github.com/xiding-code). See [TEAM.md](TEAM.md) for access and member details.

## Start here

1. Read the [original assignment](final-project.pdf) and the [detailed Chinese requirements summary](docs/PROJECT_REQUIREMENTS.zh-CN.md).
2. Compare the four allowed datasets in [DATASETS.md](docs/DATASETS.md), then choose **one** together.
3. Fill in [QUESTIONS.md](QUESTIONS.md): **2-3 concrete questions**, including **at least one causal or counterfactual question** with an assumed diagram, treatment, outcome, and adjustment plan.
4. Open [notebooks/final_project.ipynb](notebooks/final_project.ipynb), set `DATASET` to the chosen option, and run the loading cells.
5. Follow the [project plan and submission checklist](docs/PROJECT_PLAN.md). Keep [CONTRIBUTIONS.md](CONTRIBUTIONS.md) current as actual work is completed.

## Required dates and deliverables

| Milestone | Date | What must be ready |
| --- | --- | --- |
| Written check | Before our scheduled oral on **Thu Nov 19 or Mon Nov 23, 2026** | Push `QUESTIONS.md`, including the causal design |
| Checkpoint oral | **Nov 19 or Nov 23**, by section schedule | 15 or 20 minutes; start with a 5-minute summary; individual score **10%** |
| Recommended completion | **Mon Nov 30** | Aim to finish before quiz-3 day |
| Final submission | **Wed Dec 2, 11:59 pm** | Push notebook, PDF report, and contributions; submit **PDF + repository link on Gradescope** |
| Final oral | **Thu Dec 3 or Fri Dec 4**, by appointment | 15 or 20 minutes; 5-minute summary, then individual questions; individual score **20%** |

The report is **at most 3 pages**, including figures; references do not count. Organize it per question: **question -> approach and why -> evidence -> limitations**, including an explicit causal-claims paragraph. The repository must remain **private**, with `trgardos` and `Farid-Karimli` invited as collaborators.

The team component is **70%**, based on technique appropriateness, justification quality, and result integrity; individual oral comprehension contributes **30%**. AI assistance is allowed, but every member must understand and justify AI-assisted work. The assignment's last timeline contains weekday typos; this repository follows its opening table and Deliverables section.

## Local setup

Use Python **3.12** and a virtual environment. Run these commands from the repository root:

```bash
git clone https://github.com/yly-28/ds701-final-project.git
cd ds701-final-project
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter lab
```

On Windows, activate with `.venv\Scripts\Activate.ps1`. If `python3.12` is not the executable name on your system, use the local command for Python 3.12. You must accept the repository invitation before cloning this private repository, and GitHub must be authenticated in your Git client.

`requirements.in` lists the direct dependencies; `requirements.txt` pins the resolved environment with platform markers for shared use. Agree on dependency changes and regenerate the lock file with `uv pip compile --universal requirements.in --python-version 3.12 --output-file requirements.txt`.

## Reproduce the notebook

In `notebooks/final_project.ipynb`, choose exactly one dataset key:

```python
DATASET = "yelp"       # or "movielens", "polblogs", "nsw"
```

`src/data.py` downloads from the assignment's URLs, reads cached files on subsequent runs, and writes a local SHA-256 provenance manifest. Network access is needed on the first load. The notebook fixes seed **701**; pass `random_state=SEED` to stochastic estimators and splitters you add.

Before each checkpoint and the final submission, restart the kernel and run all cells. A command-line check is:

```bash
mkdir -p results/executed
python -m jupyter nbconvert --to notebook --execute notebooks/final_project.ipynb \
  --output final_project.executed.ipynb --output-dir results/executed \
  --ExecutePreprocessor.timeout=600
```

Review the executed copy, then save the reviewed final notebook at `notebooks/final_project.ipynb`. Downloaded data, virtual environments, and execution copies are ignored by Git. **Notebooks, the final report PDF, authored figures, and project documentation are tracked.**

## Repository structure

```text
final-project.pdf                 Original assignment (unchanged)
README.md                        Setup, deadlines, and navigation
QUESTIONS.md                     Required checkpoint document (template)
CONTRIBUTIONS.md                 Required per-member work record (template)
TEAM.md                          Team, access, and scheduling details
requirements.in / requirements.txt
data/                            Data instructions and source bookkeeping
docs/                            Requirements, dataset menu, plan, oral preparation
notebooks/final_project.ipynb     Main notebook (starter)
src/data.py                      Data loaders for all four allowed choices
reports/                         Report outline; add final_report.pdf here later
results/                         Authored figures and result tables
.github/                         Task and pull-request templates
```

## Collaboration

Use short task branches and pull requests; see [CONTRIBUTING.md](CONTRIBUTING.md). Record actual decisions and unsuccessful approaches in [DECISIONS.md](docs/DECISIONS.md). The templates and suggested workflow are team conveniences; the assignment's mandatory requirements are identified in the requirements summary and checklist.

Repository setup and live-source loading checks are recorded in [SETUP_VALIDATION.md](docs/SETUP_VALIDATION.md).
