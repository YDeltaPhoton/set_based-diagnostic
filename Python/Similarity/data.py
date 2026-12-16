import csv
from collections import defaultdict
def load_disorders(paths):
    out=defaultdict(set)
    for path in paths:
        with open(path,encoding='utf-8-sig',newline='') as f:
            for row in csv.DictReader(f):
                name=row.pop('name')
                if any(v not in ('0','1') for v in row.values()): raise ValueError('Nonbinary data')
                out[name].add(frozenset(s for s,v in row.items() if v=='1'))
    return dict(out)
