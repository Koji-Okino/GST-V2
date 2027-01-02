"""Validate v2.111 metadata, nonempty tables, selected identities, queries and delivered PDF."""
from phase import ROOT,DATA,limit_pc,thresholds,history,five
from weights import query,C
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction
from collections import Counter
import re,sys,json,hashlib,subprocess,csv

PDF=ROOT/'GST_v2.111_EN.pdf'
DIGEST='bf7ffad2fc73ea41381de3a82ef874b8865989441955252ad4b49a72ee88eba4'
DOI='10.5281/zenodo.24833092'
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
        print('PDF checksum matched. Text extraction is separate: python -B documents.py --pdf-text')
        return
    def call(*args):
        result=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
        if result.stderr:raise RuntimeError(result.stderr.decode(errors='replace'))
        return result.stdout.decode('utf8')
    info=call('pdfinfo',str(path))
    assert re.search(r'^Pages:\s+12\s*$',info,re.M) and DOI in info
    assert (ROOT/'ZENODO.txt').read_text(encoding='utf8').splitlines()[1] in info
    text=call('pdftotext','-enc','UTF-8','-layout',str(path),'-')
    pages=[x for x in text.split('\f') if x.strip()]
    assert len(pages)==12
    for i,page in enumerate(pages,1):
        assert len(page.strip())>1100 and DOI in page and re.search(rf'\b{i}\s*/\s*12\s*$',page)
        assert '\ufffd' not in page
    for i,items in [(1,['0009-0003-9273-9813','SD Lab LLC','3/32']),(3,['93,748','187,499']),
        (6,['333,332','102,209','46,238']),(7,['2,203','2,139']),(9,['58,308','77,909','1,035']),
        (10,['72,484,723','2,491,412',*data('pool157.json')['summary']['ratio']]),
        (11,['298,198','325,624','16,155,384',data('expanded157.json')['sha256']]),(12,[ROTH])]:
        for v in items:assert v in pages[i-1],(i,v)
    print('PASS PDF extraction, metadata, all 12 pages and selected text.')
