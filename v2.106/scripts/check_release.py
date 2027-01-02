"""Compare printed witnesses in the source and proofs to the exact tables."""
from pathlib import Path
import csv,json,re
from decimal import Decimal,localcontext
from figure import draw
from extrema import extrema
from pc_limit import limit_pc
from verify_timing import validate_printed_ratio,PRINTED_FULL_NUMERATOR,PRINTED_FULL_DENOMINATOR
ROOT=Path(__file__).resolve().parents[1]
def read(name):return (ROOT/name).read_text(encoding='utf-8')
def obj(name):return json.loads(read('data/'+name+'.json'))
def rows(name):
    return list(csv.DictReader(read('data/'+name+'.tsv').splitlines(),delimiter='\t'))
def fmt(n):return f'{int(n):,}'
def plain(s):
    return re.sub(r'\\gstbold\{([^{}]*)\}',r'\1',s.replace('**','').replace('{,}',','))
def check(text,tex=False):
    t=plain(text)
    if tex:t=re.sub(r' *& *',' & ',t)
    def insist(*items):
        for item in items:
            if str(item) not in t:raise ValueError('Missing witness '+str(item))
    def table(values):
        separator=' & ' if tex else ' | '
        insist(separator.join(map(str,values)))
    report=obj('ranges')['reports']
    assert len(report)==6
    for i,r in enumerate(report):
        v=[r['blocks'],r['max_candidates'],r['min_candidates']]
        with localcontext() as c:
            c.prec=260
            for k in ['maximum','minimum']:
                (hit,)=r[k]
                v.append(format(Decimal(hit['A'])/(hit['H']**2),'.12f'))
                if i==5:
                    h=str(hit['H'])
                    if tex and k=='maximum':
                        insist(h[:48],h[48:])
                    else:insist(h)
        table(v)
    w=obj('checks')['crossing']
    insist(fmt(w['first_strict_record']),fmt(w['previous_A']),fmt(w['previous_H']),*w['block'],
           *(z['cross'] for z in w['witnesses']))
    peak=next(r for r in rows('interval_extrema') if int(r['q'])==w['block'][1])
    insist(fmt(peak['max_H']),r'K(56)=2021',r'K(55)=1985',r'2^{21315}',r'146!/2^{73}',
           r'\binom{74}{2}=2701','3C+C/10585',r'3\nu+6=372',r'2q+12=122',r'\binom{374}{2}=69,751',
           '69,751','279,004','12,096','4,788','1,558,477','13,474,608,791','57,571,815',
           '552,875','796,140','127,427','2,134','148,779,427,848,164',obj('expanded')['sha256'],
           '0009-0003-9273-9813','10.5281/zenodo.24784807','SD Lab LLC')
    for r in rows('rank_windows'):
        table([fmt(r['arms']),fmt(int(r['arms'])-4),fmt(r['candidate_span']),
               r['candidate_rank'],r['span_two_rank'],r['strict_prefix']])
    cert=obj('ray56')
    for Q in cert['quadrants']:
        for i,s in enumerate(Q['signs']):
            table(['$(%s,%s)$'%tuple(Q['pos']),['$+$','$-$'][i],fmt(s['pos']),fmt(s['zero']),s['neg']])
    sm=cert['small']
    insist(fmt(sm['signRows']-sm['translated']),sm['translated'],sm['endpointZero'])
    families=rows('families')
    keys=('arcs','profiles','positive','zero')
    for row in families:table([fmt(row[k]) for k in keys])
    table([fmt(sum(int(r[k]) for r in families)) for k in keys])
    num,den=obj('pools')['ratio']
    insist(r'\frac{'+num+'}{'+den+'}',r'(4,120),(5,1800),(6,2304)',r'(2,-12),(3,-48)')
    assert [int(num),int(den)]==[PRINTED_FULL_NUMERATOR,PRINTED_FULL_DENOMINATOR]
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    tex,en,ja,zen=[read(n) for n in ['source/paper.tex','PROOF_en.md','PROOF_ja.md','ZENODO.txt']]
    assert draw()==read('source/curve.tex')
    assert zen.splitlines()[1] in tex and zen.splitlines()[1] in en
    assert zen.splitlines()[4]=='10.5281/zenodo.24784807'
    assert 'Affiliation: SD Lab LLC' in zen and '2026-12-05' in zen
    assert '5 December 2026' in tex
    refs=[s for s in zen.splitlines() if re.match(r'^\[\d+\] ',s)]
    assert len(refs)==7
    url='https://doi.org/10.1112/S0025579300000644'
    for i,r in enumerate(refs,1):
        assert r.startswith(f'[{i}] ')
        if i==3: assert r.endswith(url)
        else: assert re.search(r'Okino, K\. .*Zenodo\. DOI 10\.5281/zenodo\.\d{8}$',r)
        assert r[4:].replace(url,r'\href{'+url+'}{'+url+'}') in tex
        assert all(r.replace(url,'['+url+']('+url+')') in t for t in (ja,en))
    assert extrema(3,5,8,14,5,7)[:2]==([5,6],[7])
    assert extrema(16,21,79,427,21,78)==([34],[21],{34,35,36},{21,35,36,78})
    pools=obj('pools')
    validate_printed_ratio(int(pools['full']),int(pools['C']))
    try:validate_printed_ratio(int(pools['full'])+1,int(pools['C']))
    except ValueError:pass
    else:raise AssertionError('Perturbed ratio accepted')
    controls=0
    for text,is_tex in [(tex,True),(en,False),(ja,False)]:
        check(text,is_tex)
        for key in ['173018892558027058807686596','36.564042145870','K(56)=2021','50,083','(6,2304)',
                    '1,558,477','27,057,888',obj('expanded')['sha256'],pools['ratio'][0]]:
            assert key in text
            try:check(text.replace(key,'X'),is_tex)
            except ValueError:controls+=1
            else:raise ValueError('Undetected change to '+key)
    print('PASS: figure, extrema, crossing, rank, pool, seven references and metadata.')
    print('Rejected',controls,'altered document witnesses and one perturbed full-pool ratio.')
if __name__=='__main__':main()
