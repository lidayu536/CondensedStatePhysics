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
from html import escape

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from course import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
from course.common import CHAPTERS,REFERENCES
from course.derivations import DERIVATIONS,BINDINGS
from course.derivations.reference import REFERENCE_TARGETS
from course.derivations.reuse import PRIOR_RESULTS,APPLICATIONS
from course.derivations.recall import APPLICATION_RESULTS
from course.derivations.details import DETAILS,GUIDES
from course.supplements import FORMULAS
from tools.derivations import origin_inventory,DISPLAY,equation_block

class InlinePositions(HTMLParser):
    def __init__(self):
        super().__init__();self.sections=[];self.cards=[];self.metrics=[];self.current=None
        self.recall_depth=0;self.recall=None;self.in_tex=False;self.tex=''
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='section':self.sections.append(a.get('id'))
        if tag=='details' and a.get('class')=='derivation-card':
            self.cards.append((self.sections[-1] if self.sections else None,a))
            self.current=dict(steps=0,sources=[],inputs=[],calculations=0,outlines=0,recalls=[])
            self.metrics.append(self.current)
        if self.current is not None:
            if 'derivation-step' in a.get('class','').split():self.current['steps']+=1
            if a.get('class')=='derivation-source':self.current['sources'].append(a['href'])
            if a.get('data-prior-result'):self.current['inputs'].append(a['data-prior-result'])
            if a.get('class')=='calculation-line':self.current['calculations']+=1
            if a.get('class')=='derivation-outline':self.current['outlines']+=1
            if tag=='div' and self.recall_depth:self.recall_depth+=1
            if a.get('class')=='derivation-recalled':
                self.recall=[];self.current['recalls'].append(self.recall);self.recall_depth=1
            if self.recall is not None and tag=='annotation' and a.get('encoding')=='application/x-tex':
                self.in_tex=True;self.tex=''
    def handle_data(self,data):
        if self.in_tex:self.tex+=data
    def handle_endtag(self,tag):
        if tag=='annotation' and self.in_tex:
            self.recall.append(self.tex);self.in_tex=False
        if tag=='div' and self.recall_depth:
            self.recall_depth-=1
            if not self.recall_depth:self.recall=None
        if tag=='section':self.sections.pop()
        if tag=='details':self.current=None

def provenance(inventory):
    """Earlier-result edges must form the actual reading order, not just link."""
    order={};applications=set();references=0
    for row in inventory['sections']:
        for group in row['inline']:
            for item in group['units']:
                owner=(row['chapter'],item['key'])
                if item['primary']:
                    order[owner]=len(order)
                    assert item['mode']=='full'
                    assert item['inputs']==PRIOR_RESULTS.get(owner,[])
                else:
                    references+=1
                    application=(row['chapter'],row['section'],item['key'])
                    applications.add(application)
                    assert item['mode']=='reference' and owner in order,owner
                    assert item['target']=='/'.join(owner)
                    assert item['application']==APPLICATIONS[application] and len(item['application'])>=25
                    assert item['recall']==APPLICATION_RESULTS[application]
    assert applications==set(APPLICATIONS),('unused application',set(APPLICATIONS)-applications)
    assert applications==set(APPLICATION_RESULTS),('missing/unused recalled result',applications^set(APPLICATION_RESULTS))
    for owner,recap in APPLICATION_RESULTS.items():
        assert set(recap)=={'result','equation'} and all(recap.values()),owner
        assert not any(ord(x)<32 for x in recap['equation']),(owner,'control character')
    assert set(PRIOR_RESULTS)<=set(order)
    for owner,inputs in PRIOR_RESULTS.items():
        assert inputs and len({p['target'] for p in inputs})==len(inputs),owner
        for p in inputs:
            target=tuple(p['target'].split('/'))
            assert target in order and order[target]<order[owner],('invalid/forward premise',owner,target)
            assert p['result'] and p['conditions'] and p['equation'],(owner,'input formula must be restated',target)
            assert not any(ord(x)<32 for x in p['equation']),(owner,'control character')
    print(f'PASS: {references} local applications and {sum(map(len,PRIOR_RESULTS.values()))} earlier-result inputs restate their actual formulas beside their use; all proof prerequisites precede their use, with conditions and no circular premise chains.')

