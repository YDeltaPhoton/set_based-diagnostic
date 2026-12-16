import numpy as np
class UC1Matrix:
    def __init__(self,domain,profiles):
        self.domain=tuple(sorted(domain)); rows=list(profiles)
        self.p=np.array([[s in m.present for s in self.domain] for m in rows],dtype=bool).reshape(len(rows),len(self.domain))
        self.a=np.array([[s in m.absent for s in self.domain] for m in rows],dtype=bool).reshape(len(rows),len(self.domain))
    def match(self,m):
        p=np.array([s in m.present for s in self.domain]); a=np.array([s in m.absent for s in self.domain])
        return bool(np.any(np.all(~self.p|p,axis=1)&np.all(~self.a|a,axis=1)))
