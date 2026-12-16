"""Independent bounded binary enumeration of original generator literals."""
from itertools import product
import numpy as np

def domain(value):
    if isinstance(value,set):
        return value
    if isinstance(value,list):
        return set().union(*(domain(x) for x in value))
    return set()

def expand(g, columns, limit=20):
    index = {s:i for i,s in enumerate(columns)}
    def mask(s):
        return sum(1 << index[x] for x in s)
    def subsets(items):
        bits = [1 << index[x] for x in sorted(items)]
        if len(bits)>limit:
            raise ValueError("Reference enumeration limit exceeded")
        for flags in product((0,1),repeat=len(bits)):
            yield sum(b*f for b,f in zip(bits,flags))
    if isinstance(g[0],list):
        if len(g)==1:
            return [mask(s) for s in g[0]]
        if len(g)==2:
            return [mask(a)|mask(b) for a,b in product(*g)]
        left,right,threshold=g
        a,b=list(map(mask,left)),list(map(mask,right))
        return [v for v in subsets(domain(g)) if (x:=sum(bool(v&m) for m in a))>=threshold[0] and (y:=sum(bool(v&m) for m in b))>=threshold[1] and x+y>=threshold[2]]
    if len(g)==1:
        return [mask(g[0])]
    if len(g)==2:
        return [v for v in subsets(g[0]) if v.bit_count()>=g[1]]
    masks=list(map(mask,g[:-1]))
    return [v for v in subsets(domain(g)) if sum(bool(v&m) for m in masks)>=g[-1]]

def generate_matrix(generators, limit=20):
    columns=sorted(domain(generators))
    if len(columns)>limit:
        raise ValueError("Reference domain exceeds bounded enumeration limit")
    rows={0}
    for g in generators:
        rows={a|b for a,b in product(rows,expand(g,columns,limit))}
    return columns,np.array([[(v>>i)&1 for i in range(len(columns))] for v in sorted(rows)],dtype=np.uint8).reshape(len(rows),len(columns))