def coverage():
    slugs={c['slug'] for c in CHAPTERS}
    assert set(DERIVATIONS)==set(BINDINGS)==slugs
    units=steps=formulas=sections=instances=0
    inventory=origin_inventory()
    provenance(inventory)
    for c in CHAPTERS:
        slug=c['slug'];ds=DERIVATIONS[slug];b=BINDINGS[slug]
        assert len(b['sections'])==len(c['sections']),slug
        used=set()
        for keys in [*b['sections'],b['example']]:
            assert keys and all(k in ds for k in keys),(slug,keys)
            used.update(keys)
        assert used==set(ds),(slug,'unbound units',set(ds)-used)
        for key,d in ds.items():
            assert d['title'] and d['assumptions'] and d['checks'] and d['steps'],(slug,key)
            assert len(d['steps'])>=3 or (slug,key) in PRIOR_RESULTS,(slug,key,'short continuation needs explicit inputs')
            assert any(st['equation'] for st in d['steps']),(slug,key)
            assert all(st['title'] and st['text'] for st in d['steps'])
            for dep in d['depends']:
                ch,unit=dep.split('/');assert unit in DERIVATIONS[ch],dep
            assert set(d['refs'])<=set(REFERENCES)
            for st in d['steps']:
                assert not any(ord(x)<32 for x in st['equation']),(slug,key,'control character')
                for line in st.get('lines',[]):
                    assert set(line)=={'why','equation','then'} and all(line.values()),(slug,key,'unexplained intermediate line')
                    assert not any(ord(x)<32 for x in line['equation'])
                if st.get('lines'):assert DETAILS[slug,key,st['title']]==st['lines']
            if d.get('reading'):
                assert GUIDES[slug,key]==d['reading']
                assert d['reading']['goal'] and all(symbol and meaning for symbol,meaning in d['reading']['symbols'])
            steps+=len(d['steps']);units+=1
        text=(ROOT/'chapters'/f'{slug}.html').read_text(encoding='utf-8')
        blocks=sum(len(DISPLAY.findall(t)) for _,t in c['sections'])+len(DISPLAY.findall(c['example'][1]))
        expected=[(row['section'],item) for row in inventory['sections'] if row['chapter']==slug for group in row['inline'] for item in group['units']]
        positions=InlinePositions();positions.feed(text)
        assert 'class="derivation-gallery"' not in text,(slug,'chapter-end gallery')
        assert len(positions.cards)==len(expected),(slug,'missing inline cards')
        for (owner,attrs),(section,item),metrics in zip(positions.cards,expected,positions.metrics):
            wanted='example' if section=='example' else f'section-{section}'
            assert owner==wanted,(slug,attrs['id'],'card outside its result section')
            assert attrs['id']==item['anchor'] and attrs['data-derivation-unit']==item['key']
            assert attrs['data-derivation-mode']==item['mode']
            if item['primary']:
                assert metrics['steps']==len(ds[item['key']]['steps'])
                assert metrics['inputs']==[p['target'] for p in item['inputs']]
                assert metrics['outlines']==1
                assert metrics['calculations']==sum(len(st.get('lines',[])) for st in ds[item['key']]['steps'])
                assert metrics['recalls']==[DISPLAY.findall(equation_block(p['equation'],split_relations=True)) for p in item['inputs']],(slug,item['anchor'],'missing/wrong prior formula')
                for i in range(metrics['steps']):assert f'id="{item["anchor"]}-step-{i+1}"' in text
                assert not metrics['sources']
            else:
                target=f'#derive-{item["key"]}'
                assert attrs['data-derivation-target']==target
                assert metrics==dict(steps=0,sources=[target],inputs=[],calculations=0,outlines=0,recalls=[DISPLAY.findall(equation_block(item['recall']['equation'],split_relations=True))]),(slug,item['anchor'],'missing/wrong local formula')
                assert escape(item['application']) in text
                assert escape(item['recall']['result']) in text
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
    assert book.count('data-derivation-mode="reference"')==instances-units
    assert book.count('class="derivation-outline"')==units
    assert book.count('class="calculation-line"')==inventory['calculation_lines']
    assert book.count('class="derivation-reading"')==inventory['reading_guides']
    recalled_count=instances-units+sum(map(len,PRIOR_RESULTS.values()))
    assert book.count('class="derivation-recalled"')==recalled_count
    assert 'class="derivation-gallery"' not in book
    for slug,ds in DERIVATIONS.items():
        for key in ds:assert f'id="{slug}-derive-{key}"' in book
    assert json.loads((ROOT/'docs/formula-origins.json').read_text(encoding='utf-8'))==inventory
    print(f'PASS: {units} unique derivations, {steps} authored steps, {instances} in-place cards in {sections} sections/examples, {formulas} displayed source formulas, {len(FORMULAS)} exact reference links and complete inline book coverage.')
    print(f'PASS: {inventory["detailed_units"]} units contain {inventory["calculation_lines"]} reasoned intermediate lines; {inventory["reading_guides"]} goal/symbol guides; all {units} full derivations have linked step outlines.')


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

