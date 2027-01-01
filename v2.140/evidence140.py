"""Check outputs, provenance, receipt hashes and all major claims in the study."""
from budget import ROOT,cap,BUDGET
from hashlib import sha256
from collections import Counter
from math import comb
import json,re,sys
def load(p):return json.loads((ROOT/p).read_bytes())
def sha(p):return sha256((ROOT/p).read_bytes()).hexdigest()
def main():
    cap()
    source=load('SOURCE140.json')
    assert len(source['inherited_files'])==22 and len(source['adapted'])==11
    for a in source['inherited_files']:assert sha(a['destination'])==a['sha256']
    for k,a in source['adapted'].items():assert sha(k)==a['sha256']
    files='exits140.py local140.py polynomial140.py tail140.py gaps140.py compare140.py boundary140.py ray90.mjs pool215.mjs weights215.py rotation140.py expanded215.mjs decode215.py'.split()
    for f in files:
        stem=f.split('.')[0]
        o=load('checks/'+stem+'.json')
        assert o['exit_code']==0 and 0<o['max_child_rss_so_far_bytes']<BUDGET and o['elapsed']>0
        assert o['argv']==(['node','--max-old-space-size=4096'] if f.endswith('.mjs') else ['python','-B','-X','utf8'])+[f]+([] if f=='ray90.mjs' else ['--write'])
        assert o['stdout_sha256']==sha('checks/'+stem+'.log')
        inp={f,'budget.py',*[p.relative_to(ROOT).as_posix() for p in (ROOT/'continuation').glob('*.*')],*[p.relative_to(ROOT).as_posix() for p in (ROOT/'inherited').glob('*.py')]}
        assert o['inputs']=={p:sha(p) for p in inp}
    a=load('data/exits140.json');assert [sum(r[1] for r in b['residues']) for b in a['blocks']]==[400]+10*[260]
    assert a['max_excess']==6 and a['movable_checked']==327766
    ts=load('data/templates140.json');assert len(ts)==1208
    assert all(not any(x.startswith('+') for x in t['moves']) for t in ts if t['r']==32)
    assert all(t['h']==t['excess']==0 for t in ts if t['r']==33)
    h=Counter((t['p_positive'],t['l_positive'],t['h']) for t in ts)
    assert [[h[p,l,i] for i in [-1,0,1]] for p,l in [(0,0),(1,0),(0,1),(1,1)]]==[[0,255,42],[23,238,42],[22,237,42],[31,234,42]]
    z=load('data/sharp140.json')
    assert len(z['degree1'])==len(z['from_degree2_offsets'])==227
    assert sorted((r,t,p-1,l) for r,t,p,l in z['degree1'])==sorted(map(tuple,z['from_degree2_offsets']))
    assert load('data/tail140.json')['summary']==[['A',302,227,-1,2,1,128],['B',332,233,-1,2,1,128]]
    g=load('data/gaps140.json');assert [v['Q'] for v in g['examples333']]==[1,20,40,180]
    assert g['block10_through_180'][-2:]==[[162,1],[180,227]]
    c=load('data/compare140.json')
    assert c['distance_graph']['high_equalities']==10*[460]
    assert c['raw']['minima']==[400,260,260,260]
    x=load('data/polynomials140.json');assert len(x['linear'])==21 and sum(y[2] for y in x['linear'])==593
    assert all(a+10*b<=162 for a,b,_ in x['linear'])
    assert x['billion']['quotient']==32*comb(10**9,5)
    u=Counter(tuple(f['newton']) for f in load('data/families140.json') if f['degree']==2)
    assert len(u)==43 and sum(u.values())==900 and u[0,22,64]==2
    assert all(a+3*b+3*c<258 and b+3*c<=214 and c<=64 for a,b,c in u if (a,b,c)!=(0,22,64))
    assert 32*26**2-10*26==21372>8*comb(26,3)==20800
    assert 32*27**2-10*27==23058<8*comb(27,3)==23400<2**27
    print('PASS 43 quadratic forms, maximum 22m + 64 C(m,2), sharp transition at 27')
    a=load('data/ray90.json');assert a==load('checks/ray90.log')
    assert [a[f] for f in ('q','base','adjacentPairs','degreeBound')]==[89,1629,89,190]
    assert [v['pos'] for v in a['quadrants']]==[[0,600],[1200,-190]]
    assert [s['edgeMin'] for s in a['quadrants'][0]['signs']]==[89,90]
    signs=[s for v in a['quadrants'] for s in v['signs']]
    assert len(signs)==4 and all(s['neg']==0 and s['first'] is None and s['pos']+s['zero']==comb(578,2) for s in signs)
    v=a['small'];assert v['signRows']==4788 and v['posBase']==[2394]*2 and not v['neg'] and not v['fail']
    q=load('data/spans90.json');assert q['total']==sum(u['spans'] for u in q['rows'])==22785
    assert all(u['direct_sha256']==u['moments_sha256'] for u in q['rows'])
    assert [u['candidate_rank'] for u in load('data/rank90.json')]==[91]*3+[90]*4
    s=load('data/expanded215.json');assert s==load('data/decoded215.json')
    assert (s['size_bytes'],s['lines_excluding_header'])==(99663002160,264603510)
    assert s['sha256']=='3c6011dda630bd94e625385c1b205d9dc7ee5ae88833a338d4bfa6acdf892398'
    parts=s['parts'];assert len(parts)==24 and sum(v[2] for v in parts)==s['size_bytes'] and max(v[2] for v in parts)==4240194759
    for i,(u,v,b,h) in enumerate(parts):assert (u,v)==(9*i,min(9*i+8,214)) and b<BUDGET and re.fullmatch('[0-9a-f]{64}',h)
    for stem in ('expanded215','decode215'):
        text=(ROOT/('checks/'+stem+'.log')).read_text()
        assert all(h in text for h in [s['sha256']]+[a[3] for a in parts])
    p=load('data/pool215.json')
    assert p['compressed_sha256']==sha('data/timing215_profiles.tsv')
    assert p['integerEntries']==4905522 and p['summary']['nonzero']==258144347 and p['zero']==6459163
    assert load('data/rotation140.json')['start_arc_pairs']==9845925
    print('PASS 13 receipts, 22 inherited members, 11 adaptations, sharp lists and streams')
    print('Newton signs',*[sum(s[k] for s in signs) for k in ('pos','zero','neg')],'small translated',a['small']['translated'])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
