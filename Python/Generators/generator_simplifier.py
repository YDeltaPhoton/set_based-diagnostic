def minimal_witnesses(profiles):
    """Preserves UC1 coverage, not CSSC similarity distributions."""
    profiles=set(profiles)
    return {m for m in profiles if not any(n!=m and n.present<=m.present and n.absent<=m.absent for n in profiles)}
