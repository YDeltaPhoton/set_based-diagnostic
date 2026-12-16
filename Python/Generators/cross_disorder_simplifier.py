"""Deterministic set adaptation of the legacy pairwise similarity heuristic.

This is not a diagnosis-preserving transformation. Shared eligible symptoms
are promoted to positive witnesses; exclusive eligible symptoms are removed
only when threshold feasibility is retained.
"""
from copy import deepcopy
from .generator_parser import parse_generator
from .combine_generators import AllOf

def normalize(x):
    if isinstance(x,dict):
        if x: raise ValueError("Nonempty dictionary is not a generator set")
        return set()
    if isinstance(x,list): return [normalize(v) for v in x]
    return deepcopy(x)

def domain(x):
    if isinstance(x,set): return set(x)
    if isinstance(x,list): return set().union(*(domain(v) for v in x))
    return set()

def excluded(gs):
    return set().union(*(domain(g) for g in gs if isinstance(g[0],list) and len(g)==2))

def pair_domains(left,right):
    a,b=domain(left),domain(right)
    ea,eb=a-excluded(left),b-excluded(right)
    return ea&eb,ea-b,eb-a

def simplify_one(gs,shared,unique):
    result=[]
    promoted=set()
    for g in gs:
        if isinstance(g[0],list):
            if len(g)==2:
                result.append(deepcopy(g))
                continue
            if len(g)==1:
                # Legacy flattens alternatives; preserve branches instead.
                result.append([[s-shared for s in g[0]]])
                promoted.update(domain(g)&shared)
                continue
            left,right,(r,s,t)=g
            x=sum(bool(v&shared) for v in left)
            y=sum(bool(v&shared) for v in right)
            left=[v for v in left if not v&shared]
            right=[v for v in right if not v&shared]
            r,s,t=max(0,r-x),max(0,s-y),max(0,t-x-y)
            promoted.update(domain(g)&shared)
            for symptom in sorted(unique):
                a=[v-{symptom} for v in left if v-{symptom}]
                b=[v-{symptom} for v in right if v-{symptom}]
                if len(a)>=r and len(b)>=s and len(a)+len(b)>=t:
                    left,right=a,b
            result.append([left,right,(r,s,t)])
        elif len(g)==1:
            promoted.update(g[0]&shared)
            result.append([g[0]-shared])
        elif len(g)==2:
            items,k=g
            promoted.update(items&shared)
            k=max(0,k-len(items&shared))
            items=items-shared
            for symptom in sorted(items&unique):
                if len(items)>k: items.remove(symptom)
            result.append([items,k])
        else:
            groups,k=g[:-1],g[-1]
            promoted.update(domain(g)&shared)
            k=max(0,k-sum(bool(v&shared) for v in groups))
            groups=[v for v in groups if not v&shared]
            for symptom in sorted(unique):
                candidate=[v-{symptom} for v in groups if v-{symptom}]
                if len(candidate)>=k: groups=candidate
            # Keep raw syntax unambiguous for zero or one remaining group.
            if not groups:
                if k: raise ValueError("Infeasible group threshold")
                result.append([set()])
            elif len(groups)==1:
                result.append([groups[0],k])
            else:
                result.append([*groups,k])
    return [[promoted],*result]

def simplify_pair(left,right):
    left,right=normalize(left),normalize(right)
    shared,a,b=pair_domains(left,right)
    return simplify_one(left,shared,a),simplify_one(right,shared,b)

def simplify_pair_rules(left,right):
    return tuple(AllOf(tuple(parse_generator(g) for g in gs)) for gs in simplify_pair(left,right))
