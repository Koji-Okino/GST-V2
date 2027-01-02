"""Bind the printed numerical witnesses and claims to the stored calculation data."""
from pathlib import Path
import csv,json,re
from pc_limit import limit_pc

ROOT=Path(__file__).resolve().parents[1]

def check():
    docs=[(ROOT/f'PROOF_{lang}.md').read_text(encoding='utf-8') for lang in ('en','ja')]
    def require(text):
        for doc in docs:
            if text not in doc: raise ValueError('Missing or stale manuscript claim: '+text)
    require('10.5281/zenodo.24763597')
    require('$K(53)=1913$');require('$K(52)=1875$');require('$q=52$')
    require('$m\\ge957$');require('252,760');require('10,816,237,998')
    with (ROOT/'data/rank_windows.tsv').open(newline='',encoding='ascii') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    for r in rows:
        vals=[int(r['arms']),int(r['arms'])-4]+[int(r[k]) for k in ('candidate_span','candidate_rank','span_two_rank','strict_prefix')]
        require('| '+' | '.join(f'{v:,}' for v in vals)+' |')
    ray=json.loads((ROOT/'data/ray53.json').read_bytes())
    assert (ray['q'],ray['base'],ray['adjacentPairs'],ray['degreeBound'])==(52,957,52,116)
    assert sum(s['pos']+s['zero'] for r in ray['quadrants'] for s in r['signs'])==252760
    for r in ray['quadrants']:
        for symbol,s in zip(('+','-'),r['signs']):
            require('| $('+','.join(map(str,r['pos']))+')$ | $'+symbol+'$ | '+f"{s['pos']:,} | {s['zero']:,} | {s['neg']:,} |")
    pool=json.loads((ROOT/'data/pools.json').read_bytes())
    assert (pool['k'],pool['nArcs'],pool['profiles'],pool['nBins'],pool['nonzero'])==(141,19599,553,48703515,46906019)
    from verify_timing import PRINTED_FULL_NUMERATOR, PRINTED_FULL_DENOMINATOR, validate_printed_ratio
    for value in pool['ratio']: require(value)
    for value in (PRINTED_FULL_NUMERATOR, PRINTED_FULL_DENOMINATOR): require(str(value))
    assert list(map(int,pool['ratio'])) == [PRINTED_FULL_NUMERATOR, PRINTED_FULL_DENOMINATOR]
    validate_printed_ratio(int(pool['full']),int(pool['C']))
    try:
        validate_printed_ratio(int(pool['full'])+1,int(pool['C']))
    except ValueError:
        print('REJECTED: perturbed full-pool total against printed ratio.')
    else:
        raise RuntimeError('Perturbed full-pool total accepted')
    require('$2^{19599}$');require('$C=140!/2^{70}$');require('$3C+C/9730$')
    with (ROOT/'data/families.tsv').open(newline='',encoding='ascii') as f:
        for r in csv.DictReader(f,delimiter='\t'):
            require('| '+' | '.join(f'{int(r[k]):,}' for k in ('arcs','profiles','positive','zero'))+' |')
    with (ROOT/'data/classification.tsv').open(newline='',encoding='ascii') as f:
        classes={int(r['h']):r for r in csv.DictReader(f,delimiter='\t')}
    for h in (99,100,177,178,278,279):
        c=classes[h];low=c['minimum_J'];count=int(c['arrival_vectors'])
        for doc,sep in zip(docs,('–','〜')):
            assert f'| {h} | {low}{sep}{h} | {count:,} |' in doc,h
    report=json.loads((ROOT/'data/classification_checks.json').read_bytes())
    for r in report['large_formula_evaluations']:
        tail=' | '.join(f"{r[k]:,}" for k in ('p','q','Q','arrival_vectors'))+' |'
        require(tail)
    assert report['large_values_are_enumerated'] is False
    expanded=json.loads((ROOT/'data/expanded.json').read_bytes())
    assert expanded['lines_excluding_header']==48703515 and expanded['size_bytes']==10816237998
    meta=(ROOT/'ZENODO.txt').read_text(encoding='utf-8')
    assert docs[0].splitlines()[0][2:] in meta
    assert '10.5281/zenodo.24763597' in meta and 'SD Lab LLC' in meta
    keywords=meta.split('\nKeywords\n',1)[1].split('\n\n',1)[0]
    source=(ROOT/'source/paper.tex').read_text(encoding='utf-8')
    assert re.search(r'pdfkeywords=\{([^}]*)\}',source).group(1)==keywords
    assert len(keywords.split('; '))==12 and 'support size' in keywords and 'Rauzy graphs' not in keywords
    assert '\nLanguage\nEnglish (eng)\n' in meta
    description=meta.split('\nDescription\n',1)[1].split('\nKeywords\n',1)[0].strip()
    assert description.isascii() and '<=' in description and '>=' in description
    for doc in docs:
        body=doc.split('## References')[0].split('## '+chr(0x53c2)+chr(0x8003)+chr(0x6587)+chr(0x732e))[0]
        assert '[3,7,10]' in body
    jp=re.compile('[\u3040-\u30ff\u3400-\u9fff]')
    for member in ROOT.rglob('*'):
        if member.is_file() and member.suffix in ('.md','.txt','.tex','.py','.mjs','.json','.tsv') and member.name!='PROOF_ja.md':
            assert not jp.search(member.read_text(encoding='utf-8')),member.name
    print('Description symbols, language, twelve keywords, citation [7] and Japanese-text scope agree.')
    print('Printed rank, certificate, family, classification, large-count and metadata witnesses match stored data.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc();check()
