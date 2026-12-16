"""Measure identical generation, filtering and similarity workloads."""
import csv
import pickle
import time
import tracemalloc
import numpy as np
from Python.Baseline.generator_reference import generate_matrix
from Python.Baseline.original_baseline import filter_matrix, matrix_mpcs
from Python.Baseline.mpcs import mpcs
from Python.Generators.generator_parser import parse_generator
from Python.Generators.combine_generators import generate_manifestations

def measure(fn):
    tracemalloc.start()
    start=time.perf_counter()
    try:
        result=fn()
        return result,time.perf_counter()-start,tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()

def run():
    with open("resource_comparison.csv","w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(["n","method","operation","seconds","python_peak_bytes","pickle_bytes"])
        for n in (6,8,10,12):
            raw=[set(map(str,range(n))),n//2]
            (cols,m),t,b=measure(lambda:generate_matrix([raw]))
            writer.writerow([n,"matrix","generate",t,b,len(pickle.dumps((cols,m)))])
            s,t,b=measure(lambda:{p.present for p in generate_manifestations(parse_generator(raw))})
            writer.writerow([n,"set","generate",t,b,len(pickle.dumps(s))])
            assert s=={frozenset(c for c,v in zip(cols,row) if v) for row in m}
            a,t,b=measure(lambda:filter_matrix(cols,m,{"0"},{"1"}))
            writer.writerow([n,"matrix","filter",t,b,""])
            z,t,b=measure(lambda:{p for p in s if "0" in p and "1" not in p})
            writer.writerow([n,"set","filter",t,b,""])
            assert z=={frozenset(c for c,v in zip(cols,row) if v) for row in a}
            sample=sorted(s,key=lambda p:(len(p),sorted(p)))[:128]
            left,right=sample[::2],sample[1::2]
            encode=lambda rows:np.array([[int(c in p) for c in cols] for p in rows])
            lm,rm=encode(left),encode(right)
            x,t,b=measure(lambda:matrix_mpcs(lm,rm))
            writer.writerow([n,"matrix","cosine",t,b,""])
            y,t,b=measure(lambda:mpcs(left,right))
            writer.writerow([n,"set","cosine",t,b,""])
            assert np.isclose(x,y)

if __name__=="__main__":
    run()
