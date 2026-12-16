from time import perf_counter
from Python.Generators.models import Manifestation
from Python.Generators.condition_generator import AtLeast
from Python.Generators.combine_generators import generate_manifestations
from Python.Recommender.diagnosis import diagnosis_match
from Python.Baseline.matrix_baseline import UC1Matrix
def main():
    for n in (8,12,16):
        s=set(map(str,range(n))); r=AtLeast(s,n//2); p=Manifestation(s); rows=generate_manifestations(r); matrix=UC1Matrix(s,rows)
        for name,f in [('direct',lambda:r.satisfied(p)),('sets',lambda:diagnosis_match(rows,p)),('matrix',lambda:matrix.match(p))]:
            t=perf_counter()
            for _ in range(100): assert f()
            print(n,len(rows),name,(perf_counter()-t)/100)
if __name__=='__main__': main()
