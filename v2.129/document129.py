"""Paired-source equations, numerical anchors, metadata and PDF structure."""
from pathlib import Path
import json,re
import fitz
ROOT=Path(__file__).resolve().parent

def main():
    en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text();meta=json.loads((ROOT/'paper/metadata129.json').read_text());db=json.loads((ROOT/'data/robust129.json').read_text())
    def displays(s):return [re.sub(r'\s','',t).rstrip('.,') for t in re.findall(r'\\\[(.*?)\\\]',s,re.S)]
    assert displays(en)==displays(ja) and len(displays(en))==19
    for s in (en,ja):
        assert 'PLACEHOLDER' not in s
        assert '10.5281/zenodo.24891520' in s
        for c in db['triple_newton_coefficients'][1:]:assert str(c) in s
        for n in [2857,36863,193,97,171634128,166975423,4658705,3543216,523264,19957]:assert str(n) in s.replace(',','').replace('{','').replace('}','')
    single=next(t for t in displays(en) if t.startswith(r'\frac57,'))
    for row in db['finite_single']:
        n,d=row['ratio'];assert (rf'\frac{{{n}}}{{{d}}}' in single or rf'\frac{n}{d}' in single),row
    refs=(ROOT/'REFERENCES.txt').read_text().strip()
    assert en.split('## References\n\n')[1].strip()==ja.split('## 参考文献\n\n')[1].strip()==refs
    assert meta['references']==refs.splitlines()
    assert meta['version']=='v2.129' and meta['doi']=='10.5281/zenodo.24891520' and meta['creator']['affiliation']=='SD Lab LLC'
    z=(ROOT/'ZENODO.txt').read_text();assert meta['title'] in z and meta['description'] in z
    description=meta['description'];assert not re.search(r'ChatGPT|Claude|Gemini|hand.written|manually',description,re.I)
    assert len(list(ROOT.glob('*.pdf')))==1
    doc=fitz.open(ROOT/'GST_v2.129_EN.pdf');assert len(doc)>=5
    text='\n'.join(p.get_text() for p in doc);flat=re.sub(r'\s','',text)
    assert '\ufffd' not in text and '\x00' not in text
    for anchor in ['10.5281/zenodo.24891520','Budget-Oblivious','2,857','36,863','171,634,128','523,264','References','8778829923003']:
        assert anchor.replace(' ','') in flat,anchor
    assert len(doc.get_toc())>=8
    for i,p in enumerate(doc):
        for b in p.get_text('blocks'):
            assert b[0]>=12 and b[2]<=p.rect.width-12 and b[1]>=10 and b[3]<=p.rect.height-10,(i,b)
    print(json.dumps(dict(status='PASS',paired_displays=19,pages=len(doc),bookmarks=len(doc.get_toc()),uri_links=sum(x.get('kind')==2 for p in doc for x in p.get_links()),scope='Source/text/layout bounds; rendered pages reviewed separately'),indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
