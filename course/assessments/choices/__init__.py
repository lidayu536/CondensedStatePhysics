"""Additional authored single-answer questions, grouped by course stage."""
from .. import d

BANK={}

def add(slug,key,kind,question,options,answer,derive,model,equation,working,check,table=None):
    assert kind in ('计算','辨析') and len(options)==4 and 0<=answer<4
    assert key not in {q['key'] for q in BANK.setdefault(slug,[])}
    assert all(text and why for text,why in options) and equation
    BANK[slug].append(dict(key=key,kind=kind,question=question,
        options=[o[0] for o in options],reasons=[o[1] for o in options],
        answer=answer,explanation=options[answer][1],derive=derive,
        solution=d(model,equation,working,check,table)))

from . import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
