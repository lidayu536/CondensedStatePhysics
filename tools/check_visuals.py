"""Standard-library integrity checks for inline diagrams and saved study figures."""
from html.parser import HTMLParser
import csv
import hashlib
import json
from pathlib import Path
import struct
import sys
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from course import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
from course.common import CHAPTERS
from course.derivations import DERIVATIONS
from course.visuals import SCHEMATICS
from tools.visuals import inventory
from tools.reference_assets import reference_books,reference_records,preferred_basics

class Visuals(HTMLParser):
    def __init__(self,text):
        super().__init__()
        self.sections=[];self.diagrams=[];self.studies=[];self.references=[];self.images=[];self.details=0;self.disclosures=[];self.optional=[]
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='section':self.sections.append(a.get('id'))
        if tag=='details':
            self.details+=1
            self.disclosures.append(a.get('data-schematic-supplement'))
        if a.get('data-schematic'):
            if self.details:
                assert self.disclosures==[a['data-schematic']],'Schematic hidden in an unrelated disclosure'
                self.optional.append(a['data-schematic'])
            self.diagrams.append((a['data-schematic'],a['id'],self.sections[-1]))
        if a.get('data-numerical-study'):
            self.studies.append((a['data-numerical-study'],a['id'],self.sections[-1]))
        if a.get('data-textbook-figure'):
            assert self.details==0
            self.references.append((a['data-textbook-figure'],a['id'],self.sections[-1]))
        if tag=='img':self.images.append(a.get('src'))
    def handle_endtag(self,tag):
        if tag=='section':self.sections.pop()
        if tag=='details':
            self.details-=1;self.disclosures.pop()

def local(name):
    p=(ROOT/name).resolve()
    assert p.is_relative_to(ROOT) and p.is_file(),name
    return p

