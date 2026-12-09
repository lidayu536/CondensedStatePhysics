"""Import pinned, attributed textbook art; never runs as part of the site build.

Requires Pillow only for converting to PNG and applying the documented crop.
"""
from pathlib import Path
from io import BytesIO
import argparse
import hashlib
import json
from urllib.request import Request,urlopen
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.reference_assets import reference_books

def main():
    from PIL import Image
    books=reference_books()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book',choices=[b['key'] for b in books])
    parser.add_argument('--missing',action='store_true',help='Only import new assets; verify existing asset digests')
    args=parser.parse_args()
    for book in books:
        if args.book and book['key']!=args.book:continue
        for r in book['figures']:
            target=(ROOT/r['path']).resolve()
            if not target.is_relative_to(ROOT/'assets/references'/book['key']):raise ValueError('Figure outside its textbook folder')
            if args.missing and target.is_file():
                if hashlib.sha256(target.read_bytes()).hexdigest()!=r['file_sha256']:raise ValueError('Local asset changed: '+r['key'])
                continue
            request=Request(r['asset_url'],headers={'User-Agent':'CondensedMatterTeaching/1.8 (OpenStax art attribution retained)'})
            with urlopen(request,timeout=45) as response:raw=response.read()
            digest=hashlib.sha256(raw).hexdigest()
            if r.get('source_sha256') and digest!=r['source_sha256']:
                raise ValueError('Upstream art changed; review source and license before updating '+r['key'])
            source=Image.open(BytesIO(raw)).convert('RGB')
            if r.get('crop'):source=source.crop(r['crop'])
            target.parent.mkdir(parents=True,exist_ok=True)
            source.save(target,format='PNG',optimize=True)
            r.update(source_sha256=digest,width=source.width,height=source.height,
                file_sha256=hashlib.sha256(target.read_bytes()).hexdigest())
            print(r['key'],source.size,digest,flush=True)
        records={k:v for k,v in book.items() if k not in ('key','manifest','readme')}
        (ROOT/book['manifest']).write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()
