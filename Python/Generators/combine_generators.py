from dataclasses import dataclass
from itertools import product
from .models import Manifestation
from .condition_generator import *
from .general_methods import powerset
@dataclass(frozen=True)
class AllOf:
    rules: tuple
    def satisfied(self,m): return all(r.satisfied(m) for r in self.rules)
@dataclass(frozen=True)
class AnyOf:
    rules: tuple
    def satisfied(self,m): return any(r.satisfied(m) for r in self.rules)
def generate_manifestations(rule):
    if isinstance(rule,Mandatory): return {Manifestation(rule.items)}
    if isinstance(rule,Forbidden): return {Manifestation([],rule.items)}
    if isinstance(rule,AtLeast): return {Manifestation(x) for x in powerset(rule.items,rule.k)}
    if isinstance(rule,DisjointCombination): return {Manifestation(set(a)|set(b)) for a,b in product(rule.left,rule.right)}
    if isinstance(rule,(GroupAtLeast,ExtendedGroup)):
        groups=rule.groups if isinstance(rule,GroupAtLeast) else rule.left+rule.right
        return {Manifestation(x) for x in powerset(set().union(*groups)) if rule.satisfied(Manifestation(x))}
    if isinstance(rule,AnyOf): return set().union(*(generate_manifestations(r) for r in rule.rules))
    if isinstance(rule,AllOf):
        out=set()
        for row in product(*(generate_manifestations(r) for r in rule.rules)):
            p=set().union(*(m.present for m in row)); a=set().union(*(m.absent for m in row))
            if not p&a: out.add(Manifestation(p,a))
        return out
    raise TypeError(type(rule))
