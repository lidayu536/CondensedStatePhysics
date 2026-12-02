"""Dependency-free integrity checks for the generated textbook."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from course import foundations,lattices,electrons,collective,modern,practice
from course.common import CHAPTERS

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids=set(); self.duplicates=[]; self.links=[]; self.h1=0; self.math=0; self.lang=None; self.remote=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids:self.duplicates.append(a['id'])
            self.ids.add(a['id'])
        if tag=='html':self.lang=a.get('lang')
        if tag=='h1':self.h1+=1
        if tag=='math':self.math+=1
        for attr in ('href','src'):
            if a.get(attr):
                self.links.append(a[attr])
                if tag in ('script','img','link') and a[attr].startswith(('http:','https:','//')):self.remote.append(a[attr])

def main():
    files=sorted(ROOT.glob('*.html'))+sorted((ROOT/'chapters').glob('*.html'))
    errors=[]; pages={}
    for f in files:
        p=Page(); text=f.read_text(encoding='utf-8'); p.feed(text); pages[f]=p
        if p.duplicates:errors.append(f'{f.name}: duplicate IDs {p.duplicates}')
        if p.h1!=1:errors.append(f'{f.name}: expected one h1, got {p.h1}')
        if p.lang!='zh-CN':errors.append(f'{f.name}: missing Chinese language declaration')
        if p.remote:errors.append(f'{f.name}: external reading-time assets {p.remote}')
        if re.search(r'\\[\[(]',text):errors.append(f'{f.name}: unrendered formula delimiters')
        if '\ufffd' in text:errors.append(f'{f.name}: invalid Unicode replacement character')
    links=0
    for f,p in pages.items():
        for link in p.links:
            u=urlsplit(link)
            if u.scheme or u.netloc:continue
            links+=1
            target=(f.parent/unquote(u.path)).resolve() if u.path else f
            if not target.is_relative_to(ROOT):errors.append(f'{f.name}: link outside project {link}')
            elif not target.exists():errors.append(f'{f.name}: missing target {link}')
            elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:errors.append(f'{f.name}: missing anchor {link}')
    for css in (ROOT/'assets').rglob('*.css'):
        for value in re.findall(r'url\([\'"]?([^\)\'\"]+)',css.read_text(encoding='utf-8')):
            if not value.startswith('data:') and not (css.parent/value).exists():errors.append(f'{css.name}: missing asset {value}')
    if len(CHAPTERS)!=25 or len({c['slug'] for c in CHAPTERS})!=25:errors.append('Chapter count or unique slug count is incorrect')
    if sum(len(c['exercises']) for c in CHAPTERS)!=75:errors.append('Exercise count is incorrect')
    if not all(len(c['sections'])>=4 and c.get('quiz') and len(c['goals'])==3 for c in CHAPTERS):errors.append('Incomplete chapter')
    if len(files)!=31:errors.append(f'Expected 31 HTML files, got {len(files)}')
    if errors:
        print('\n'.join(errors));raise SystemExit(1)
    chinese=sum(len(re.findall(r'[\u4e00-\u9fff]',str(c))) for c in CHAPTERS)
    print(f'PASS: {len(files)} HTML pages; {links} local links; {sum(p.math for p in pages.values())} rendered formulas; 25 complete chapters; 75 exercises; about {chinese:,} Chinese characters in chapter sources.')

if __name__=='__main__':main()
