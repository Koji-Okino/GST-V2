"""Check the two proofs, PDF presentation, metadata and numerical highlights."""
import fitz,unicodedata,re,hashlib,json
from budget import ROOT as P,cap
def rd(name):return (P/name).read_text(encoding='utf-8')
def norm(s):return re.sub(r'\s','',unicodedata.normalize('NFKC',s).replace('{,}',','))
def main():
    en,ja,zen,refs=map(rd,('PROOF_en.md','PROOF_ja.md','ZENODO.txt','REFERENCES.txt'))
    db=json.loads(rd('data/tickets133.json'))
    pdf=P/'GST_v2.133_EN.pdf';D=fitz.open(pdf)
    assert len(D)==9 and list(P.rglob('*.pdf'))==[pdf]
    assert all(x.endswith(refs) and db['doi'] in x for x in [en,ja,zen])
    assert len(refs.splitlines())==6
    assert D.metadata['title']==zen.splitlines()[1]==en.splitlines()[0][2:]+' — '+en.splitlines()[2][3:]
    assert D.metadata['subject']=='DOI '+db['doi'] and D.metadata['author']=='Koji Okino'
    assert db['date']=='2026-12-09' and db['date'] in zen and db['date'] in ja
    headings=re.findall(r'^## ([1-9]\. .*)$',en,re.M)
    assert len(headings)==len(re.findall(r'^## [1-9]\. ',ja,re.M))==9
    assert D.get_toc()==[[1,en.splitlines()[0][2:],1]]+[[2,h,i] for i,h in enumerate(headings,1)]
    texts=[p.get_text() for p in D];fonts=set()
    assert 'December 9, 2026' in texts[0] and 'SD Lab LLC' in texts[0] and '0009-0003-9273-9813' in texts[0]
    for i,p in enumerate(D):
        assert norm(headings[i]) in norm(texts[i]) and db['doi'] in texts[i] and '\ufffd' not in texts[i]
        assert len(texts[i])>1450 and not p.get_images()
        assert all(b[0]>42 and b[2]<p.rect.width-42 and b[1]>12 and b[3]<p.rect.height-15 for b in p.get_text('blocks'))
        fonts.update(x[0] for x in p.get_fonts())
    assert all(D.extract_font(x)[3] for x in fonts)
    for x in refs.splitlines():assert x.split('DOI ')[1] in texts[-1]
    for i,o in enumerate(db['universal_orders']):
        arrow=' → '.join(db['map'][l] for l in o)
        v=[str(db['base_rule_1_to_57'][n-1][i]) for n in (8,32,33)]
        assert '| '+o+' | '+arrow+' | '+' | '.join(v)+' |' in en and '|'+arrow+'|'+'|'.join(v)+'|' in ja
        assert norm(o+arrow+''.join(v)) in norm(texts[2])
    for i,tokens in [(1,['35/54','35/36','2464793/2512451']),(4,['1,081','936','922','682']),(5,['25,28,31,34,40,46','ADBC','BCAD','DACB']),(6,['3,003','3,001','20,993','573,520','143,380','101,923','101,472','137,843','137,760','1,415','1240']),(7,['39,999','793','4,004,650','201,994,950','196,726,599','5,268,351','69,920,465,439','8,039,799']),(8,['72,363','15,000','8,000'])]:
        for t in tokens:
            for x in [en,ja,texts[i]]:assert t in norm(x),t
    print('PASS title, author, DOI, date, 6 references, 5 order allocations and numerical highlights')
    print('PASS 9 pages, 10 outline destinations, text bounds and',len(fonts),'embedded fonts')
    print('PDF SHA-256',hashlib.sha256(pdf.read_bytes()).hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();main()
