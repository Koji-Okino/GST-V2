"""Selected printed witnesses, figure source, reference format and metadata checks."""
from pathlib import Path
import csv,json,re
from decimal import Decimal
from verify_timing import validate_printed_ratio
from pc_limit import limit_pc
from figure import draw

def check_labels(md):
    for a in ('2','1'):
        label='**If $a_{n-1}='+a+'$,** then '
        if sum(line.startswith(label) for line in md.splitlines())!=1:
            raise ValueError('Missing or malformed conditional heading for digit '+a)
    for math in re.findall(r'(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)',md):
        if '**' in math:
            raise ValueError('Bold marker inside inline formula')

def cited_dois(text):
    # Limit extraction to the bibliography. A link may print the DOI twice.
    section=text[text.index('[1] Okino, K.'):] if '[1] Okino, K.' in text else text
    if r'\gstbold{[1]}' in text:
        section=text[text.index(r'\gstbold{[1]}'):]
    rows=[]
    for line in section.splitlines():
        m=re.search(r'^(?:.*?\\gstbold\{)?\[(\d+)\]',line)
        if m:
            codes=re.findall(r'10\.\d{4,9}/[A-Za-z0-9./_-]+',line)
            if not codes or len(set(codes))!=1:
                raise ValueError('Missing or inconsistent reference DOI')
            rows.append((int(m[1]),codes[0]))
    if [n for n,_ in rows]!=list(range(1,8)) or len({d for _,d in rows})!=7:
        raise ValueError('Expected seven numbered distinct reference DOIs')
    return rows

def cross_check(tex,ja,en,zen):
    check_labels(en)
    for a in ('2','1'):
        bad=en.replace('**If $a_{n-1}='+a+'$,**','**If $a_{n-1**='+a+'$,}')
        try:check_labels(bad)
        except ValueError:pass
        else:raise AssertionError('Malformed condition was not rejected')
    refs=cited_dois(zen)
    for text in (tex,ja,en):
        if cited_dois(text)!=refs:raise ValueError('Different cited DOIs')
        for n,doi in refs:
            if cited_dois(text.replace(doi,doi+'0'))==refs:
                raise AssertionError(('Undetected DOI change',n))
    print('Both case labels and all seven cited DOIs agree. Rejected 2 label and 21 DOI changes.')

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    root=Path(__file__).resolve().parents[1]
    data=root/'data'
    def read(f):return (root/f).read_text(encoding='utf-8')
    def obj(f):return json.loads((data/f).read_bytes())
    def rows(f):
        with (data/f).open(encoding='ascii',newline='') as inp:
            return list(csv.DictReader(inp,delimiter='\t'))
    tex,ja,en,zen=[read(k) for k in ('source/paper.tex','PROOF_ja.md','PROOF_en.md','ZENODO.txt')]
    cross_check(tex,ja,en,zen)
    for t in (tex,ja,en,zen):
        assert '10.5281/zenodo.24784789' in t and '0009-0003-9273-9813' in t and 'SD Lab LLC' in t
        assert 'https://doi.org/10.1112/S0025579300000644' in t
    assert '5 December 2026' in tex and all('2026-12-05' in t for t in (ja,en,zen))
    assert zen.splitlines()[1] in tex and zen.splitlines()[1] in en
    keywords=zen.split('Keywords\n')[1].splitlines()[0]
    assert len(keywords.split('; '))==12 and keywords in tex
    refs=re.findall(r'^\[\d+\] (.*)$',zen,re.M)
    assert len(refs)==7 and len([r for r in refs if re.search(r'^Okino, K\..*DOI 10\.5281/zenodo\.\d{8}$',r)])==6
    assert refs[2].endswith('https://doi.org/10.1112/S0025579300000644')
    assert [p.name for p in root.glob('*.pdf')]==['GST_v2.105_EN.pdf']
    assert (root/'GST_v2.105_EN.pdf').read_bytes().startswith(b'%PDF-')
    for p in root.rglob('*'):
        if p.suffix in ('.md','.txt','.py','.mjs','.tex','.json','.tsv') and p.name!='PROOF_ja.md':
            if p.relative_to(root).as_posix() in listed:
                assert not re.search('[\u3041-\u30ff\u4e00-\u9fff]',p.read_text(encoding='utf-8')),p.name
    assert draw()==(root/'source/curve.tex').read_bytes()
    pool=obj('pools.json')
    C,total=map(int,[pool['C'],pool['full']])
    validate_printed_ratio(total,C)
    try:validate_printed_ratio(total+1,C)
    except ValueError:print('Rejected a perturbed full-pool count.')
    else:raise AssertionError('Ratio control failed')
    report=obj('ray55.json')
    assert sum(q['pos']+q['zero'] for section in report['quadrants'] for q in section['signs'])==270112
    assert report['small']['signRows']==4788 and report['small']['translated']==932 and report['small']['minLinearOK']==233
    def coefficients(s):
        for pair in ['(2,-12)','(3,-48)','(3,54)','(3,12)','(4,128)','(4,320)','(5,600)','(4,120)','(5,1800)','(6,2304)']:
            if pair not in s:raise ValueError('Missing low-span pair '+pair)
    for source in (tex,ja,en):
        source=source.replace('{,}',',')
        coefficients(source)
        try:coefficients(source.replace('(3,54)','(3,55)'))
        except ValueError:pass
        else:raise AssertionError('Low-span control failed')
        for x in pool['ratio']:assert x in source
        for x in ('K(55)=1985','K(54)=1949','2^{20735}','144!/2^{72}','C/10296','270,112','54,491,580','1,495,332','12,536,220,085','11,880','68,378','9,055,901','796,140','1,537,940,255,565,805,410,277,452',r'\frac{781}{2880}',r'\frac{1937}{7056}','frac7{26}'):
            assert x in source,x
        for h,a in obj('scan.json')['samples_H_A']:
            ratio=Decimal(a)/Decimal(h*h)
            shown=format(ratio,'.12f' if source==ja.replace('{,}',',') else '.6f')
            assert f'{h:,}' in source and f'{a:,}' in source and shown in source,(h,a,shown)
        for quad in report['quadrants']:
            for s in quad['signs']:
                for k in ('pos','zero'):assert f"{s[k]:,}" in source
        clean=re.sub(r'\{\\bfseries\\color\{teal\} ([\d,]+)\}',r'\1',source)
        def check(vals):
            assert (' & ' if source==tex.replace('{,}',',') else ' | ').join(f'{x:,}' for x in vals) in clean,vals
        for row in rows('rank_windows.tsv'):
            n=int(row['arms'])
            check([n,n-4]+[int(row[k]) for k in ('candidate_span','candidate_rank','span_two_rank','strict_prefix')])
        for row in rows('families.tsv'):check([int(row[k]) for k in ('arcs','profiles','positive','zero')])
    print('Rejected all three perturbed small-span coefficient tables.')
    print('Metadata, figure, bounds, rank witnesses, family counts, full-pool fraction and language scope agree.')

if __name__=='__main__':
    listed={s.split('  ',1)[1] for s in (Path(__file__).resolve().parents[1]/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()}
    main()
