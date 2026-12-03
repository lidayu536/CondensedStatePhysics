"""Check authored coverage and selected independent numerical consequences.

Structural coverage is not a proof of the textbook's scientific correctness.
The numerical checks below target easy-to-miss constants and operator signs.
Only the Python standard library is required.
"""
from pathlib import Path
import cmath
import json
import math
import sys
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from course import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
from course.common import CHAPTERS,REFERENCES
from course.derivations import DERIVATIONS,BINDINGS
from course.derivations.reference import REFERENCE_TARGETS
from course.supplements import FORMULAS
from tools.derivations import origin_inventory,DISPLAY

class InlinePositions(HTMLParser):
    def __init__(self):
        super().__init__();self.sections=[];self.cards=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='section':self.sections.append(a.get('id'))
        if tag=='details' and a.get('class')=='derivation-card':
            self.cards.append((self.sections[-1] if self.sections else None,a))
    def handle_endtag(self,tag):
        if tag=='section':self.sections.pop()

def coverage():
    slugs={c['slug'] for c in CHAPTERS}
    assert set(DERIVATIONS)==set(BINDINGS)==slugs
    units=steps=formulas=sections=instances=0
    inventory=origin_inventory()
    for c in CHAPTERS:
        slug=c['slug'];ds=DERIVATIONS[slug];b=BINDINGS[slug]
        assert len(b['sections'])==len(c['sections']),slug
        used=set()
        for keys in [*b['sections'],b['example']]:
            assert keys and all(k in ds for k in keys),(slug,keys)
            used.update(keys)
        assert used==set(ds),(slug,'unbound units',set(ds)-used)
        for key,d in ds.items():
            assert d['title'] and d['assumptions'] and d['checks'] and len(d['steps'])>=3,(slug,key)
            assert any(st['equation'] for st in d['steps']),(slug,key)
            assert all(st['title'] and st['text'] for st in d['steps'])
            for dep in d['depends']:
                ch,unit=dep.split('/');assert unit in DERIVATIONS[ch],dep
            assert set(d['refs'])<=set(REFERENCES)
            for st in d['steps']:
                assert not any(ord(x)<32 for x in st['equation']),(slug,key,'control character')
            steps+=len(d['steps']);units+=1
        text=(ROOT/'chapters'/f'{slug}.html').read_text(encoding='utf-8')
        blocks=sum(len(DISPLAY.findall(t)) for _,t in c['sections'])+len(DISPLAY.findall(c['example'][1]))
        expected=[(row['section'],item) for row in inventory['sections'] if row['chapter']==slug for group in row['inline'] for item in group['units']]
        positions=InlinePositions();positions.feed(text)
        assert 'class="derivation-gallery"' not in text,(slug,'chapter-end gallery')
        assert len(positions.cards)==len(expected),(slug,'missing inline cards')
        for (owner,attrs),(section,item) in zip(positions.cards,expected):
            wanted='example' if section=='example' else f'section-{section}'
            assert owner==wanted,(slug,attrs['id'],'card outside its result section')
            assert attrs['id']==item['anchor'] and attrs['data-derivation-unit']==item['key']
        assert text.count('data-derivation-primary="true"')==len(ds)
        for key in ds:
            assert f'id="derive-{key}"' in text
        formulas+=blocks;sections+=len(c['sections'])+1;instances+=len(expected)
    assert set(REFERENCE_TARGETS)=={t for t,_,_,_ in FORMULAS}
    ref=(ROOT/'reference.html').read_text(encoding='utf-8')
    for title,_,_,slug in FORMULAS:
        key=REFERENCE_TARGETS[title]
        assert key in DERIVATIONS[slug]
        assert f'chapters/{slug}.html#derive-{key}' in ref
    book=(ROOT/'book.html').read_text(encoding='utf-8')
    assert book.count('class="derivation-card"')==instances
    assert book.count('data-derivation-primary="true"')==units
    assert 'class="derivation-gallery"' not in book
    for slug,ds in DERIVATIONS.items():
        for key in ds:assert f'id="{slug}-derive-{key}"' in book
    assert json.loads((ROOT/'docs/formula-origins.json').read_text(encoding='utf-8'))==inventory
    print(f'PASS: {units} unique derivations, {steps} authored steps, {instances} in-place cards in {sections} sections/examples, {formulas} displayed source formulas, {len(FORMULAS)} exact reference links and complete inline book coverage.')


def integrate(f,a,b,n=16000):
    assert n%2==0
    h=(b-a)/n
    return h/3*(f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))


