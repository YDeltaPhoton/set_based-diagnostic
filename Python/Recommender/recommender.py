def compatible_profiles(profiles,patient):
    return [p for p in profiles if patient.present<=p and not patient.absent&p]
def symptom_frequencies(profiles,patient,domain):
    rows=compatible_profiles(profiles,patient)
    return {s:sum(s in p for p in rows)/len(rows) for s in domain-patient.present-patient.absent} if rows else {}
