"""Parse original AIDA generator literals without executing source code."""
import ast
from pathlib import Path
from .condition_generator import Mandatory, AtLeast, GroupAtLeast, ExtendedGroup, DisjointCombination
from .combine_generators import AllOf, AnyOf

def parse_generator(g):
    if not isinstance(g, list) or not g:
        raise ValueError("Invalid generator")
    if isinstance(g[0], list):
        if len(g) == 1:
            return AnyOf(tuple(Mandatory(frozenset(s)) for s in g[0]))
        if len(g) == 2:
            return DisjointCombination(tuple(map(frozenset,g[0])), tuple(map(frozenset,g[1])))
        if len(g) == 3:
            return ExtendedGroup(tuple(map(frozenset,g[0])), tuple(map(frozenset,g[1])), *g[2])
    elif isinstance(g[0], set):
        if len(g) == 1:
            return Mandatory(frozenset(g[0]))
        if len(g) == 2:
            return AtLeast(frozenset(g[0]), g[1])
        return GroupAtLeast(tuple(map(frozenset,g[:-1])), g[-1])
    raise ValueError("Unsupported generator structure")

def read_generators(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    if len(tree.body) != 1 or not isinstance(tree.body[0], ast.Assign):
        raise ValueError("Expected one literal assignment")
    return ast.literal_eval(tree.body[0].value)

def load_rules(path):
    return AllOf(tuple(parse_generator(g) for g in read_generators(path)))
