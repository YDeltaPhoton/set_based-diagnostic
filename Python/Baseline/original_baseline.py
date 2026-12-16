"""Independent binary-row reference for complete-profile compatibility."""
import csv
import numpy as np

def read_matrix(path):
    with open(path, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        columns = tuple(c for c in reader.fieldnames if c != "name")
        rows = [[int(row[c]) for c in columns] for row in reader]
    matrix = np.asarray(rows, dtype=np.int64).reshape(len(rows), len(columns))
    if not np.isin(matrix, [0, 1]).all():
        raise ValueError("Expected binary symptom values")
    return columns, matrix

def filter_matrix(columns, matrix, present, absent):
    if set(present) & set(absent):
        raise ValueError("Conflicting observations")
    index = {c:i for i,c in enumerate(columns)}
    if set(present) - index.keys():
        return matrix[:0]
    p = [index[c] for c in present]
    a = [index[c] for c in absent if c in index]
    return matrix[(matrix[:,p] == 1).all(axis=1) & (matrix[:,a] == 0).all(axis=1)]

def matrix_mpcs(a, b, aggregation="mean"):
    if not len(a) or not len(b):
        raise ValueError("Empty profile family")
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    norms = np.linalg.norm(a, axis=1)[:,None] * np.linalg.norm(b, axis=1)[None,:]
    scores = np.divide(a @ b.T, norms, out=np.zeros_like(norms), where=norms!=0)
    scores[(np.linalg.norm(a,axis=1)==0)[:,None] & (np.linalg.norm(b,axis=1)==0)[None,:]] = 1
    reduce = {"mean": np.mean, "max": np.max, "min": np.min}[aggregation]
    return float(max(reduce(scores.max(axis=0)), reduce(scores.max(axis=1))))
