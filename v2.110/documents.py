"""Check metadata, proof data, and command-line query examples for GST v2.110."""
from two_digits import ROOT,DATA,limit_pc
from next_pair import describe
from weights import C,query
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import csv,json,re

def data(name):return json.loads((DATA/name).read_bytes())
def rows(name):
    with (DATA/name).open(encoding='ascii') as f:return list(csv.DictReader(f,delimiter='\t'))
def check():
    limit_pc()
    meta=(ROOT/'ZENODO.txt').read_text(encoding='utf-8')
    title=meta.splitlines()[1]
    assert 'v2.110' in title and '155-Arm Pool' in title
    assert '2026-12-05' in meta and '10.5281/zenodo.24802417' in meta
    assert (ROOT/'GST_v2.110_EN.pdf').read_bytes().startswith(b'%PDF-')
    refs=meta.split('References\n')[1].strip().split('\n\n')
    assert len(refs)==9 and refs[1].endswith('https://doi.org/10.1112/S0025579300000644')
    f=data('pool155.json')['summary'];ratio=Fraction(int(f['full']),C)
    assert list(map(int,f['ratio']))==[ratio.numerator,ratio.denominator]
    assert data('decoded155.json')==data('expanded155.json')
    census=rows('census.tsv')
    assert len(census)==1976 and sum(int(t['count']) for t in census)==23758
    assert sum(int(t['hit']) for t in census)==270
    assert [int(t['q']) for t in census if int(t['count'])==0]==[1,5,16,21,79]
    mx=max(census,key=lambda t:int(t['count']))
    assert [int(mx[k]) for k in ('index','actual_a','a_low','a_high','count')]==[1060,1,8211,12317,4107]
    assert sum(t['nearest']==t['b_high']!='0' for t in census)==964
    assert sum(t['nearest']!=t['b_high'] for t in census)==995
    for path in ('source/paper.tex','PROOF_en.md','PROOF_ja.md'):
        s=(ROOT/path).read_text(encoding='utf-8')
        if 'ja.md' not in path:assert title in s
        assert all(t not in s for t in ('定理案','未指定','Research proposal'))
        for ref in refs:
            for token in ref[4:].split(' https://'):assert token in s,(path,token)
        for token in ('10.5281/zenodo.24802417','0009-0003-9273-9813','SD Lab LLC',
                      'K(60)=2167','K(59)=2131','2^{23715}','154!/2^{77}','3C_0+C_0/11781',
                      '316,012','4,788','1,018','12,960','16,155,384','1,828,827','71,216,145',
                      '17,806,326,952','68,819,827','2,396,318','67,001','839,995','23,758',
                      '21,762','52,870','1,959','964','995','1,971','105505','119997','43322',
                      '108305','219177','10^{1000}','10^{2064}',data('expanded155.json')['sha256'],*f['ratio']):
            assert token in s,(path,token)
        lines=[re.sub(r'\\gstbold\{([^}]*)\}',r'\1',line).replace('*','') for line in s.splitlines()]
        def table(values):
            expect=' '.join(f'{v:,}' for v in values)
            assert any(' '.join(re.findall(r'\d[\d,]*',ln))==expect for ln in lines),(path,expect)
        for r in data('rank60.json'):
            table([r['arms'],r['arms']-4,r['candidate_span'],r['candidate_rank'],r['span_two_rank'],r['strict_prefix']])
        for r in rows('families.tsv'):table([int(r[k]) for k in ('arcs','profiles','positive','zero')])
        for q in data('ray60.json')['quadrants']:
            for r in q['signs']:
                assert any(f"{r['pos']:,}" in ln and f"{r['zero']:,}" in ln and ' 0' in ln for ln in lines)
        for r in data('census.json'):
            seq=[str(r['power'])]+[f'{r[k]:,}' for k in ('blocks','empty','one','multiple','pairs','hits')]
            assert any(re.findall(r'\d[\d,]*',ln)[-7:]==seq for ln in lines),(path,seq)
    assert describe([5,200000],166663,2)['J']==[2,166663]
    assert describe([5,5,40000],1)['I']==(105505,119997)
    assert describe([5,3,1,3,1,2],4,2)['rectangle']['windows']==6582
    with TemporaryDirectory() as td:
        p=Path(td)/'p.tsv'
        p.write_bytes(b'tail\thead\n')
        assert query(p,0)==3*C
        p.write_bytes(b'tail\thead\n154\t1\n154\t1\n')
        assert query(p,154)==3*C+C//11781
        assert query(DATA/'arcs.tsv',11)==int(f['full'])
        for bad in (b'0\t0',b'154\t0',b'155\t1'):
            p.write_bytes(b'tail\thead\n'+bad+b'\n')
            try:query(p,0)
            except ValueError:continue
            raise AssertionError('Invalid arc accepted')
    print('PASS documents, tables, two-digit queries, rotated pools, duplicates and invalid arcs.',flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
