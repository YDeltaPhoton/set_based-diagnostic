"""Compatibility and differential symptoms for complete positive profiles."""

def compatible_by_disorder(families, patient):
    return {name: matches for name, profiles in families.items()
            if (matches := [p for p in profiles if patient.present <= p and not patient.absent & p])}

def differential_symptoms(families, patient, universe):
    candidates = compatible_by_disorder(families, patient)
    required = {d: set.intersection(*(set(p) for p in rows)) for d, rows in candidates.items()}
    excluded = {d: set(universe) - set().union(*rows) for d, rows in candidates.items()}
    known = patient.present | patient.absent
    return {s: (tuple(sorted(d for d in required if s in required[d])),
                tuple(sorted(d for d in excluded if s in excluded[d])))
            for s in sorted(set().union(*required.values()) & set().union(*excluded.values()) - known)}
