"""Compare identical compatibility queries on prebuilt set and binary profiles."""
import csv
import time
import numpy as np
from Python.Baseline.generator_reference import generate_matrix
from Python.Baseline.original_baseline import filter_matrix
from Python.Generators.generator_parser import parse_generator
from Python.Generators.combine_generators import generate_manifestations
from Python.Generators.models import Manifestation
from Python.Recommender.compatibility import compatible_by_disorder

def elapsed(fn,repeats=30):
    start=time.perf_counter()
    for _ in range(repeats):
        result=fn()
    return result,(time.perf_counter()-start)/repeats

def run():
    with open("fair_performance.csv","w",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["symptoms","profiles","matrix_query_seconds","set_query_seconds","matrix_generation_seconds","set_generation_seconds"])
        for n in (8,12,16):
            raw=[set(map(str,range(n))),n//2]
            (cols,rows),mt=elapsed(lambda:generate_matrix([raw]),1)
            profiles,st=elapsed(lambda:[m.present for m in generate_manifestations(parse_generator(raw))],1)
            patient=Manifestation(["0"],["1"])
            m,qt=elapsed(lambda:filter_matrix(cols,rows,patient.present,patient.absent))
            s,qs=elapsed(lambda:compatible_by_disorder({"D":profiles},patient).get("D",[]))
            assert {frozenset(c for c,v in zip(cols,row) if v) for row in m}==set(s)
            writer.writerow([n,len(rows),qt,qs,mt,st])

if __name__=="__main__":
    run()
