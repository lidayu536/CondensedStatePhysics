"""Import pinned, attributed textbook art; never runs as part of the site build.

Requires Pillow only for converting to PNG and applying the documented crop.
"""
from pathlib import Path
from io import BytesIO
import hashlib
import json
from urllib.request import Request,urlopen

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'assets/references/openstax_up3'

def main():
    from PIL import Image
    records=json.loads((DEST/'manifest.json').read_text(encoding='utf-8'))
    for r in records['figures']:
        request=Request(r['asset_url'],headers={'User-Agent':'CondensedMatterTeaching/1.8 (OpenStax art attribution retained)'})
        with urlopen(request,timeout=60) as response:raw=response.read()
        digest=hashlib.sha256(raw).hexdigest()
        if r.get('source_sha256') and digest!=r['source_sha256']:
            raise ValueError('Upstream art changed; review source and license before updating '+r['key'])
        source=Image.open(BytesIO(raw)).convert('RGB')
        if r.get('crop'):source=source.crop(r['crop'])
        target=ROOT/r['path'];target.parent.mkdir(parents=True,exist_ok=True)
        source.save(target,format='PNG',optimize=True)
        r.update(source_sha256=digest,width=source.width,height=source.height,
            file_sha256=hashlib.sha256(target.read_bytes()).hexdigest())
        print(r['key'],source.size,digest)
    (DEST/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':main()
