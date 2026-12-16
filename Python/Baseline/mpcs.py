import math
def cosine(a,b):
    return len(a&b)/math.sqrt(len(a)*len(b)) if a and b else float(a==b)
def mpcs(a,b,agg='mean'):
    from Python.Similarity.mpjs import aggregate
    return aggregate(a,b,agg,cosine)
