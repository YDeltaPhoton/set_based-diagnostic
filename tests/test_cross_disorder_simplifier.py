from copy import deepcopy
from Python.Generators.cross_disorder_simplifier import simplify_pair,pair_domains
from Python.Baseline.generator_reference import generate_matrix

def profiles(gs):
    cols,rows=generate_matrix(gs)
    return {frozenset(c for c,v in zip(cols,row) if v) for row in rows}

def test_shared_and_unique():
    a=[[{"a","b","c"},2]]
    b=[[{"b","d"},1]]
    before=deepcopy((a,b))
    assert pair_domains(a,b)==({"b"},{"a","c"},{"d"})
    x,y=simplify_pair(a,b)
    assert profiles(x)=={frozenset({"b","c"})}
    assert profiles(y)=={frozenset({"b"})}
    assert (a,b)==before

def test_excluded_branch():
    a=[[[{"x"}],[{"a"}]],[{"b"},1]]
    b=[[{"x","b"},1]]
    assert pair_domains(a,b)[0]=={"b"}
    x,_=simplify_pair(a,b)
    assert x[1]==a[0]

def test_multicharacter_symptoms():
    a=[[{"shared","unique"},{"other"},1]]
    b=[[{"shared"}]]
    x,_=simplify_pair(a,b)
    assert all("shared" in p for p in profiles(x))
