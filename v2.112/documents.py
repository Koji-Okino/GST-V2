from phase import ROOT,DATA,limit_pc
from weights import query,C
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction
from collections import Counter
import re,sys,json,hashlib,subprocess,csv

PDF=ROOT/'GST_v2.112_EN.pdf'
DIGEST='e6c009335456fa09861fed873f59448311c22589274d82b0271bc1aa5bab31fd'
DOI='10.5281/zenodo.24833138'
ROTH='https://doi.org/10.1112/S0025579300000644'
def data(f):return json.loads((DATA/f).read_bytes())
def rows(f,n):
    with (DATA/f).open(encoding='ascii',newline='') as fh:
        rr=list(csv.DictReader(fh,delimiter='\t'))
    assert len(rr)==n,(f,n,len(rr))
    return rr
def check_pdf(path,extract):
    raw=path.read_bytes()
    assert raw.startswith(b'%PDF-') and raw.rstrip().endswith(b'%%EOF')
    assert hashlib.sha256(raw).hexdigest()==DIGEST,'PDF differs from the inspected copy'
    if not extract:
        print('PDF checksum matched. Text extraction is separate: python -B verify.py --documents-only')
        return
    def call(*args):
        result=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        if result.stderr:raise RuntimeError(result.stderr.decode(errors='replace'))
        return result.stdout.decode('utf8')
    info=call('pdfinfo',str(path))
    assert re.search(r'^Pages:\s+16\s*$',info,re.M) and DOI in info
    assert (ROOT/'ZENODO.txt').read_text(encoding='utf8').splitlines()[1] in info
    text=call('pdftotext','-enc','UTF-8','-layout',str(path),'-')
    pages=[x for x in text.split('\f') if x.strip()]
    assert len(pages)==16
    for i,page in enumerate(pages,1):
        assert len(page.strip())>1100 and DOI in page and re.search(rf'\b{i}\s*/\s*16\s*$',page)
        assert '\ufffd' not in page
    for i,items in [(1,['0009-0003-9273-9813','SD Lab LLC']),(6,['22,765,084,407','22,765,084,406','2824006257']),
            (10,['7,738','1,153','176,654']),(11,['2,239','2,174']),(13,['60,028','80,262','1,052']),
            (14,['76,294,091','2,588,989',*data('pool159.json')['summary']['ratio']]),
            (15,['335,380','78,883,080',data('expanded159.json')['sha256']]),(16,[ROTH])]:
        for v in items:assert v in pages[i-1],(i,v)
    print('PASS PDF extraction, metadata, all 16 pages and selected text.')
def main(extract=True):
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    check_pdf(PDF,extract)
    meta=(ROOT/'ZENODO.txt').read_text(encoding='utf8')
    refs=meta.split('\nReferences\n')[1].strip().split('\n\n')
    assert len(refs)==5 and refs[3].endswith(ROTH)
    assert DOI in meta and '2026-12-05' in meta and 'SD Lab LLC' in meta
    census=rows('census112.tsv',7738)
    prev=0
    vals=Counter()
    for i,t in enumerate(census,1):
        ix,q,a,l,h,w,hit,c,b,ok=map(int,list(t.values())[:10])
        assert i==ix and prev<q<=10**4000 and hit==int(l<=a<=h)
        assert (l==h==w==0) or (2<=l<=h and w==h-l+1)
        prev=q
        vals['hits']+=hit;vals['total']+=w;vals['empty']+=int(not l)
        if ok and b==1:
            assert int(census[i-3]['q'])>=1024*(c+1)**2
            assert w-c==int(t['excess'])
            vals[w-c]+=1;vals['unit']+=w;vals['unit_hits']+=hit
    assert [vals[x] for x in ['hits','total','empty',0,1,2,'unit','unit_hits']]==[1153,176654,5,263,2622,421,171825,443]
    assert [int(t['q']) for t in census if t['low']=='0']==[1,5,16,21,79]
    assert max((int(t['count']),int(t['index'])) for t in census)==(46238,2445)
    fam=rows('families.tsv',5)
    for f,n in [('examples112.tsv',40),('arcs.tsv',24963),('timing159_profiles.tsv',625)]:rows(f,n)
    assert len(data('rank62.json'))==6
    assert data('sharp112.json')['first_permanent']==22765084407
    assert len(data('sharp112.json')['forward_differences'])==7
    assert len(data('cutoff112.json'))==4
    assert data('period112.json')==dict(prefixes=156,translations=780,mismatches=0)
    assert data('decoded159.json')==data('expanded159.json')
    for path in ('PROOF_en.md','PROOF_ja.md','source/paper.tex'):
        s=(ROOT/path).read_text(encoding='utf8')
        if 'ja.md' not in path:assert meta.splitlines()[1] in s
        for ref in refs:assert ref.split('] ',1)[1].split(' https://')[0] in s,path
        for word in [DOI,ROTH,'0009-0003-9273-9813','SD Lab LLC','K(62)=2239','K(61)=2203',
                     '2^{24963}','158!/2^{79}','335,380','1,052','4,788','13,392','14,641','1,975,000',
                     '78,883,080','20,354,991,930','76,294,091','2,588,989','176,654','22,765,084,407',
                     '2824006257','10^{4000}','10^{8064}',data('expanded159.json')['sha256'],*data('pool159.json')['summary']['ratio']]:
            assert word in s,(path,word)
        lines=[re.sub(r'\\gstbold\{([^}]*)\}',r'\1',x).replace('*','') for x in s.splitlines()]
        def table(vals):
            expected=[f'{v:,}' for v in vals]
            assert any(re.findall(r'\d[\d,]*',ln)[-len(vals):]==expected for ln in lines),(path,expected)
        for r in data('rank62.json'):
            table([r['arms'],r['arms']-4,r['candidate_span'],r['candidate_rank'],r['span_two_rank'],r['strict_prefix']])
        for r in fam:table([int(r[k]) for k in ('arcs','profiles','positive','zero')])
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'pool.tsv'
        p.write_bytes(b'tail\thead\n')
        assert query(p,0)==3*C
        p.write_bytes(b'tail\thead\n7\t9\n7\t9\n')
        assert query(p,7)==3*C+C//12403
    print('PASS tables, paper, metadata, two pool queries and census recount.')
if __name__=='__main__':main()
