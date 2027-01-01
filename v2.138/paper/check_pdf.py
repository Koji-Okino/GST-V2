"""Optional audit for the archived English PDF. Requires PyMuPDF."""
from pathlib import Path
from hashlib import sha256
import fitz,json,sys,re,unicodedata
root=Path(__file__).resolve().parents[1]
def load(p):return json.loads((root/p).read_bytes())
def h(p):return sha256((root/p).read_bytes()).hexdigest()
if not __debug__:raise RuntimeError('Enable assertions')
s='GST_v2.138_EN.pdf';d=fitz.open(root/s)
meta=load('metadata138.json');audit=load('checks/pdf_delivery138.json')
assert len(d)==9 and d.metadata['title']==meta['title'] and d.metadata['author']=='Koji Okino'
assert h(s)==audit['delivered']
texts=[re.sub(r'\s','',unicodedata.normalize('NFKC',p.get_text()).replace('−','-')) for p in d]
for i,p in enumerate(d):
    assert meta['doi'] in texts[i]
    assert all(0<=a<c<=p.rect.width and 0<=b<e<=p.rect.height for a,b,c,e,*_ in p.get_text('blocks'))
    assert not any(z in texts[i] for z in ('POSITIVECOUNT','ZEROCOUNT','TRANSLATEDCOUNT','\ufffd'))
    for num in {3:['6,828,342','1,138,057','401,234'],4:['1105','2623','1610','791','171/307'],6:['534,108','105,472','3,185','1,501'],7:['90,260,361,457','9,304,889','245,410,935'],8:['361,815','21,124','11,920']}.get(i,[]):assert num in texts[i],(i+1,num)
paths=load('data/examples138.json')
ops=[re.findall('[+-][ABCD]{4}',texts[i]) for i in (5,8)]
assert ops==[paths[i]['operations'] for i in (0,4)]
obj=dict(pages=len(d),moves=ops,sha256=h(s),source_sha256=h('PROOF_en.md'),pdf_title=d.metadata['title'])
if sys.argv[1:]==['--write']:(root/'checks/pdf138.json').write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
else:assert load('checks/pdf138.json')==obj
print('PASS all nine pages, DOI, title, both printed paths, key results and page bounds')
