"""Dependency-free integrity checks for the generated textbook."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
import sys
import json

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from course import foundations,lattices,electrons,collective,modern,practice,chains,lattice_models
from course.common import CHAPTERS
from course.explorations import INVESTIGATIONS
from course.assessments import SOLUTIONS,BANK,quizzes_for
from course.derivations import DERIVATIONS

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
        # KaTeX retains the original TeX inside MathML annotations. A valid
        # gathered row ending in "\\" followed by "(" is not a raw delimiter.
        visible_source=re.sub(r'<annotation\b[^>]*>.*?</annotation>','',text,flags=re.S)
        if re.search(r'\\[\[(]',visible_source):errors.append(f'{f.name}: unrendered formula delimiters')
        if '\ufffd' in text:errors.append(f'{f.name}: invalid Unicode replacement character')
        if '<!--teaching:' in text:errors.append(f'{f.name}: teaching diagrams not built')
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
    if len(CHAPTERS)!=36 or len({c['slug'] for c in CHAPTERS})!=len(CHAPTERS):errors.append('Chapter count or unique slug count is incorrect')
    if sum(len(c['exercises']) for c in CHAPTERS)!=3*len(CHAPTERS):errors.append('Exercise count is incorrect')
    if not all(len(c['sections'])>=4 and c.get('quiz') and len(c['goals'])==3 for c in CHAPTERS):errors.append('Incomplete chapter')
    if set(SOLUTIONS)!={c['slug'] for c in CHAPTERS}:errors.append('Detailed answer coverage differs from chapter coverage')
    if set(BANK)!=set(SOLUTIONS):errors.append('Supplementary choices must cover every chapter')
    quiz_count=sum(len(quizzes_for(c)) for c in CHAPTERS)
    worked_count=quiz_count+sum(len(c['exercises']) for c in CHAPTERS)
    for chapter in CHAPTERS:
        slug=chapter['slug'];answers=SOLUTIONS[slug]
        quizzes=quizzes_for(chapter)
        if len(answers['exercises'])!=3 or len(answers['options'])!=3:errors.append('Incomplete explanations '+slug)
        if len(quizzes)<3 or len({q['key'] for q in quizzes})!=len(quizzes):errors.append('Too few or duplicate choice questions '+slug)
        if {q['kind'] for q in quizzes}!={'概念','计算','辨析'}:errors.append('Missing learning objective '+slug)
        for q in quizzes:
            if not 0<=q['answer']<len(q['options']) or len(set(q['options']))!=len(q['options']) or len(q['reasons'])!=len(q['options']) or not all(q['reasons']):
                errors.append('Invalid choice answer/options '+slug+'/'+q['key'])
            if not re.fullmatch(r'[a-z][a-z0-9-]*',q['key']):errors.append('Unstable quiz ID '+slug)
            if q['key']!='core' and (len(q['options'])!=4 or q['derive'] not in DERIVATIONS[slug]):errors.append('Missing four-option explanation or derivation '+slug)
        for answer in [*(q['solution'] for q in quizzes),*answers['exercises']]:
            if answer.count('<h4>')!=3 or '\\[' not in answer or len(re.findall(r'[\u4e00-\u9fff]',answer))<70:
                errors.append('Missing worked reasoning/formula/check '+slug)
        chapter_text=(ROOT/'chapters'/f'{slug}.html').read_text(encoding='utf-8')
        if chapter_text.count('class="solution-detail"')!=3+len(quizzes) or chapter_text.count('class="quiz-solution"')!=len(quizzes) or chapter_text.count('data-teaching="')!=1:
            errors.append('Generated answer or diagram coverage incomplete '+slug)
        for q in quizzes:
            if f'data-quiz-key="{q["key"]}"' not in chapter_text:errors.append('Missing generated question '+slug+'/'+q['key'])
    book_text=(ROOT/'book.html').read_text(encoding='utf-8')
    if book_text.count('class="solution-detail"')!=worked_count or book_text.count('class="quiz-solution"')!=quiz_count or book_text.count('data-teaching="')!=len(CHAPTERS):
        errors.append('Print book must retain all worked answers, quizzes and chapter diagrams')
    if len(files)!=len(CHAPTERS)+9:errors.append(f'Expected {len(CHAPTERS)+9} HTML files, got {len(files)}')
    catalog=json.loads((ROOT/'simulations/catalog.json').read_text(encoding='utf-8'))
    known={c['key'] for c in catalog['cases']}
    if {t['key'] for t in INVESTIGATIONS}!=known or len(INVESTIGATIONS)!=len(known):
        errors.append('Parameter investigations must cover each numerical model exactly once')
    explore=pages[ROOT/'explore.html']
    for case in catalog['cases']:
        key=case['key']
        if f'explore-task-{key}' not in explore.ids or f'task-{key}' not in pages[ROOT/'chapters'/f'{case["chapter"]}.html'].ids:
            errors.append('Missing workshop or chapter investigation '+key)
        if f'{case["chapter"]}-task-{key}' not in pages[ROOT/'book.html'].ids:
            errors.append('Missing print-book investigation '+key)
    for c in CHAPTERS:
        for key in c.get('simulations',[]):
            if key not in known:errors.append(f'{c["slug"]}: missing simulation {key}')
    for c in catalog['cases']:
        model_dir=(ROOT/c['directory']).resolve()
        for field in ('source','model_source','validation_source','readme','manifest','config_source','effective_config'):
            target=(ROOT/c[field]).resolve()
            if not target.is_relative_to(model_dir) or not target.is_file():
                errors.append(f'{c["key"]}: missing or misplaced {field}')
        for filename in c['figures']+c['data']:
            if not (ROOT/filename).is_file():errors.append('Missing simulation asset '+filename)
            elif not (ROOT/filename).resolve().is_relative_to(model_dir/'results'):
                errors.append('Simulation output outside its model directory '+filename)
        if not (ROOT/'chapters'/f'{c["chapter"]}.html').is_file():errors.append('Missing simulation chapter '+c['chapter'])
    readmes=[ROOT/p for p in ('README.md','docs/README.md','course/README.md',
        'chapters/README.md','assets/README.md','assets/vendor/README.md','tools/README.md',
        'test-results/README.md','simulations/README.md','simulations/common/README.md',
        'course/assessments/README.md','assets/teaching/README.md',
        'course/derivations/README.md','assets/derivations/README.md')]
    for case in catalog['cases']:
        readmes.extend((ROOT/case['directory']).rglob('README.md'))
    for readme in readmes:
        if not readme.is_file():
            errors.append('Missing directory guide '+str(readme.relative_to(ROOT)))
            continue
        for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',readme.read_text(encoding='utf-8')):
            u=urlsplit(link)
            if u.scheme or u.netloc or not u.path:continue
            target=(readme.parent/unquote(u.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f'{readme.relative_to(ROOT)}: missing README target {link}')
    if errors:
        print('\n'.join(errors));raise SystemExit(1)
    chinese=sum(len(re.findall(r'[\u4e00-\u9fff]',str(c))) for c in CHAPTERS)+len(re.findall(r'[\u4e00-\u9fff]',str(SOLUTIONS)+str(BANK)))+len(re.findall(r'[\u4e00-\u9fff]',str(DERIVATIONS)))
    print(f'PASS: {len(files)} HTML pages; {links} local links; {sum(p.math for p in pages.values())} rendered formulas; {len(CHAPTERS)} complete chapters; {worked_count} detailed answers, {quiz_count} choice questions; 36 chapter explainers; {len(known)} numerical cases; about {chinese:,} Chinese characters in chapters and explanations.')

if __name__=='__main__':main()
