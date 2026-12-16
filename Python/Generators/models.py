from dataclasses import dataclass
@dataclass(frozen=True)
class Manifestation:
    present: frozenset
    absent: frozenset = frozenset()
    def __post_init__(self):
        object.__setattr__(self, 'present', frozenset(self.present))
        object.__setattr__(self, 'absent', frozenset(self.absent))
        if self.present & self.absent:
            raise ValueError('Conflicting symptom states')
