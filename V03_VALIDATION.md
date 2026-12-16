# v0.3 validation and reproducibility

Run from the repository root with Python 3.10+:

    python -m pip install -r requirements.txt
    python -m pytest
    python -m experiments.original_equivalence
    python -m experiments.similarity_v03
    python -m experiments.sammon_comparison
    python -m experiments.fair_performance
    python -m experiments.resource_comparison

## Scope

All nine original generator definitions and nine corresponding CSV files are imported from YDeltaPhoton/AIDA-Path-test. Four CSVs ending in _sample.csv are samples, not exhaustive profile families. Negative-named tokens are preserved literally.

The independent binary generator reference is bounded by domain size. Real-generator tests exhaustively compare small domains and check a bounded prefix for larger domains; prefix checks do not prove equality. Streaming generation can contain duplicates and is exponential in the worst case.

Conditioning simplifies constraints under fixed observations, preserving satisfaction on residual observations. It is not a reproduction of the original cross-disorder generator simplifier. Conservative simplification does not preserve profile multiplicities.

CSV compatibility and direct satisfaction are distinct semantics. The cosine comparison uses unique positive profiles and a defined empty-vector convention. Jaccard is a different metric, not an equivalence target. Sammon uses the same bounded profile sample for both metrics but metric-dependent initialization.

Resource measurements report Python-tracked allocations and pickle sizes, not process RSS or original binary storage. Similarity timing uses a bounded common subset. No clinical validation is implied.

## Status

Scripts and tests require execution before results can be reported. Do not treat the presence of code as a passing test or a completed experiment.
