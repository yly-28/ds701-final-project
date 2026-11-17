# Repository setup validation

Checks completed during setup on Nov 16, 2026, using the local Python 3.12 environment installed from `requirements.txt`.

| Check | Result |
| --- | --- |
| Notebook format and Python cell syntax | Passed for the 19-cell starter notebook |
| Shared Python source syntax | Passed |
| Fresh-kernel execution | Passed in scaffold mode (`DATASET = None`), using the documented nbconvert command and temporary Jupyter/IPython configuration directories |
| Yelp live download and load | 10,000 rows, 8 columns |
| MovieLens live download and load | Ratings: 100,000 x 4; users: 943 x 5; movies: 1,682 x 24 |
| Political blogs live download and load | 1,490 nodes, 19,015 edges; directed graph retained |
| NSW live download and load | Treated: 185 x 10; experimental controls: 260 x 10; CPS: 15,992 x 10; PSID: 2,490 x 10 |
| Ignore rules | Local data, environments, secrets-file patterns, and execution copies ignored; required notebooks/PDFs and authored figures/tables permitted |
| Local Markdown links | All file targets existed |

Loader checks used temporary caches outside the repository and did not select a project dataset. The execution copy is ignored by Git. The committed starter notebook has clear outputs and no completed analyses. Execution was checked on the setup Mac; the resolved requirements include platform markers for teammates on other systems.

These checks establish a usable starting point. They do not establish checkpoint readiness, completed investigations, final report quality, causal identification, or coursework submission. Repeat the fresh-kernel check with the actual selected dataset and finished analyses before submitting.
