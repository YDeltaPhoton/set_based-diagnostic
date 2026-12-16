"""Bounded before/after pairwise simplification analysis."""
from itertools import combinations
from pathlib import Path
import csv
from time import perf_counter
from Python.Generators.generator_parser import read_generators
from Python.Generators.cross_disorder_simplifier import simplify_pair,domain,normalize
from Python.Baseline.generator_reference import generate_matrix
from Python.Baseline.mpcs import mpcs
from Python.Similarity.mpjs import mpjs

def profiles(gs):
    cols,rows=generate_matrix(gs,limit=12)
    return {frozenset(c for c,v in zip(cols,row) if v) for row in rows}

def run():
    data=[(p.stem,normalize(read_generators(p))) for p in sorted(Path("data/generators").glob("*.txt"))]
    Path("results").mkdir(exist_ok=True)
    with open("results/simplifier_comparison.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["left","right","status","seconds","left_before","right_before","left_after","right_after","mpcs_before","mpcs_after","mpjs_before","mpjs_after"])
        for (a,x),(b,y) in combinations(data,2):
            start=perf_counter()
            u,v=simplify_pair(x,y)
            elapsed=perf_counter()-start
            if max(map(lambda g:len(domain(g)),(x,y,u,v)))>12:
                w.writerow([a,b,"domain_limit",elapsed])
                continue
            p,q,r,s=map(profiles,(x,y,u,v))
            if not all((p,q,r,s)):
                w.writerow([a,b,"empty_family",elapsed])
                continue
            w.writerow([a,b,"bounded",elapsed,len(p),len(q),len(r),len(s),mpcs(p,q),mpcs(r,s),mpjs(p,q),mpjs(r,s)])

if __name__=="__main__":
    run()
