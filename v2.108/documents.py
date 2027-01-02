"""Check printed numerical witnesses against the release tables. No PDF parser required."""
from rectangles import ROOT,limit_pc
from pathlib import Path
import json,csv,re
from fractions import Fraction
from tempfile import TemporaryDirectory
from weights import query,C
def data(name):return json.loads((ROOT/'data'/name).read_bytes())
def rows(name):return list(csv.DictReader((ROOT/'data'/name).read_text().splitlines(),delimiter='\t'))
def check():
    limit_pc()
    meta=(ROOT/'ZENODO.txt').read_text(encoding='utf-8')
    title=meta.splitlines()[1]
    assert 'v2.108' in title and '151-Arm Pool' in title
    assert (ROOT/'GST_v2.108_EN.pdf').read_bytes().startswith(b'%PDF-')
    assert not list(ROOT.rglob('*_JA.pdf'))
    summary=data('pool151.json')['summary']
    ratio=Fraction(int(summary['full']),C)
    assert str(ratio.numerator)==summary['ratio'][0] and str(ratio.denominator)==summary['ratio'][1]
    arc=rows('families.tsv');rank=data('rank58.json');ray=data('ray58.json')
    refs=meta.split('References\n')[1].strip().split('\n\n')
    assert len(refs)==8
    for path in ['source/paper.tex','PROOF_en.md','PROOF_ja.md']:
        s=(ROOT/path).read_text(encoding='utf-8')
        if 'ja.md' not in path:assert title in s
        for z in refs:assert z[4:] in s
        for token in ['10.5281/zenodo.24802331','0009-0003-9273-9813','SD Lab LLC','K(58)=2095',
                      'K(57)=2057','2^{22499}','150!/2^{75}','3C+C/11175','297,220','4,788','12,528',
                      '5,308,185','4,498,500','1,690,050','64,122,150','15,520,191,219',
                      '61,908,699','2,213,451','1,040','417',data('expanded151.json')['sha256'],*summary['ratio']]:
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
    assert data('expanded151.json')==data('decoded151.json')
    assert data('checks.json')['limits'][-1]['start_count']==1040
    assert len(rows('blocks.tsv'))==223 and len(rows('rectangles.tsv'))==33
    assert '2026-12-05' in meta
    with TemporaryDirectory() as temp:
        path=Path(temp)/'pool.tsv'
        path.write_bytes(b'tail\thead\n')
        assert query(path,0)==3*C
        path.write_bytes(b'tail\thead\n150\t1\n150\t1\n')
        assert query(path,150)==3*C+C//11175
        assert query(ROOT/'data/arcs.tsv',11)==int(summary['full'])
        for v in (b'0\t0',b'150\t0',b'151\t1'):
            path.write_bytes(b'tail\thead\n'+v+b'\n')
            try:query(path,1)
            except ValueError:continue
            raise AssertionError('Invalid pool accepted')
    print('PASS: metadata, proof tables, printed ratio, digest, pool rotation and invalid-arc controls.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
