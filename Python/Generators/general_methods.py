from itertools import combinations
def powerset(items,k=0):
    items=sorted(set(items))
    if not 0<=k<=len(items): raise ValueError('Invalid threshold')
    for n in range(k,len(items)+1):
        yield from map(frozenset,combinations(items,n))
