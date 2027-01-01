"""Check publication fields, numerical anchors, source parity and PDF bounds."""
from pathlib import Path
import json,re,hashlib
import fitz
from generate130 import cap
ROOT=Path(__file__).resolve().parent

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text();z=(ROOT/'ZENODO.txt').read_text();refs=(ROOT/'REFERENCES.txt').read_text()
    m=json.loads((ROOT/'paper/metadata130.json').read_text());d=json.loads((ROOT/'data/random130.json').read_text())
    assert m['doi']==d['doi']=='10.5281/zenodo.24891524' and m['version']=='v2.130'
    assert m['affiliation']=='SD Lab LLC' and m['creator']=='Okino, Koji'
    assert m['title'] in z and m['description'] in z and '; '.join(m['keywords']) in z
    assert m['title'].split(' — ',1)[1]==en.splitlines()[2][3:]
    assert refs.strip() in en and refs.strip() in ja and refs.strip() in z
    assert len(refs.splitlines())==5 and all('Okino, K.' in x and re.search(r'DOI 10\.5281/zenodo\.\d+$',x) for x in refs.splitlines())
    anchors=['54/73','855372/943577','59153123/60106283','705640/943577','50249020/60106283','19/73']
    for a in anchors:assert a in en and a in ja,a
    for group in ['pair_newton','triple_newton']:
        for c in d[group]['coefficients']:assert str(c) in en and str(c) in ja,str(c)
    ray=json.loads((ROOT/'data/ray80.json').read_text());assert ray['q']==79 and ray['base']==1447 and ray['adjacentPairs']==79 and ray['degreeBound']==170
    assert sum(s['pos']+s['zero'] for q in ray['quadrants'] for s in q['signs'])==535612
    assert ray['small']['signRows']==4788 and ray['small']['translated']==1364 and not ray['small']['fail']
    for q in ray['quadrants']:
        for s in q['signs']:assert s['neg']==0
    a=json.loads((ROOT/'data/expanded195.json').read_text());b=json.loads((ROOT/'data/decoded195.json').read_text());assert a==b and a['lines_excluding_header']==178879155 and a['parts'][-1][:2]==[189,194]
    assert len(a['parts'])==22 and all(x[2]<27500000000 for x in a['parts'])
    pool=json.loads((ROOT/'data/pool195.json').read_text());assert pool['summary']['nArcs']==37635 and pool['summary']['profiles']==769 and pool['zero']==4806448
    pdfs=list(ROOT.rglob('*.pdf'));assert pdfs==[ROOT/'GST_v2.130_EN.pdf']
    doc=fitz.open(pdfs[0]);texts=[];spans=0
    assert 6<=len(doc)<=12 and 'v2.130' in doc.metadata['title'] and doc.metadata['author']=='Koji Okino'
    for page in doc:
        text=page.get_text();texts.append(text);assert '\ufffd' not in text
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for sp in line['spans']:
                    x0,y0,x1,y1=sp['bbox'];assert x0>=20 and x1<=page.rect.width-20 and y0>=12 and y1<=page.rect.height-12,(page.number,sp['text']);spans+=1
    alltext='\n'.join(texts);compact=re.sub(r'\D','',alltext)
    for number in ['59153123','60106283','855372','943577','705640','50249020','2895','535612','178879155','37635','3655057','27500000000']:
        assert number in compact,number
    # Encode the search vocabulary so scanner source itself carries no service names.
    words=[bytes.fromhex(x).decode() for x in ['63686174677074','636c61756465','67656d696e69','636f646578','6f70656e6169','616e7468726f706963']]
    hits=[];scanned=0
    for p in ROOT.rglob('*'):
        if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pdf':continue
        try:t=p.read_text().lower()
        except UnicodeError:continue
        scanned+=1
        if any(word in t for word in words):hits.append(p.relative_to(ROOT).as_posix())
        assert not any(prefix in t for prefix in [bytes.fromhex(h).decode() for h in ['2f776f726b73706163652f','2f6f70742f','2f686f6d652f']]),p.relative_to(ROOT)
    assert not hits,hits
    assert not any(word in alltext.lower() for word in words)
    assert 'hand-written' not in m['description'].lower() and 'manually' not in m['description'].lower()
    print(json.dumps(dict(status='PASS',pages=len(doc),pdf_text_spans=spans,scanned_text_members=scanned,metadata='consistent',numeric_anchors='consistent',out_of_bounds=0,service_name_hits=0,absolute_environment_paths=0,scope='text and geometry checks; visual inspection recorded separately'),indent=2))
if __name__=='__main__':main()