def main(extract=False):
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    meta=(ROOT/'ZENODO.txt').read_text(encoding='utf8')
    title=meta.splitlines()[1]
    assert 'v2.111' in title and '157-Arm Pool' in title and '3/32' in title
    assert '2026-12-05' in meta and DOI in meta
    refs=meta.split('\nReferences\n')[1].strip().split('\n\n')
    assert len(refs)==10 and refs[2].endswith(ROTH)
    check_pdf(PDF,extract)
    census=rows('census111.tsv',3900)
    counters=Counter()
    prev=0;mx=(0,)
    for i,t in enumerate(census,1):
        idx,q,a,l,h,hit,c,b,lo,hi,j,ph=map(int,t.values())
        assert idx==i and prev<q<=10**2000 and (l==h==0 or 2<=l<=h)
        assert int(l<=a<=h)==hit
        prev=q
        n=h-l+1 if l else 0
        mx=max(mx,(n,i,a,l,h))
        counters['hits']+=hit;counters['pairs']+=n
        counters['empty' if not n else 'single' if n==1 else 'multiple']+=1
        if i>3 and int(census[i-3]['q'])>=10**6:
            g=min(b,3);counters[g]+=1;counters['hits',g]+=hit
            if b>=2:assert l==2
            if b>=3:assert h==2
            if b==2:
                assert lo in (3,4) and hi in (j-1,j)
                counters['set',h]+=1;counters['lo',lo]+=1;counters['keep']+=hi==j
                if c==3:counters['suffix',h]+=1
                if int(census[i-3]['b'])==2:counters['symbol',ph,h]+=1
    assert [int(r['q']) for r in census if int(r['low'])==0]==[1,5,16,21,79]
    assert [counters[k] for k in ('empty','single','multiple','pairs','hits')]==[5,2009,1886,102209,558]
    assert mx==(46238,2445,1,92473,138710)
    assert [counters[i] for i in (1,2,3)]==[1682,640,1560]
    assert [counters['hits',i] for i in (1,2,3)]==[206,118,233]
    assert [counters[k] for k in [('set',2),('set',3),('suffix',2),('suffix',3),('lo',3),'keep']]==[442,198,35,16,166,307]
    assert [counters['symbol',v,h] for v,h in [(0,2),(1,2),(1,3),(0,3)]]==[51,15,35,0]
    ex=rows('examples111.tsv',6)
    assert sum(int(x['nearest'])+2 for x in ex)==660010
    for t in ex:
        h=history(list(map(int,t['prefix'].split(','))))
        assert h==tuple(int(t[k]) for k in ('s','r','V'))
        assert thresholds(*h)==tuple(int(t[k]) for k in ('first_3','last_2','nearest'))
    assert five(*h)==[(1,1,0,[2]),(2,3,1,[2]),(4,187499,1,[2,3]),(187500,333331,1,[3]),(333332,None,0,[3])]
    f=data('pool157.json')['summary'];ratio=Fraction(int(f['full']),C)
    assert list(map(int,f['ratio']))==[ratio.numerator,ratio.denominator]
    assert data('decoded157.json')==data('expanded157.json')
    assert data('audit111.json')==dict(digit_tests=298198,accepted=102209,histories=3898,small_blocks=696,windows=16155384,mismatches=0)
    fam=rows('families.tsv',5)
    assert len(data('rank61.json'))==6
    for path in ('PROOF_en.md','PROOF_ja.md','source/paper.tex'):
        s=(ROOT/path).read_text(encoding='utf8')
        if 'ja.md' not in path:assert title in s
        for ref in refs:
            assert ref.split('] ',1)[1].split(' https://')[0] in s,path
        for word in [DOI,ROTH,'0009-0003-9273-9813','SD Lab LLC','K(61)=2203','K(60)=2167','2^{24335}',
                     '156!/2^{78}','3C_0+C_0/12090','325,624','4,788','1,035','13,176','16,155,384','298,198',
                     '1,900,977','74,976,135','19,046,219,286','72,484,723','2,491,412','102,209','660,010',
                     '174,160','74,640','27,990','10^{2000}','10^{4064}','2398','2397','187,499','333,331',
                     data('expanded157.json')['sha256'],*f['ratio']]:
            assert word in s,(path,word)
        lines=[re.sub(r'\\gstbold\{([^}]*)\}',r'\1',x).replace('*','') for x in s.splitlines()]
        def table(vals):
            expected=[f'{v:,}' for v in vals]
            assert any(re.findall(r'\d[\d,]*',ln)[-len(vals):]==expected for ln in lines),(path,expected)
        for r in data('rank61.json'):
            table([r['arms'],r['arms']-4,r['candidate_span'],r['candidate_rank'],r['span_two_rank'],r['strict_prefix']])
        for r in fam:table([int(r[k]) for k in ('arcs','profiles','positive','zero')])
        for r in ex:table([int(r[k]) for k in ('r','first_3','last_2','nearest','upper110')])
        for quad in data('ray61.json')['quadrants']:
            for rr in quad['signs']:table([rr['pos'],rr['zero'],0])
        for row in data('census111.json').values():table([row[k] for k in ('blocks','empty','single','multiple','pairs','hits')])
    with TemporaryDirectory() as td:
        p=Path(td)/'pool.tsv';head=b'tail\thead\n'
        p.write_bytes(head);assert query(p,0)==3*C
        p.write_bytes(head+b'156\t1\n156\t1\n');assert query(p,156)==3*C+C//12090
        assert query(DATA/'arcs.tsv',11)==int(f['full'])
        for bad in (b'0\t0',b'156\t0',b'157\t1'):
            p.write_bytes(head+bad+b'\n')
            try:query(p,0)
            except ValueError:continue
            raise AssertionError('Invalid arc accepted')
    print('PASS documents, census cardinalities, tables, rotated pools and input validation.')
if __name__=='__main__':
    if sys.argv[1:] not in ([],['--pdf-text']):raise SystemExit('Use --pdf-text or no arguments')
    main(bool(sys.argv[1:]))
