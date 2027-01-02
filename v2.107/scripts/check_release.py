"""Check the two proofs, TeX source, figure, metadata and printed integer witnesses."""
from pathlib import Path
import csv, json, re
from pc_limit import limit_pc
from witness import plot,verify
from records import prev, F
from support import alternate

ROOT=Path(__file__).resolve().parents[1]
def read(name):return (ROOT/name).read_text(encoding='utf-8')
def obj(name):return json.loads(read('data/'+name+'.json'))
def rows(name):return list(csv.DictReader(read('data/'+name+'.tsv').splitlines(),delimiter='\t'))
def fmt(n):return f'{int(n):,}'

def verify_runs():
    reports=obj('records')
    raw=rows('runs')
    assert len(raw)==18
    assert [(r['high']['run_count'],r['low']['run_count']) for r in reports]==[(5,4),(5,4),(7,4),(8,5),(8,9),(9,9)]
    for report in reports:
        assert report['L']==1000
        for k in ['low','high']:
            intervals=[[int(z['first']),min(report['R'],int(z['last']))] for z in raw if z['direction']==k and int(z['first'])<=report['R']]
            assert intervals==report[k]['runs']
            assert sum(b-a+1 for a,b in intervals)==report[k]['count']
    cv=prev.bracket()[-1]
    blocks=[];T=0
    for p,q,Q in prev.blocks(cv):
        blocks.append((p,q,Q,T))
        T+=alternate(Q-1,p,q,Q)
    assert len(blocks)==223 and sum(Q>1000 for p,q,Q,T in blocks)==217
    def A(h):
        p,q,Q,T=next(t for t in blocks if t[1]<=h<t[2])
        return T+alternate(h,p,q,Q)
    def B(h):return F(A(h),h*h)
    levels=dict(high=B(1000),low=B(1000))
    for z in raw:
        k=z['direction'];a,b=int(z['first']),int(z['last'])
        assert int(z['q'])<=a<=b<int(z['Q']) and b-a+1==int(z['count'])
        assert any(q==int(z['q']) and Q==int(z['Q']) for p,q,Q,T in blocks)
        mult=1 if k=='high' else -1
        assert mult*B(a-1)<=mult*levels[k]<mult*B(a)<=mult*B(b)
        assert mult*B(b+1)<=mult*B(b)
        levels[k]=B(b)
    assert A(1125630)==6348599859901
    t=22482508484788
    assert B(t-1)<B(t)<B(t+1)
    assert reports[-1]['high']['runs'][5]==[18702832007848,32564639641307]
    assert 32564639641307-18702832007848+1==13861807633460
    print('All 18 intervals, endpoint comparisons, six clipped reports and the long run agree.')

def check(text,tex=False):
    t=re.sub(r'\\gstbold\{([^{}]*)\}',r'\1',text.replace('**','').replace('{,}',','))
    sep=' & ' if tex else ' | '
    if tex:t=re.sub(r' *& *',' & ',t)
    def need(*args):
        for x in args:
            if str(x) not in t:raise ValueError('Missing printed value '+str(x))
    def tab(*v):need(sep.join(map(str,v)))
    need('10.5281/zenodo.24784830','0009-0003-9273-9813','SD Lab LLC','K(57)=2057','K(56)=2021',
         '1,488','1,493','1,501','1,552','1,494','1,614','2,710','1,098',
         '18,702,832,007,848','32,564,639,641,307','13,861,807,633,460',
         '127,427','10,153,449','2,656','2,069','12,312','288,040','4,788','3,821','967','198',
         r'\binom{380}{2}=72,010',r'2q+12=124',r'3\nu+6=378',r'2^{21903}',r'148!/2^{74}',
         r'\binom{75}{2}=2775',r'3C+C/10878','1,623,375','60,780,825','14,468,571,267',
         obj('expanded')['sha256'],*obj('pools')['ratio'])
    for z in obj('rank57')['rows']:
        tab(fmt(z['arms']),fmt(z['arms']-4),fmt(z['candidate_span']),z['candidate_rank'],z['span_two_rank'],z['strict_prefix'])
    for g in obj('ray57')['quadrants']:
        for sign,z in zip(['+','-'],g['signs']):
            tab('$(%d,%d)$'%tuple(g['pos']),'$'+sign+'$',fmt(z['pos']),fmt(z['zero']),0)
    for row in rows('families'):
        tab(*(fmt(row[k]) for k in ['arcs','profiles','positive','zero']))
    tab('21,903','585','58,655,211','2,125,614')
    for x in obj('records'):
        tab(x['high']['run_count'],x['low']['run_count'])
    result=obj('records')[-1]
    h=str(result['high']['count'])
    need(h[:48],h[48:],result['low']['count'])
    if not tex:
        for k,label in zip(['high','low'],['上','下'] if '生成構造理論' in text else ['Upper','Lower']):
            for a,b in result[k]['runs']:tab(label,f'`{a}`',f'`{b}`')
    for citation in read('ZENODO.txt').split('\nReferences\n')[1].strip().split('\n\n'):
        need(citation[4:])

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    verify_runs()
    for name in ['PROOF_en.md','PROOF_ja.md','source/paper.tex']:
        check(read(name),name.endswith('.tex'))
        print('Checked',name)
    assert plot(verify())==read('source/witness.tex')
    z=read('ZENODO.txt')
    assert z.splitlines()[1]==read('PROOF_en.md').splitlines()[0][2:]
    assert z.splitlines()[1] in read('source/paper.tex')
    assert len(z.split('\nReferences\n')[1].strip().split('\n\n'))==7
    assert (ROOT/'GST_v2.107_EN.pdf').read_bytes().startswith(b'%PDF-')
    print('PASS: metadata, source, proofs, figure and numerical witnesses.')
