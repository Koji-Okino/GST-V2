"""Cross-check the release texts, plot data, queries and selected numerical results."""
from rectangles import ROOT,limit_pc
from pathlib import Path
import csv,json,re
from fractions import Fraction as F
from tempfile import TemporaryDirectory
from weights import query,C
from next_digit import prefix,describe
def data(name):return json.loads((ROOT/'data'/name).read_bytes())
def rows(name):
    with (ROOT/'data'/name).open(encoding='ascii') as f:return list(csv.DictReader(f,delimiter='\t'))
def check():
    limit_pc()
    meta=(ROOT/'ZENODO.txt').read_text(encoding='utf-8')
    title=meta.splitlines()[1]
    assert 'v2.109' in title and '153-Arm Pool' in title
    assert (ROOT/'GST_v2.109_EN.pdf').read_bytes().startswith(b'%PDF-')
    assert '2026-12-05' in meta and '10.5281/zenodo.24802373' in meta
    summary=data('pool153.json')['summary']
    ratio=F(int(summary['full']),C)
    assert [str(ratio.numerator),str(ratio.denominator)]==summary['ratio']
    arc=rows('families.tsv');rank=data('rank59.json');ray=data('ray59.json')
    refs=meta.split('References\n')[1].strip().split('\n\n')
    assert len(refs)==9
    for path in ['source/paper.tex','PROOF_en.md','PROOF_ja.md']:
        s=(ROOT/path).read_text(encoding='utf-8')
        if 'ja.md' not in path:assert title in s
        for z in refs:assert z[4:] in s
        for token in ['10.5281/zenodo.24802373','0009-0003-9273-9813','SD Lab LLC','K(59)=2131',
                      'K(58)=2095','2^{23103}','152!/2^{76}','3C_0+C_0/11476','306,544','4,788','12,744',
                      '16,155,384','1,758,526','67,599,378','16,631,932,456','65,295,703','2,303,675',
                      '25}{1794','7/69','23/1650','44,388','2,074','3,246','842',data('expanded153.json')['sha256'],*summary['ratio']]:
            assert token in s,(path,token)
        lines=[re.sub(r'\\gstbold\{([^}]*)\}',r'\1',l).replace('*','') for l in s.splitlines()]
        def witness(numbers):
            seq=' '.join(f'{v:,}' for v in numbers)
            assert any(' '.join(re.findall(r'\d[\d,]*',line)).strip()==seq for line in lines),(path,seq)
        for z in rank:witness([z['arms'],z['arms']-4,z['candidate_span'],z['candidate_rank'],z['span_two_rank'],z['strict_prefix']])
        for a in arc:witness([int(a[k]) for k in ('arcs','profiles','positive','zero')])
        for q in ray['quadrants']:
            for z in q['signs']:
                assert any(f"{z['pos']:,}" in l and f"{z['zero']:,}" in l and ' 0' in l for l in lines)
        for z in data('summary109.json')['family26'][3:7]:witness([z[k] for k in ('k','q','lo','hi','count')])
        for z in rows('digits.tsv')[5:11]:
            witness([int(z[k]) for k in (['q','actual','low'] if z['low']==z['high'] else ['q','actual','low','high'])])
    assert data('expanded153.json')==data('decoded153.json')
    assert len(rows('digits.tsv'))==223 and len(rows('candidate_windows.tsv'))==842
    f=(ROOT/'source/gaps.tex').read_text(encoding='ascii')
    for z in rows('limits.tsv'):
        d=int(z['d'])
        if 22<=d<=29:
            y=float((100*F(z['width_slope'])-F(135,100))*1800)
            assert f'({48*(d-22)},{y:.5f}) circle' in f
    assert '(-16,70.00000)--(355,70.00000)' in f
    assert describe(279,1216,1886775,2)['rectangle']['windows']==6582
    assert describe(*prefix([5,5,1000000,1]))['count']==362319
    assert describe(79,100,11120,2)['rectangle'] is None
    with TemporaryDirectory() as temp:
        path=Path(temp)/'pool.tsv'
        path.write_bytes(b'tail\thead\n')
        assert query(path,0)==3*C
        path.write_bytes(b'tail\thead\n152\t1\n152\t1\n')
        assert query(path,152)==3*C+C//11476
        assert query(ROOT/'data/arcs.tsv',11)==int(summary['full'])
        for v in (b'0\t0',b'152\t0',b'153\t1'):
            path.write_bytes(b'tail\thead\n'+v+b'\n')
            try:query(path,1)
            except ValueError:continue
            raise AssertionError('Invalid pool accepted')
    print('PASS: metadata, proofs, tables, figure coordinates, interval and pool queries, invalid-arc controls.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
