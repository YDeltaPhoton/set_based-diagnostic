def diagnosis_match(profiles,patient):
    return any(m.present<=patient.present and m.absent<=patient.absent for m in profiles)
def diagnose_explicit(disorders,patient):
    return {d for d,p in disorders.items() if diagnosis_match(p,patient)}
def diagnose_direct(disorders,patient):
    return {d for d,r in disorders.items() if r.satisfied(patient)}