def reused_results():
    # Construct hopping by signed annihilation/creation in all 16 Fock states.
    # This independently checks the factor 2 before any 2x2 projection.
    hopping=zeros(16);t=.7
    for state in range(16):
        for src,dest in [(0,2),(2,0),(1,3),(3,1)]:
            if not (state>>src&1) or (state>>dest&1):continue
            removed=state^(1<<src)
            parity=bin(state&((1<<src)-1)).count('1')+bin(removed&((1<<dest)-1)).count('1')
            hopping[removed|(1<<dest)][state]=-t*(-1)**parity
    singlet=[0.]*16;double=[0.]*16
    singlet[9]=1/math.sqrt(2);singlet[6]=-1/math.sqrt(2)
    double[3]=double[12]=1/math.sqrt(2)
    for source,target in [(singlet,double),(double,singlet)]:
        acted=[sum(a*b for a,b in zip(row,source)) for row in hopping]
        assert max(abs(a+2*t*b) for a,b in zip(acted,target))<1e-12
    # Independent four-state pair Hamiltonian; evaluate Tr(b exp(-beta H))/Z
    # directly rather than use the Nambu density matrix taught in the text.
    for xi,delta,temp in [(-.7,.2,.6),(0.,.9,.4),(.8,-.4,1.1)]:
        h=zeros(4);h[1][1]=h[2][2]=xi;h[3][3]=2*xi
        h[0][3]=h[3][0]=-delta
        weight=identity(4);term=identity(4)
        for n in range(1,100):
            term=lin((-1/(temp*n),mm(term,h)))
            weight=lin((1,weight),(1,term))
        z=sum(weight[i][i] for i in range(4))
        anomalous=weight[3][0]/z
        energy=math.hypot(xi,delta)
        expected=delta/(2*energy)*math.tanh(energy/(2*temp))
        assert abs(anomalous-expected)<1e-12,(xi,delta,temp,anomalous,expected)
    # The energy derivative must agree with the independently normalized
    # double-occupancy component of the singlet eigenvector.
    for t,U in [(.3,0.),(1.,2.),(.7,8.)]:
        def e0(u):return (u-math.sqrt(u*u+16*t*t))/2
        eps=1e-5*t
        derivative=(e0(U+eps)-e0(U-eps))/(2*eps)
        ratio=-e0(U)/(2*t)
        double_occupancy=ratio**2/(1+ratio**2)
        assert abs(derivative-double_occupancy)<1e-9
    # Cross-check the new simplified QWZ numerator using finite differences
    # of the original d-vector instead of the trigonometric simplification.
    def d(x,y,m):return (math.sin(x),math.sin(y),m+math.cos(x)+math.cos(y))
    for x,y,m in [(.3,.7,-1.),(1.4,-.8,.5),(-2.,2.4,3.)]:
        eps=1e-5;vec=d(x,y,m)
        dx=[(a-b)/(2*eps) for a,b in zip(d(x+eps,y,m),d(x-eps,y,m))]
        dy=[(a-b)/(2*eps) for a,b in zip(d(x,y+eps,m),d(x,y-eps,m))]
        cross=[dx[1]*dy[2]-dx[2]*dy[1],dx[2]*dy[0]-dx[0]*dy[2],dx[0]*dy[1]-dx[1]*dy[0]]
        norm=sum(v*v for v in vec)**1.5
        numerical=sum(v*c for v,c in zip(vec,cross))/(2*norm)
        simplified=(math.cos(x)+math.cos(y)+m*math.cos(x)*math.cos(y))/(2*norm)
        assert abs(numerical-simplified)<1e-9
    print('PASS: full Fock hopping verifies the dimer coupling; four-state thermal traces verify the BCS anomalous average; normalized dimer eigenvectors verify the energy-derivative occupancy; finite differences verify the QWZ curvature numerator.')


if __name__=='__main__':
    coverage();integrals();operators();reused_results()
