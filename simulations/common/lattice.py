"""Reusable finite-lattice and Fock-basis utilities."""
from itertools import combinations

def bonds(L,periodic):
    return [(j,j+1) for j in range(L-1)]+([(L-1,0)] if periodic else [])


def bit_basis(L,N):
    return [sum(1<<j for j in indices) for indices in combinations(range(L),N)]


def hop(state,source,target):
    if not (state>>source)&1 or (state>>target)&1:return None
    sign=(-1)**((state&((1<<source)-1)).bit_count())
    intermediate=state^(1<<source)
    sign*=(-1)**((intermediate&((1<<target)-1)).bit_count())
    return intermediate|(1<<target),sign
