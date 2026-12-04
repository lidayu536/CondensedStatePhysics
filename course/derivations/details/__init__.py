"""Authored intermediate calculations, attached to stable unit/step titles."""
from .. import DERIVATIONS

DETAILS={}
GUIDES={}

def line(why,equation,then):
    return dict(why=why,equation=equation,then=then)

def expand(slug,key,title,lines,note=''):
    unit=DERIVATIONS[slug][key]
    matches=[st for st in unit['steps'] if st['title']==title]
    assert len(matches)==1,(slug,key,title)
    identity=(slug,key,title)
    assert identity not in DETAILS and lines
    matches[0]['lines']=lines
    matches[0]['note']=note
    DETAILS[identity]=lines

def guide(slug,key,goal,symbols):
    identity=(slug,key)
    assert identity not in GUIDES and goal and symbols
    reading=dict(goal=goal,symbols=symbols)
    DERIVATIONS[slug][key]['reading']=reading
    GUIDES[identity]=reading

from . import foundations,waves_electrons,matter_models