def main():
    chapters={c['slug']:c for c in CHAPTERS}
    assert set(SCHEMATICS)==set(chapters)
    paths=set()
    pages={s:Visuals(local('chapters/'+s+'.html').read_text(encoding='utf-8')) for s in chapters}
    book=Visuals(local('book.html').read_text(encoding='utf-8'))
    for slug,s in SCHEMATICS.items():
        assert 0<=s['section']<len(chapters[slug]['sections'])
        assert s['derive'] in DERIVATIONS[slug]
        assert s['path'].startswith(f'assets/illustrations/{slug}/')
        assert s['path'] not in paths
        paths.add(s['path'])
        svg=ET.parse(local(s['path'])).getroot()
        assert svg.tag.endswith('svg') and svg.get('role')=='img'
        assert svg.get('aria-label') and svg.get('viewBox')=='0 0 720 380'
        assert any(n.tag.endswith('title') and n.text for n in svg)
        assert any(n.tag.endswith('desc') and n.text for n in svg)
        assert any(n.get('class')=='diagram-note' for n in svg.iter())
        for n in svg.iter():
            assert n.tag.rsplit('}',1)[-1] not in ('script','foreignObject','image','use')
            assert not n.get('id')
            assert not any(k.rsplit('}',1)[-1] in ('href','src') or k.startswith('on') for k in n.attrib)
        wanted=(slug,'schematic-'+s['key'],'section-'+str(s['section']))
        assert pages[slug].diagrams==[wanted],slug
        assert (slug,slug+'-'+wanted[1],slug+'-'+wanted[2]) in book.diagrams
    assert len(book.diagrams)==len(chapters)
    saved=json.loads(local('docs/visual-index.json').read_text(encoding='utf-8'))
    assert saved==inventory(),'Regenerate visual inventory'
    books=reference_books();sources=reference_records()
    assert len({b['key'] for b in books})==len(books)
    for b in books:
        assert b['license']=='CC BY-NC-SA 4.0'
        assert b['license_evidence'] and b['creator'] and b['retrieved_date']
        local(b['manifest']);local(b['readme'])
    assert saved['textbook_figure_count']==len(sources)==11
    assert preferred_basics()=={c['slug'] for c in CHAPTERS[1:8]}
    assert saved['supplementary_schematics']==sorted(preferred_basics())
    assert set(book.optional)==preferred_basics()
    for slug,page in pages.items():
        assert page.optional==([slug] if slug in preferred_basics() else [])
    assert len({r['key'] for r in sources})==len(sources)
    for r in sources:
        assert r['derive'] in DERIVATIONS[r['chapter']]
        assert r['path'].startswith('assets/references/'+r['book_key']+'/figures/')
        assert hashlib.sha256(local(r['path']).read_bytes()).hexdigest()==r['file_sha256']
        assert struct.unpack('>II',local(r['path']).read_bytes()[16:24])==(r['width'],r['height'])
        assert len(r['source_sha256'])==64 and r['source_url'].startswith('https://openstax.org/')
        assert r['figure'] and r['changes'] and r['reading'] and r['limits']
        wanted=(r['key'],'reference-'+r['key'],'section-'+str(r['section']))
        assert wanted in pages[r['chapter']].references
        assert (r['key'],r['chapter']+'-'+wanted[1],r['chapter']+'-'+wanted[2]) in book.references
    assert len(book.references)==sum(len(p.references) for p in pages.values())==len(sources)
    studies=saved['studies']
    assert {s['model'] for s in studies}=={'ssh','anderson_1d','tfim','hubbard','graphene','qwz'}
    assert len(studies)==6
    count=0
    for s in studies:
        assert s['chapter'] in chapters and 0<=s['section']<len(chapters[s['chapter']]['sections'])
        archive=local(s['manifest']).parent
        assert archive.parent==ROOT/'simulations'/s['model']/'results'
        manifest=json.loads(local(s['manifest']).read_text(encoding='utf-8'))
        report=json.loads(local(s['validation']).read_text(encoding='utf-8'))
        config=json.loads(local(s['effective_config']).read_text(encoding='utf-8'))
        assert config and report['passed'] is True and manifest['status']=='complete'
        assert manifest['configuration_sha256']==hashlib.sha256(json.dumps(config,sort_keys=True).encode()).hexdigest()
        assert manifest['figures']==s['figures'] and manifest['data']==s['data']
        assert manifest['effective_config']==s['effective_config']
        for key in ('config_source','source'):
            local(s[key])
        for name in s['figures']+s['data']:
            p=local(name)
            assert p.is_relative_to(archive),name
            if name.endswith('.png'):
                count+=1
                assert s['figure_notes'][name] and name[:-4]+'.svg' in s['figures']
                width,height=struct.unpack('>II',p.read_bytes()[16:24])
                assert width>=700 and height>=350,(name,width,height)
                assert ET.parse(local(name[:-4]+'.svg')).getroot().tag.endswith('svg')
            if name.endswith('.csv'):
                with p.open(encoding='utf-8',newline='') as f:
                    rows=csv.reader(f);header=next(rows);first=next(rows)
                assert len(header)>1 and len(header)==len(first),name
        wanted=(s['key'],'study-'+s['key'],'section-'+str(s['section']))
        assert wanted in pages[s['chapter']].studies
        assert (s['key'],s['chapter']+'-'+wanted[1],s['chapter']+'-'+wanted[2]) in book.studies
        assert all('../'+p in pages[s['chapter']].images and p in book.images for p in s['figures'] if p.endswith('.png'))
    assert sum(len(p.studies) for p in pages.values())==len(book.studies)==6
    assert count>=7 and count==saved['study_figure_groups']
    gallery=local('models.html').read_text(encoding='utf-8')
    assert 'id="study-gallery"' in gallery and 'id="schematic-gallery"' in gallery
    print(f'PASS: {len(paths)} schematics ({len(preferred_basics())} optional), {len(sources)} attributed textbook figures from {len(books)} volumes; {len(studies)} studies / {count} numerical figure groups; placement, provenance and raw tables.')

if __name__=='__main__':main()
