"""Compare angular and Jaccard Sammon projections on the same bounded sample."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from Python.Baseline.original_baseline import read_matrix
from Python.Baseline.mpcs import cosine
from Python.Similarity.jaccard import jaccard_similarity
from Python.Visualization.disorder_sammon_cluster import sammon_mapping

def run():
    families={}
    for path in sorted(Path("data").glob("*.csv")):
        cols,rows=read_matrix(path)
        families[path.stem]=set(frozenset(c for c,v in zip(cols,row) if v) for row in rows)
    profiles=sorted(set().union(*families.values()),key=lambda p:(len(p),sorted(p)))
    rng=np.random.default_rng(235)
    if len(profiles)>300:
        profiles=[profiles[i] for i in sorted(rng.choice(len(profiles),300,replace=False))]
    out=Path("results");out.mkdir(exist_ok=True)
    for name,metric in [("angular",lambda a,b:2*np.arccos(np.clip(cosine(a,b),0,1))/np.pi),("jaccard",lambda a,b:1-jaccard_similarity(a,b))]:
        d=np.array([[metric(a,b) if a!=b else 0 for b in profiles] for a in profiles])
        y,stress=sammon_mapping(d)
        fig,ax=plt.subplots()
        for label,rows in families.items():
            idx=[i for i,p in enumerate(profiles) if p in rows]
            ax.scatter(y[idx,0],y[idx,1],label=label,s=12)
        ax.legend(fontsize=6);ax.set_title(f"{name}: stress={stress:.5f}")
        fig.savefig(out/f"sammon_{name}.png",bbox_inches="tight");plt.close(fig)
        print(name,stress,len(profiles))

if __name__=="__main__":
    run()
