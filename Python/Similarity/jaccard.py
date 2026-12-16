def jaccard_similarity(a,b):
    a,b=frozenset(a),frozenset(b)
    return len(a&b)/len(a|b) if a|b else 1.0
def jaccard_distance(a,b): return 1-jaccard_similarity(a,b)
