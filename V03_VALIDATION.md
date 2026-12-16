# v0.3 validation

Run from the repository root:

    python -m pip install -r requirements.txt
    python -m pytest
    python -m experiments.original_equivalence
    python -m experiments.similarity_v03
    python -m experiments.performance_v03

The nine original generator definitions are imported from YDeltaPhoton/AIDA-Path-test.
Negative-named original symptom tokens remain literal positive tokens.
Streaming generation may yield duplicates; it does not guarantee weak irredundancy.
The conservative simplifier preserves satisfaction, not profile multiplicities.
The CSV reference checks filtering, not equivalence of original generator expansion.
The performance script measures different workloads and Python-tracked allocations, not total process memory.
Large disorders require bounded enumeration or sampling; streaming does not remove exponential time.
No clinical validation is implied.
