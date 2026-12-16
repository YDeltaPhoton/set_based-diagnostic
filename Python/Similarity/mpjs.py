from .jaccard import jaccard_similarity

def aggregate(a,b,agg,metric):
    a=list(set(map(frozenset,a))); b=list(set(map(frozenset,b)))
    if not a or not b or agg not in ('mean','max','min'):
        raise ValueError('Invalid families or aggregation')
    x=[0.]*len(a); y=[0.]*len(b)
    for i,p in enumerate(a):
        for j,q in enumerate(b):
            v=metric(p,q); x[i]=max(x[i],v); y[j]=max(y[j],v)
    f={'max':max,'min':min,'mean':lambda z:sum(z)/len(z)}[agg]
    return max(f(x),f(y))

def mpjs(a,b,agg='mean'):
    return aggregate(a,b,agg,jaccard_similarity)

def from_manifestations(rows,signed=False):
    return {frozenset({('+',s) for s in m.present}|{('-',s) for s in m.absent}) if signed else m.present for m in rows}
