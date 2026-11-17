# Data storage and provenance

Use one dataset from the assignment. Set `DATASET` in the main notebook and call `load_dataset`; the loader creates `data/raw/<dataset>/` as needed.

- Raw downloads, intermediate data, and processed data are ignored by Git.
- The first load requires network access; subsequent loads reuse local files.
- Each cached dataset directory contains `manifest.json`, recording source URLs and SHA-256 hashes of downloaded files.
- Read the selected dataset's own documentation and terms; retain source acknowledgments in the report.
- Record the selected dataset and relevant retrieval details in [SOURCES.md](SOURCES.md). The cache manifest is local; copy the final manifest to a tracked documentation location if it is needed to identify the submitted data version.
- A successful download is not data validation. Inspect actual dimensions, schema, units, missing values, duplicates, and sampling context in the notebook.

The URLs and formats come from [the assignment](../final-project.pdf). The loader does not implement a dataset selection or any analytical conclusion.