def integrals():
    debye=integrate(lambda x:0 if x==0 else x**4*math.exp(-x)/(-math.expm1(-x))**2,0,60)
    assert math.isclose(debye,4*math.pi**4/15,rel_tol=2e-10),debye
    moment=integrate(lambda x:x*x*math.exp(-abs(x))/(1+math.exp(-abs(x)))**2,-45,45)
    assert math.isclose(moment,math.pi**2/3,rel_tol=2e-10),moment
    euler=0.5772156649015329
    bcs=integrate(lambda x:1 if x==0 else math.tanh(x)/x,0,40)-math.log(40)
    assert math.isclose(bcs,math.log(4/math.pi)+euler,abs_tol=2e-10),bcs
    # Solve a fixed-density gas numerically, independently of the Sommerfeld algebra.
    h=2.8/24000
    grid=[i*h for i in range(24001)]
    weights=[math.sqrt(x)*(1 if i in (0,24000) else 4 if i%2 else 2)*h/3 for i,x in enumerate(grid)]
    def density_energy(mu,t):
        n=u=0.
        for x,w in zip(grid,weights):
            z=(x-mu)/t
            f=1. if z < -40 else 0. if z > 40 else 1/(math.exp(z)+1)
            n+=w*f;u+=x*w*f
        return n,u
    t=.02;lo=.95;hi=1.05
    for _ in range(45):
        mid=(lo+hi)/2
        if density_energy(mid,t)[0]>2/3:hi=mid
        else:lo=mid
    mu=(lo+hi)/2;_,u=density_energy(mu,t)
    assert abs((u-.4)/t**2-math.pi**2/6)<.004,(mu,u)
    assert abs((mu-1)/t**2+math.pi**2/12)<.004,mu
    print('PASS: Debye coefficient, Fermi thermal moment, BCS logarithmic constant and fixed-density Sommerfeld energy/chemical-potential shifts.')


def zeros(n):return [[0j]*n for _ in range(n)]
def identity(n):return [[complex(i==j) for j in range(n)] for i in range(n)]
def dagger(a):return [list(r) for r in zip(*[[z.conjugate() for z in r] for r in a])]
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def lin(*terms):
    n=len(terms[0][1]);return [[sum(c*a[i][j] for c,a in terms) for j in range(n)] for i in range(n)]
def close(a,b):assert max(abs(x-y) for ra,rb in zip(a,b) for x,y in zip(ra,rb))<1e-12


def operators():
    L=3;dim=2**L;one=identity(dim);c=[]
    for j in range(L):
        a=zeros(dim)
        for state in range(dim):
            if state>>j&1:a[state^(1<<j)][state]=(-1)**(bin(state&((1<<j)-1)).count('1'))
        c.append(a)
    cd=[dagger(a) for a in c]
    n=[mm(cd[j],c[j]) for j in range(L)]
    major_a=[lin((1,c[j]),(1,cd[j])) for j in range(L)]
    major_b=[lin((-1j,c[j]),(1j,cd[j])) for j in range(L)]
    for j in range(L):
        for k in range(L):close(lin((1,mm(c[j],cd[k])),(1,mm(cd[k],c[j]))),lin((int(j==k),one)))
    for t,delta,mu in [(1.,1.,0.),(.7,-.3,.4),(.8,.2,-1.1)]:
        physical=zeros(dim);majorana=zeros(dim)
        for j in range(L):
            physical=lin((1,physical),(-mu,n[j]),(mu/2,one))
            majorana=lin((1,majorana),(-.5j*mu,mm(major_a[j],major_b[j])))
        for j in range(L-1):
            hop=mm(cd[j],c[j+1]);pair=mm(cd[j],cd[j+1])
            physical=lin((1,physical),(-t,hop),(-t,dagger(hop)),(delta,pair),(delta,dagger(pair)))
            majorana=lin((1,majorana),(.5j*(t-delta),mm(major_b[j],major_a[j+1])),(-.5j*(t+delta),mm(major_a[j],major_b[j+1])))
        close(physical,majorana)
    # Compare the full JW operator to an independently built open-spin matrix.
    J=.9;field=.37;spin=zeros(dim);fermion=zeros(dim)
    for state in range(dim):
        spin[state][state]=-field*sum(1-2*(state>>j&1) for j in range(L))
        for j in range(L-1):spin[state^((1<<j)|(1<<(j+1)))][state]+=-J
    for j in range(L):fermion=lin((1,fermion),(2*field,n[j]),(-field,one))
    for j in range(L-1):fermion=lin((1,fermion),(-J,mm(lin((1,cd[j]),(-1,c[j])),lin((1,cd[j+1]),(1,c[j+1])))))
    close(spin,fermion)
    # Check the graphene slope using only the three original bond vectors.
    delta=[(0.,-1.),(math.sqrt(3)/2,.5),(-math.sqrt(3)/2,.5)]
    K=4*math.pi/(3*math.sqrt(3));eps=1e-6
    def f(x,y):return sum(cmath.exp(1j*(x*dx+y*dy)) for dx,dy in delta)
    assert abs(f(K,0))<1e-14
    assert abs((f(K+eps,0)-f(K-eps,0))/(2*eps)+1.5)<1e-8
    assert abs((f(K,eps)-f(K,-eps))/(2*eps)+1.5j)<1e-8
    print('PASS: explicit Fock matrices verify anticommutation, Kitaev/Majorana signs and TFIM/JW equivalence; bond expansion verifies the graphene Dirac slope.')


if __name__=='__main__':
    coverage();integrals();operators()
