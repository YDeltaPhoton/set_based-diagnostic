from itertools import product
import pytest
from Python.Generators.models import Manifestation
from Python.Generators.condition_generator import *
from Python.Generators.combine_generators import *
from Python.Recommender.diagnosis import diagnosis_match
from Python.Baseline.matrix_baseline import UC1Matrix
@pytest.mark.parametrize('r',[Mandatory({'a'}),Forbidden({'b'}),AtLeast(set('abc'),2),GroupAtLeast(({'a','b'},{'c'}),2),DisjointCombination(({'a'},{'b'}),({'c'},)),ExtendedGroup(({'a'},),({'b'},{'c'}),1,1,2),AllOf((Mandatory({'a'}),Forbidden({'b'}))),AnyOf((Mandatory({'a'}),Forbidden({'c'})))])
def test_equivalence(r):
    s='abc'; rows=generate_manifestations(r); matrix=UC1Matrix(s,rows)
    for states in product(range(3),repeat=3):
        m=Manifestation({x for x,v in zip(s,states) if v==1},{x for x,v in zip(s,states) if v==2})
        assert r.satisfied(m)==diagnosis_match(rows,m)==matrix.match(m)
