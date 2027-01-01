"""Check publication texts, catalogue displays, rotating endpoints and PDF bookmarks."""
from pathlib import Path
import hashlib,json,re
from generate128 import cap
ROOT=Path(__file__).resolve().parent

def read(name):
    return (ROOT/name).read_text(encoding='utf8')

def rotation(name,s):
    formula=(r'N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod191,(v-b)\bmod191).'
             if name.endswith('.md') else 'return 3*C+sum(weights[(u-b)%191,(v-b)%191] for u,v in edges)')
    return s.count(formula)==1

def main():
    cap()
    m=json.loads(read('paper/metadata128.json'))
    z=read('ZENODO.txt')
    refs=''.join(f'{i}. {s}\n' for i,s in enumerate(m['references'],1))
    assert read('REFERENCES.txt')==refs and z.endswith('References\n'+refs)
    assert len(m['references'])==5 and all(re.search(r'DOI 10\.5281/zenodo\.\d+$',x) for x in m['references'])
    assert m['doi']=='10.5281/zenodo.24891476'
    assert all(q in z for q in [m['title'],m['doi'],m['description'],'\n'.join(m['keywords']),'2026-12-08','SD Lab LLC','0009-0003-9273-9813'])
    en=read('PROOF_en.md');ja=read('PROOF_ja.md')
    assert all(q in en for q in m['title'].split(' — '))
    c=json.loads(read('data/coverage128.json'))
    for doc in (en,ja):
        assert doc.endswith(refs) and m['doi'] in doc and 'SD Lab LLC' in doc
        for mark in ['46,656','2^{82}','2^{36099}','164,611,440','2,699,698','355,178','273,440','1,705,944',
                     '511,060','19,705','160,097,419','4,514,021','3,433,680','17955','K(78)']:
            assert mark in doc,mark
        for r in c['series'][:4]:
            assert '| '+str(r['k'])+' | '+' | '.join(f'{n:,}' for n in r['maxima'])+' |' in doc
        for idx,types in c['double_price_types'].items():
            assert '|'+idx+'|'+','.join(map(str,types))+'|' in doc.replace(' ','')
        table=re.findall(r'\\begin\{array\}\{r+\}(.+?)\\end\{array\}',doc,re.S)
        assert len(table)==2
        halves=[[[int(t) for t in re.findall(r'\d+',row)] for row in h.strip().splitlines()] for h in table]
        assert [a+b for a,b in zip(*halves)]==[c['pair_gap_newton_at_four'][n] for n in ['00,01','10,11','01,11','00,11','01,10']]
    def displays(doc):
        return [re.sub(r'\s+','',t).rstrip('.').replace(r'\quad\text{and}\quad',r',\qquad') for t in re.findall(r'\\\[(.*?)\\\]',doc,re.S)]
    assert displays(en)==displays(ja) and len(displays(en))==16
    print('PASS metadata, references, price and coverage tables, Newton rows and',len(displays(en)),'paired displays')
    for name in ['PROOF_en.md','PROOF_ja.md','TIMING191.md','weights191.py']:
        s=read(name);assert rotation(name,s),name
        for v in 'uv':
            needle='('+v+'-b)'+(r'\bmod191' if name.endswith('.md') else '%191')
            assert s.count(needle)==1
            assert not rotation(name,s.replace(needle,needle[:-3]+'189'))
        print('PASS both moduli and two single-endpoint negative controls',name)
    h=json.loads(read('INHERITED128.json'))
    src=h['unchanged_sha256'].copy()
    assert len(src)==20 and len(h['changed'])==14
    for a in h['changed']:src[a['destination']]=a['destination_sha256']
    for p,v in src.items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==v,p
    print('PASS 34 inherited or specialized destination hashes')
    import fitz
    files=list(ROOT.rglob('*.pdf'))
    assert files==[ROOT/'GST_v2.128_EN.pdf']
    pdf=fitz.open(files[0]);toc=pdf.get_toc()
    assert len(pdf)==7 and [p for _,_,p in toc]==[1,1,1,1,2,3,4,5,6,7,7]
    assert pdf.metadata['subject']=='DOI '+m['doi'] and pdf.metadata['author']=='Koji Okino'
    assert ' — '.join(a[1] for a in toc[:2])==m['title']
    compact=lambda s:re.sub(r'[\s\-‐]','',s)
    for _,heading,p in toc:assert compact(heading) in compact(pdf[p-1].get_text()),heading
    for r in m['references']:assert r.split('DOI ')[1] in pdf[6].get_text()
    for p,marks in [(0,[m['doi'],'725,760','1,114,560','1,450,560','1,630,560']),
                    (5,['164,611,440','3,433,680','36,099','511,060','2,821']),
                    (6,['2,699,698','355,178','273,440','1,705,944'])]:
        assert all(v in compact(pdf[p].get_text()) for v in marks)
    assert compact(pdf[5].get_text()).count('mod191')==2
    print('PASS English PDF, 7 pages, 11 bookmark destinations, selected figures, two residues and 5 citations')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
