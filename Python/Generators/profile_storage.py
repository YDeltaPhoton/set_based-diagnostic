"""Streaming JSONL storage for signed symptom profiles."""
import json
from .models import Manifestation

def save_profiles(path, profiles):
    with open(path, "w", encoding="utf-8") as stream:
        for p in profiles:
            stream.write(json.dumps({"present": sorted(p.present), "absent": sorted(p.absent)}, ensure_ascii=False)+"\n")

def load_profiles(path):
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            yield Manifestation(row["present"], row["absent"])
