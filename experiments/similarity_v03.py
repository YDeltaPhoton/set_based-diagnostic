"""Compare binary cosine, set cosine and Jaccard on identical CSV rows."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from Python.Baseline.original_baseline import read_matrix, matrix_mpcs
from Python.Baseline.mpcs import mpcs
from Python.Similarity.mpjs import mpjs

def run():
    data = {}
    for path in sorted(Path("data").glob("*.csv")):
        cols, rows = read_matrix(path)
        profiles = list(dict.fromkeys(frozenset(c for c,v in zip(cols,row) if v) for row in rows))
        data[path.stem] = profiles
    names = list(data)
    domain = sorted(set().union(*(p for rows in data.values() for p in rows)))
    matrices = {n: np.array([[int(c in p) for c in domain] for p in data[n]]) for n in names}
    scores = np.zeros((3,len(names),len(names)))
    for i,a in enumerate(names):
        for j,b in enumerate(names):
            scores[:,i,j] = matrix_mpcs(matrices[a],matrices[b]), mpcs(data[a],data[b]), mpjs(data[a],data[b])
    out = Path("results")
    out.mkdir(exist_ok=True)
    for name, values in zip(("matrix_mpcs","set_mpcs","set_mpjs","cosine_difference","metric_difference"),(*scores,scores[0]-scores[1],scores[1]-scores[2])):
        np.savetxt(out / (name+".csv"),values,delimiter=",")
        fig, ax = plt.subplots(figsize=(9,8))
        im = ax.imshow(values)
        ax.set_xticks(range(len(names)),names,rotation=90)
        ax.set_yticks(range(len(names)),names)
        fig.colorbar(im)
        fig.tight_layout()
        fig.savefig(out / (name+".png"))
        plt.close(fig)
    np.testing.assert_allclose(scores[0],scores[1],atol=1e-12)

if __name__ == "__main__":
    run()
