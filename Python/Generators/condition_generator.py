from dataclasses import dataclass
@dataclass(frozen=True)
class Mandatory:
    items: frozenset
    def satisfied(self,m): return set(self.items) <= m.present
@dataclass(frozen=True)
class Forbidden:
    items: frozenset
    def satisfied(self,m): return set(self.items) <= m.absent
@dataclass(frozen=True)
class AtLeast:
    items: frozenset
    k: int
    def satisfied(self,m): return len(set(self.items) & m.present) >= self.k
@dataclass(frozen=True)
class GroupAtLeast:
    groups: tuple
    k: int
    def satisfied(self,m): return sum(bool(set(g)&m.present) for g in self.groups)>=self.k
@dataclass(frozen=True)
class DisjointCombination:
    left: tuple
    right: tuple
    def satisfied(self,m): return any(set(x)<=m.present for x in self.left) and any(set(x)<=m.present for x in self.right)
@dataclass(frozen=True)
class ExtendedGroup:
    left: tuple
    right: tuple
    r: int
    s: int
    t: int
    def satisfied(self,m):
        a=sum(bool(set(g)&m.present) for g in self.left)
        b=sum(bool(set(g)&m.present) for g in self.right)
        return a>=self.r and b>=self.s and a+b>=self.t
