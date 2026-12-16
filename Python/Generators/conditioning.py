"""Exact residual constraints given fixed positive and negative observations."""
from .condition_generator import Mandatory, Forbidden, AtLeast, GroupAtLeast, ExtendedGroup, DisjointCombination
from .combine_generators import AllOf, AnyOf
from .models import Manifestation

def condition(rule, observed):
    p,a=observed.present,observed.absent
    yes,no=AllOf(()),AnyOf(())
    if isinstance(rule,Mandatory):
        return no if rule.items&a else Mandatory(rule.items-p)
    if isinstance(rule,Forbidden):
        return no if rule.items&p else Forbidden(rule.items-a)
    if isinstance(rule,AtLeast):
        return AtLeast(rule.items-p-a,max(0,rule.k-len(rule.items&p)))
    def groups(gs):
        return tuple(g-a for g in gs if not g&p and g-a),sum(bool(g&p) for g in gs)
    if isinstance(rule,GroupAtLeast):
        gs,n=groups(rule.groups)
        return GroupAtLeast(gs,max(0,rule.k-n))
    if isinstance(rule,ExtendedGroup):
        left,x=groups(rule.left)
        right,y=groups(rule.right)
        return ExtendedGroup(left,right,max(0,rule.r-x),max(0,rule.s-y),max(0,rule.t-x-y))
    if isinstance(rule,DisjointCombination):
        rule=AllOf(tuple(AnyOf(tuple(Mandatory(g) for g in side)) for side in (rule.left,rule.right)))
    if isinstance(rule,(AllOf,AnyOf)):
        return type(rule)(tuple(condition(r,observed) for r in rule.rules))
    raise TypeError(type(rule))
