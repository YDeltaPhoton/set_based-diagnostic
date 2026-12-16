"""Enumerate set profiles without materializing Cartesian products."""
from itertools import combinations
from .models import Manifestation
from .condition_generator import Mandatory, Forbidden, AtLeast, GroupAtLeast, ExtendedGroup, DisjointCombination
from .combine_generators import AllOf, AnyOf

def subsets(items, k=0):
    items = sorted(items)
    for n in range(k, len(items)+1):
        for row in combinations(items,n):
            yield frozenset(row)

def iter_profiles(rule):
    if isinstance(rule, Mandatory):
        yield Manifestation(rule.items)
    elif isinstance(rule, Forbidden):
        yield Manifestation([],rule.items)
    elif isinstance(rule, AtLeast):
        for p in subsets(rule.items,rule.k):
            yield Manifestation(p)
    elif isinstance(rule, DisjointCombination):
        for a in rule.left:
            for b in rule.right:
                yield Manifestation(a|b)
    elif isinstance(rule,(GroupAtLeast,ExtendedGroup)):
        groups = rule.groups if isinstance(rule,GroupAtLeast) else rule.left+rule.right
        for p in subsets(set().union(*groups)):
            m = Manifestation(p)
            if rule.satisfied(m):
                yield m
    elif isinstance(rule,AnyOf):
        for r in rule.rules:
            yield from iter_profiles(r)
    elif isinstance(rule,AllOf):
        def visit(i,p,a):
            if i == len(rule.rules):
                yield Manifestation(p,a)
                return
            for m in iter_profiles(rule.rules[i]):
                pp, aa = p|m.present, a|m.absent
                if not pp & aa:
                    yield from visit(i+1,pp,aa)
        yield from visit(0,frozenset(),frozenset())
    else:
        raise TypeError(type(rule))
