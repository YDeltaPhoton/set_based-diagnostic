"""Fair UC1 decision benchmark for positive-literal AIDA generators.

Place in experiments/; run from the project root:
    PYTHONHASHSEED=0 python -m experiments.direct_evaluation_benchmark

All methods answer the same Boolean question:
Does the patient's known evidence contain a sufficient diagnostic witness?
This is NOT complete-profile compatibility (which returns candidate rows).
Original negative-named tokens remain positive literals, as in v0.3.
"""
import argparse
import csv
import gc
import os
import platform
import random
import statistics
import time
import tracemalloc
from pathlib import Path

import numpy as np

from Python.Baseline.generator_reference import domain, generate_matrix
from Python.Generators.combine_generators import AllOf, generate_manifestations
from Python.Generators.generator_parser import parse_generator, read_generators
from Python.Generators.models import Manifestation
from Python.Recommender.diagnosis import diagnosis_match


def rule_from(raw):
    return AllOf(tuple(parse_generator(g) for g in raw))


def build_matrix(raw, limit):
    columns, rows = generate_matrix(raw, limit=limit)
    return tuple(columns), rows.astype(bool, copy=False)


def matrix_match(state, patient):
    columns, rows = state
    # Positive witness subset P, not P subset complete profile.
    # This reference supports positive literals only.
    if not len(rows):
        return False
    known = np.array([s in patient.present for s in columns], dtype=bool)
    return bool(np.any(np.all(~rows | known, axis=1)))


def build_sets(raw):
    return generate_manifestations(rule_from(raw))


def make_queries(columns, witness, count, seed):
    rng = random.Random(seed)
    universe = set(columns)
    witness = set(witness)
    other = sorted(universe - witness)
    qs = [
        Manifestation([]),
        Manifestation(columns),
        Manifestation([], columns),
        Manifestation(witness, other),
    ]
    while len(qs) < count:
        if len(qs) % 2 == 0:
            # Satisfying witness plus optional additional positive evidence.
            p = witness | {s for s in other if rng.random() < 0.4}
            a = {s for s in sorted(universe - p) if rng.random() < 0.5}
        else:
            # Mixed evidence; may or may not satisfy the rule.
            states = [rng.randrange(3) for _ in columns]
            p = {s for s, v in zip(columns, states) if v == 1}
            a = {s for s, v in zip(columns, states) if v == 2}
        qs.append(Manifestation(p, a))
    rng.shuffle(qs)
    return qs


def median_build(builder, repeats):
    times = []
    for _ in range(repeats):
        gc.collect()
        start = time.perf_counter_ns()
        state = builder()
        times.append((time.perf_counter_ns() - start) / 1e6)
        del state
    return statistics.median(times)


def median_query(batch, repeats):
    batch()  # warm-up, excluded
    times = []
    for _ in range(repeats):
        start = time.perf_counter_ns()
        batch()
        times.append((time.perf_counter_ns() - start) / 1e6)
    return statistics.median(times)


