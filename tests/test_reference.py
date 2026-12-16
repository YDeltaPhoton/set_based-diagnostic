from itertools import product
from Python.Baseline.generator_reference import generate_matrix
from Python.Generators.generator_parser import parse_generator
from Python.Generators.combine_generators import AllOf, generate_manifestations
from Python.Generators.conditioning import condition
from Python.Generators.models import Manifestation

def test_generator_reference():
    examples=[[{"a","b"},1],[{"a"},{"b","c"},1],[[{"a"},{"b"}],[{"c"}],(1,0,1)],[[{"a"},{"b"}],[{"c"}]],[[{"a"},{"b"}]],[{"a"}]]
    for g in examples:
        cols,rows=generate_matrix([g])
        expected={frozenset(c for c,v in zip(cols,row) if v) for row in rows}
        rule=parse_generator(g)
        assert expected=={m.present for m in generate_manifestations(rule)}
        for states in product(range(3),repeat=len(cols)):
            p=frozenset(c for c,v in zip(cols,states) if v==1)
            a=frozenset(c for c,v in zip(cols,states) if v==2)
            observed=Manifestation(p,a)
            residual=condition(rule,observed)
            remaining=set(cols)-p-a
            for flags in product(range(3),repeat=len(remaining)):
                rp=frozenset(c for c,v in zip(sorted(remaining),flags) if v==1)
                ra=frozenset(c for c,v in zip(sorted(remaining),flags) if v==2)
                assert residual.satisfied(Manifestation(rp,ra))==rule.satisfied(Manifestation(p|rp,a|ra))
