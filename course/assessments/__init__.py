"""Authored explanations for every exercise and choice quiz; no fallback answers."""
from html import escape

SOLUTIONS={}


def d(reason,equation,derivation,check,table=None):
    """A worked solution: model, calculation, interpretation, and a check."""
    rows=''
    if table:
        headings,values=table
        rows='<div class="table-scroll"><table class="solution-table"><thead><tr>'+''.join('<th>'+escape(x)+'</th>' for x in headings)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>' for x in row)+'</tr>' for row in values)+'</tbody></table></div>'
    formula='\\['+equation+'\\]' if equation else ''
    return '<div class="solution-detail"><h4>先确定模型与思路</h4><p>'+reason+'</p>'+formula+'<h4>逐步推理</h4><p>'+derivation+'</p>'+rows+'<h4>怎样检查与理解</h4><p>'+check+'</p></div>'


def register(slug,quiz,options,exercises):
    assert slug not in SOLUTIONS and len(options)==len(exercises)==3
    SOLUTIONS[slug]=dict(quiz=quiz,options=options,exercises=exercises)


from . import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models

from .choices import BANK

def quizzes_for(chapter):
    """Preserve the original question and its anchors, then append stable IDs."""
    slug=chapter['slug'];question,options,answer,explanation=chapter['quiz']
    solutions=SOLUTIONS[slug]
    return [dict(key='core',kind='概念',question=question,options=options,
                 answer=answer,explanation=explanation,reasons=solutions['options'],
                 solution=solutions['quiz'],derive=None),*BANK[slug]]
