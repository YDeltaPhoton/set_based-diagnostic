# Set-Based Diagnostic Symptom Profiles — v0.2
Reconstructed research prototype, organized after AIDA-Path. Not a clinical diagnostic tool.

## Run
```bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m experiments.similarity_comparison
python -m experiments.performance_comparison
```
Generators implement G0–G4 and positive/negative evidence constraints. Recommender implements UC1 and compatible-profile frequencies, not complete UC2/UC3. Baseline uses two binary masks for UC1. Similarity uses Jaccard and maximum of directed best-match means (MPJS); Visualization uses heatmaps and Sammon stress minimization. Data are formal profiles, not patient records.

This is a reconstruction, not a byte-identical merge of the unavailable earlier archives. Explicit witness generation is not necessarily identical to the paper's weakly irredundant CSSC generation. Positive-feature projection is default; signed evidence is optional. MPJS=1 need not imply identical disorder families. Sammon is exploratory. Performance script is preliminary, using one fully positive query. No claim of reproducing previous test counts or benchmarks.
