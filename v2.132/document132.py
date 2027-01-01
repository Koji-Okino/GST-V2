"""Check document metadata, table data, page geometry and cross-file consistency."""
from pathlib import Path
import json,fitz,re,sys,hashlib
from fractions import Fraction
from generate132 import cap
P=Path(__file__).resolve().parent
def read(n):return (P/n).read_text(encoding='utf-8')
def short(x):return re.sub(r'\s','',x)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    en,ja,zen,refs=map(read,['PROOF_en.md','PROOF_ja.md','ZENODO.txt','REFERENCES.txt'])
    db=json.loads(read('data/targetblind132.json'))
    pdf=P/'GST_v2.132_EN.pdf'
    d=fitz.open(pdf);assert len(d)==9
    headings=re.findall(r'^## ([1-9]\. .*)$',en,re.M)
    assert len(headings)==9 and len(re.findall(r'^## [1-9]\. ',ja,re.M))==9
    assert d.get_toc()==[[1,en.splitlines()[0][2:],1]]+[[2,h,i] for i,h in enumerate(headings,1)]
    assert all(h in p.get_text() for h,p in zip(headings,d))
    assert all((s+82)//2<=1239<1483 for s in range(4,2398))
    assert '1239' in d[6].get_text() and '1239' in ja
    title=en.splitlines()[0][2:]+' — '+en.splitlines()[2][3:]
    assert d.metadata['title']==zen.splitlines()[1]==title
    assert d.metadata['subject']=='DOI '+db['doi'] and d.metadata['author']=='Koji Okino'
    texts=[p.get_text() for p in d]
    assert 'December 9, 2026' in texts[0] and 'December 9, 2026' in en and '2026\u5e7412\u67089\u65e5' in ja
    assert db['date']=='2026-12-09' and db['date'] in zen
    assert all(x.endswith(refs) and db['doi'] in x for x in [en,ja,zen])
    assert len(refs.splitlines())==7 and all(line.split('DOI ')[1] in short(texts[-1]) for line in refs.splitlines())
    fonts=set()
    for i,p in enumerate(d):
        assert '10.5281/zenodo.24938398' in texts[i] and '\ufffd' not in texts[i]
        assert len(texts[i])>1250 and not p.get_images()
        assert all(42<x[0] and x[2]<p.rect.width-42 and x[1]>12 and x[3]<p.rect.height-15 for x in p.get_text('blocks'))
        fonts.update(x[0] for x in p.get_fonts())
    assert all(d.extract_font(x)[3] for x in fonts)
    for r,ks in enumerate([[3,24],[1,2,6],[2,26]],1):
        for row in db['upper_certificates'][r-1]['rows']:
            key=','.join(row['action']);vals=[]
            for k in ks:
                test=db['series'][k-1]
                vals.append(str(Fraction(test['unions'][key],test['optima'][r-1])))
            line='| '+' | '.join([key]+vals)+' |'
            assert line in en and line in ja and key+''.join(vals) in short(texts[2]),line
    for c in db['fixed_certificates']['triple']['coefficients'][1:]:
        assert all(str(c) in a for a in (en,ja,short(texts[4])))
    for i,order in enumerate(db['nested']['orders']):
        nums=[str(Fraction(*v['mass'][i])*33) for v in db['nested']['vertices']]
        assert ' → '.join(order) in en and '→'.join(order) in ja
        assert ('| '+' | '.join(nums)+' |') in en and ''.join(nums) in short(texts[5])
    for v in db['nested']['vertices']:
        assert '|'+'|'.join(str(Fraction(*x)*33) for x in v['mass'])+'|' in ja
    for i,tokens in [(6,['20,727','2,965','2,967','560,740','1,398','99,678','134,672']),(7,['39,203','785','3,885,750','194,054,850','188,943,611','5,111,239','66,324,047,255','7,801,397']),(8,['2,699,698','15,000','32,000'])]:
        for t in tokens:
            import unicodedata
            assert all(t in short(unicodedata.normalize('NFKC',x).replace('{,}',',')) for x in (texts[i],en,ja)),t
    print('PASS DOI, title, author, date, 7 references, 14 ratio rows, Newton coefficients, orders and key counts')
    print('PASS',len(d),'pages,',len(fonts),'embedded fonts, text bounds and 10 outline destinations')
    print('PDF SHA-256',hashlib.sha256(pdf.read_bytes()).hexdigest())
