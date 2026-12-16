"""Conservative simplification preserving direct satisfaction semantics."""
from .combine_generators import AllOf, AnyOf
from .condition_generator import Mandatory, Forbidden, AtLeast

def simplify(rule):
    if isinstance(rule, AtLeast) and rule.k == len(rule.items):
        return Mandatory(rule.items)
    if isinstance(rule,(AllOf,AnyOf)):
        children = []
        for child in rule.rules:
            child = simplify(child)
            for item in child.rules if isinstance(child,type(rule)) else (child,):
                if item not in children:
                    children.append(item)
        if isinstance(rule,AllOf):
            for cls in (Mandatory,Forbidden):
                matching = [r for r in children if isinstance(r,cls)]
                if matching:
                    children = [r for r in children if not isinstance(r,cls)]
                    children.append(cls(frozenset().union(*(r.items for r in matching))))
        return type(rule)(tuple(children))
    return rule
