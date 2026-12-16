import numpy as np
import pytest
from Python.Baseline.original_baseline import matrix_mpcs
from Python.Baseline.mpcs import mpcs
from Python.Similarity.mpjs import mpjs

@pytest.mark.parametrize("agg",["min","mean","max"])
def test_cosine_reference(agg):
    a=[frozenset("ab"),frozenset("c"),frozenset()]
    b=[frozenset("a"),frozenset("bc")]
    encode=lambda rows:np.array([[int(s in p) for s in "abc"] for p in rows])
    assert mpcs(a,b,agg)==pytest.approx(matrix_mpcs(encode(a),encode(b),agg))
    assert 0<=mpjs(a,b,agg)<=1
    assert mpjs(a,b,agg)==pytest.approx(mpjs(b,a,agg))
    assert mpjs(a,a,agg)==pytest.approx(1)

def test_empty_families():
    with pytest.raises(ValueError):
        mpjs([], [frozenset()])