def peak_bytes(fn):
    gc.collect()
    tracemalloc.start()
    try:
        result = fn()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def benchmark(case, raw, args):
    builders = {
        "matrix": lambda: build_matrix(raw, args.max_domain),
        "explicit_set": lambda: build_sets(raw),
        "direct_set": lambda: rule_from(raw),
    }
    evaluators = {
        "matrix": matrix_match,
        "explicit_set": diagnosis_match,
        "direct_set": lambda rule, patient: rule.satisfied(patient),
    }

    # Correctness checks are outside benchmark timings.
    states = {name: builder() for name, builder in builders.items()}
    columns, matrix = states["matrix"]
    profiles = states["explicit_set"]
    if not profiles or any(p.absent for p in profiles):
        raise ValueError(f"{case}: requires nonempty positive-literal witnesses")
    matrix_profiles = {
        frozenset(s for s, v in zip(columns, row) if v) for row in matrix
    }
    if matrix_profiles != {p.present for p in profiles}:
        raise AssertionError(f"{case}: generated profiles differ")
    witness = min(matrix_profiles, key=lambda p: (len(p), tuple(sorted(p))))
    queries = make_queries(columns, witness, args.queries, args.seed)
    profile_count = len(profiles)
    outputs = {
        name: tuple(bool(evaluators[name](state, q)) for q in queries)
        for name, state in states.items()
    }
    expected = outputs["matrix"]
    if not all(values == expected for values in outputs.values()):
        raise AssertionError(f"{case}: UC1 decisions differ")
    if not any(expected) or all(expected):
        raise AssertionError(f"{case}: both true and false decisions required")

    # Release verification states before measuring each method.
    del matrix, profiles, matrix_profiles, states
    gc.collect()

    for name, builder in builders.items():
        evaluate = evaluators[name]
        build_ms = median_build(builder, args.build_repeats)
        build_peak = peak_bytes(builder)
        state = builder()

        def batch():
            return tuple(bool(evaluate(state, q)) for q in queries)

        query_ms = median_query(batch, args.query_repeats)
        query_peak = peak_bytes(batch)  # additional allocations, state excluded
        del batch, state
        gc.collect()

        def end_to_end():
            prepared = builder()
            return tuple(bool(evaluate(prepared, q)) for q in queries)

        total_peak = peak_bytes(end_to_end)
        yield {
            "case": case,
            "method": name,
            "symptoms": len(columns),
            "reference_profiles": profile_count,
            "materialized_profiles": 0 if name == "direct_set" else profile_count,
            "queries": len(queries),
            "true_decisions": sum(expected),
            "false_decisions": len(queries) - sum(expected),
            "mismatches": 0,
            "build_median_ms": build_ms,
            "query_batch_median_ms": query_ms,
            "query_mean_us": query_ms * 1000 / len(queries),
            "build_peak_bytes": build_peak,
            "query_extra_peak_bytes": query_peak,
            "build_and_query_peak_bytes": total_peak,
            "build_repeats": args.build_repeats,
            "query_repeats": args.query_repeats,
            "seed": args.seed,
            "python_hash_seed": os.environ.get("PYTHONHASHSEED", "unset"),
            "python_version": platform.python_version(),
            "numpy_version": np.__version__,
            "platform": platform.platform(),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=[8, 12, 16])
    parser.add_argument("--max-domain", type=int, default=16,
                        choices=range(3, 19), metavar="3..18")
    parser.add_argument("--queries", type=int, default=40)
    parser.add_argument("--build-repeats", type=int, default=3)
    parser.add_argument("--query-repeats", type=int, default=5)
    parser.add_argument("--seed", type=int, default=235)
    parser.add_argument("--synthetic-only", action="store_true")
    parser.add_argument("--output", type=Path,
                        default=Path("results/direct_evaluation_benchmark.csv"))
    args = parser.parse_args()
    if args.queries < 4 or min(args.build_repeats, args.query_repeats) < 1:
        parser.error("Use at least four queries and one repeat.")
    if any(n < 3 or n > args.max_domain for n in args.sizes):
        parser.error("All synthetic sizes must be between 3 and --max-domain.")

    cases = [(f"k_of_n_{n}", [[set(map(str, range(n))), n // 2]])
             for n in args.sizes]
    if not args.synthetic_only:
        for path in sorted(Path("data/generators").glob("generator_*.txt")):
            raw = read_generators(path)
            if len(domain(raw)) > args.max_domain:
                print(f"SKIPPED {path.stem}: domain exceeds {args.max_domain}")
                continue
            cases.append((path.stem, raw))

    results = []
    for name, raw in cases:
        for row in benchmark(name, raw, args):
            results.append(row)
            print(f"{name:42} {row['method']:14} "
                  f"build={row['build_median_ms']:9.3f} ms  "
                  f"query={row['query_mean_us']:9.3f} us  "
                  f"peak={row['build_and_query_peak_bytes']} B  "
                  f"mismatches={row['mismatches']}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved {len(results)} rows to {args.output}")


if __name__ == "__main__":
    main()
