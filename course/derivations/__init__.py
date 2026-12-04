"""Authored derivations and explicit provenance for every lesson section."""
DERIVATIONS={}
BINDINGS={}


def step(title,text,equation=''):
    return dict(title=title,text=text,equation=equation)


def add(slug,key,title,assumptions,steps,checks,kind='推导',refs=(),depends=()):
    assert steps and key not in DERIVATIONS.setdefault(slug,{})
    DERIVATIONS[slug][key]=dict(key=key,title=title,kind=kind,
        assumptions=assumptions,steps=steps,checks=checks,refs=list(refs),depends=list(depends))


def bind(slug,sections,example):
    assert slug not in BINDINGS
    BINDINGS[slug]=dict(sections=[x if isinstance(x,list) else [x] for x in sections],
        example=example if isinstance(example,list) else [example])


from . import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
from . import details
