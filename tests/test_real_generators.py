from pathlib import Path
from itertools import islice
from Python.Generators.generator_parser import read_generators,load_rules
from Python.Generators.lazy_profiles import iter_profiles
from Python.Baseline.generator_reference import domain,generate_matrix

def test_real_generators():
    paths=sorted(Path("data/generators").glob("generator_*.txt"))
    assert len(paths)==9
    for path in paths:
        raw=read_generators(path)
        rule=load_rules(path)
        if len(domain(raw))<=16:
            cols,rows=generate_matrix(raw,limit=16)
            expected={frozenset(c for c,v in zip(cols,row) if v) for row in rows}
            assert expected=={p.present for p in iter_profiles(rule)},path
        else:
            sample=list(islice(iter_profiles(rule),10))
            assert sample,path
            assert all(rule.satisfied(p) for p in sample),path
