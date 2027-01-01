"""Optional PDF audit using PyMuPDF. Check the delivered PDF against the stored record."""
import fitz,unicodedata,sys,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from evidence137 import digest,load,moves
if not __debug__:raise RuntimeError('Enable assertions')
d=fitz.open(ROOT/'GST_v2.137_EN.pdf')
t=[unicodedata.normalize('NFKC',p.get_text()).replace('−','-') for p in d]
assert len(t)==8 and all('10.5281/zenodo.24975268' in s for s in t)
assert load('metadata137.json')['title']==d.metadata['title']
ops=re.findall('[+-][ABCD]{4}',re.sub(r'\s','',t[2]))
assert ops==moves(),ops
for i,values in [(4,['774','1081','1,2,4,5,7,13']),(5,['522,846','103,234','3,149']),(6,['85,891,509,189','236,215,980','9,041,967']),(7,['51,239','21,124','72,363'])]:
    for x in values:assert x in re.sub(r'\s','',t[i]),x
for p in d:
    assert all(0<=b[0]<b[2]<=p.rect.width and 0<=b[1]<b[3]<=p.rect.height for b in p.get_text('blocks'))
obj=dict(pages=len(d),moves=ops,sha256=digest('GST_v2.137_EN.pdf'),source_sha256=digest('PROOF_en.md'),pdf_title=d.metadata['title'])
if sys.argv[1:]==['--write']:(ROOT/'checks/pdf137.json').write_text(json.dumps(obj,indent=2)+'\n',encoding='utf8')
else:assert load('checks/pdf137.json')==obj
print('PASS PDF title, DOI, all 17 operations, key numerical results and page bounds')
