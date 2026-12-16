"""Measure elapsed time and Python-tracked peak allocations separately."""
import csv
import time
import tracemalloc
from Python.Generators.condition_generator import AtLeast
from Python.Generators.lazy_profiles import iter_profiles
from Python.Generators.models import Manifestation

def measure(fn):
    tracemalloc.start()
    start = time.perf_counter()
    try:
        result = fn()
        return result,time.perf_counter()-start,tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()

def run():
    with open("performance_v03.csv","w",newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["symptoms","method","result","seconds","python_peak_bytes"])
        for n in (8,12,16):
            rule = AtLeast(frozenset(map(str,range(n))),n//2)
            patient = Manifestation(rule.items)
            for name,fn in [("direct",lambda:rule.satisfied(patient)),("stream_count",lambda:sum(1 for _ in iter_profiles(rule)))]:
                writer.writerow([n,name,*measure(fn)])

if __name__ == "__main__":
    run()
