"""Compare set filtering against independent binary filtering on supplied CSVs."""
from pathlib import Path
from Python.Baseline.original_baseline import read_matrix, filter_matrix
from Python.Generators.models import Manifestation
from Python.Recommender.compatibility import compatible_by_disorder

def run(root=Path("data")):
    for path in sorted(root.glob("*.csv")):
        columns, matrix = read_matrix(path)
        profiles = [frozenset(c for c,v in zip(columns,row) if v) for row in matrix]
        queries = [Manifestation([])] + [Manifestation([c]) for c in columns] + [Manifestation([], [c]) for c in columns]
        for patient in queries:
            expected = filter_matrix(columns,matrix,patient.present,patient.absent)
            expected = [frozenset(c for c,v in zip(columns,row) if v) for row in expected]
            actual = compatible_by_disorder({"D":profiles},patient).get("D",[])
            assert actual == expected, (path,patient)
        print(path.name, len(queries), "queries passed")

if __name__ == "__main__":
    run()
