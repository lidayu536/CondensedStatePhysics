"""Standard-library access to the per-textbook figure manifests."""
from functools import lru_cache
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

@lru_cache(maxsize=1)
def reference_books():
    entries=json.loads((ROOT/'assets/references/catalog.json').read_text(encoding='utf-8'))['books']
    return [{**json.loads((ROOT/e['manifest']).read_text(encoding='utf-8')),**e} for e in entries]

def reference_records():
    return [{**r,'book_key':b['key']} for b in reference_books() for r in b['figures']]

def preferred_basics():
    return {r['chapter'] for r in reference_records() if r.get('preferred_for_basics')}
