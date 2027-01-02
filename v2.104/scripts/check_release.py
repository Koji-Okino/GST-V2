"""Compare publication witnesses with calculated data. No PDF parser required."""
from pathlib import Path
import csv, json, re
from verify_timing import validate_printed_ratio
from pc_limit import limit_pc

def main():
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    root=Path(__file__).resolve().parents[1]
    data=root/'data'
    def read(file): return (root/file).read_text(encoding='utf-8')
    def obj(file): return json.loads((data/file).read_bytes())
    tex=read('source/paper.tex')
    ja=read('PROOF_ja.md')
    zen=read('ZENODO.txt')
    assert zen.splitlines()[1] in tex
    assert all('10.5281/zenodo.24763604' in x for x in (tex,ja,zen))
    assert '5 December 2026' in tex and '2026-12-05' in ja and '2026-12-05' in zen
    assert '0009-0003-9273-9813' in zen and 'SD Lab LLC' in zen
    keywords=zen.split('Keywords\n')[1].splitlines()[0]
    assert len(keywords.split('; '))==12 and keywords in tex
    assert len(re.findall(r'^\[\d+\] ',zen,re.M))==8
    assert (root/'GST_v2.104_EN.pdf').read_bytes().startswith(b'%PDF-')
    assert [p.name for p in root.glob('*.pdf')]==['GST_v2.104_EN.pdf']
    for path in root.rglob('*'):
        if path.suffix in ('.md','.txt','.py','.mjs','.tex','.json','.tsv') and path.name!='PROOF_ja.md':
            assert not re.search('[\u3041-\u30ff\u4e00-\u9fff]',path.read_text(encoding='utf-8')),path.name
    pool=obj('pools.json')
    total,C=int(pool['full']),int(pool['C'])
    validate_printed_ratio(total,C)
    try: validate_printed_ratio(total+1,C)
    except ValueError: print('REJECTED: perturbed full-pool total.')
    else: raise AssertionError('Failed ratio control')
    for source in (tex,ja,read('PROOF_en.md')):
        for x in pool['ratio']: assert x in source
        for x in ('K(54)=1949','K(53)=1913','2^{20163}','142!/2^{71}','C/10011','261,364','51,536,628','1,433,916','11,650,757,500'):
            assert x in source,x
        for row in obj('support_checks.json')['large_cumulative_evaluations']:
            assert f"{row['cumulative']:,}" in source
        for quad in obj('ray54.json')['quadrants']:
            for s in quad['signs']:
                for k in ('pos','zero'): assert f"{s[k]:,}" in source
        clean=re.sub(r'\{\\bfseries\\color\{teal\} ([\d,]+)\}',r'\1',source)
        for row in csv.DictReader((data/'rank_windows.tsv').open(),delimiter='\t'):
            n=int(row['arms'])
            vals=[n,n-4]+[int(row[k]) for k in ('candidate_span','candidate_rank','span_two_rank','strict_prefix')]
            assert (' & ' if source==tex else ' | ').join(f'{x:,}' for x in vals) in clean,vals
        for row in csv.DictReader((data/'families.tsv').open(),delimiter='\t'):
            vals=[int(row[k]) for k in ('arcs','profiles','positive','zero')]
            assert (' & ' if source==tex else ' | ').join(f'{x:,}' for x in vals) in source,vals
    print('Metadata, printed tables, certificate counts, full-pool fraction and language scope agree.')

if __name__=='__main__': main()
