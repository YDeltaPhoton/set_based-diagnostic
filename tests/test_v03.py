from pathlib import Path
import numpy as np
from Python.Generators.generator_parser import load_rules, parse_generator
from Python.Generators.lazy_profiles import iter_profiles
from Python.Generators.combine_generators import generate_manifestations
from Python.Generators.models import Manifestation
from Python.Generators.profile_storage import save_profiles, load_profiles
from Python.Recommender.compatibility import compatible_by_disorder
from Python.Baseline.original_baseline import filter_matrix, matrix_mpcs

def test_original_rules_parse():
    paths = list(Path("data/generators").glob("generator_*.txt"))
    assert len(paths) == 9
    for path in paths:
        load_rules(path)

def test_lazy_and_storage(tmp_path):
    rule = parse_generator([{"a","b"},1])
    rows = list(iter_profiles(rule))
    assert set(rows) == generate_manifestations(rule)
    path = tmp_path / "profiles.jsonl"
    save_profiles(path, rows)
    assert list(load_profiles(path)) == rows

def test_compatibility():
    profiles = [frozenset("a"),frozenset("ab"),frozenset("b")]
    patient = Manifestation("a","b")
    assert compatible_by_disorder({"D":profiles},patient) == {"D":[frozenset("a")]}
    rows = np.array([[1,0],[1,1],[0,1]])
    assert filter_matrix(("a","b"),rows,patient.present,patient.absent).tolist() == [[1,0]]

def test_matrix_cosine():
    assert np.isclose(matrix_mpcs([[1,1]],[[1,0]]), 2**-0.5)
