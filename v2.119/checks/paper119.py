"""Replay representative answers and the minimizer and cut tables printed in the paper."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from fractions import Fraction
import sys, json
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from mix116 import Q,classes,limit_pc
from count_code import history,choose,advance
from periods113 import phase

def prefix(s,r=1003944):
    rev=[]
    while s>1:
        q,t=divmod(r,s)
        rev.append(q)
        s,r=t,s
    if (s,r)!=(1,5):return None
    return [5]+rev[::-1]

def truths():
    theta=Fraction(-1511149059517,1422588648)
    actual={}
    for z in (-3,-2,-1):
        low=(354*z-theta)*1416
        start=-(-low.numerator//low.denominator)
        for s in range(max(start,1),min(start+1416,1003944)):
            v=prefix(s)
            if v:actual[s]=history(v)
    assert len(actual)==70 and set(actual)=={s for g in classes for s in g}
    assert len(Q)==122 and len(classes)==42
    checked=0
    for i,g in enumerate(classes):
        for s in g:
            h=actual[s]
            assert h[:2]==(s,1003944)
            z=phase(h)
            assert (z['B'],z['a'],z['phase']%354)==(354,1,0)
            def interval(c):return choose(*advance(*h,c),1)
            for item in Q:
                c=item['c']
                l,r=interval(c)
                if item['kind']=='D':
                    a,b=interval(c+1)
                    ans=str(b-a-r+l)
                elif item['kind']=='w':ans=str(r-l+1)
                else:ans=f'{l},{r}'
                assert ans==item['answers'][i],(s,c,ans,item['answers'][i])
                checked+=1
    assert checked==8540
    print('PASS: 70 histories from the phase inequality, 70 phase checks, 8540 representative answers.')

def paper():
    obj=json.loads((ROOT/'data/optimal119.json').read_bytes())
    assert obj['forced_indices']==[1060,2123,2477,2831,3185,3893,4601,6725,7433,8849,13451,23009,63011]
    pairs=[(85,93),(99,100),(101,102),(103,104)]
    assert [[Q[q]['c'] for q in pair] for pair in pairs]==[[705,3539],[5177,5309],[5413,5663],[5860,6017]]
    counts=[];cuts=0;differences=set()
    for p in obj['palettes']:
        ids=set(p['queries'])
        A,B,C,D=[next(iter(ids&set(t))) for t in pairs]
        J=min(ids&{100,102,104})
        for c0,qs in [(1,[89,90,86,92,A,94,97,J,108,110,113,117]),
                      (14,[97,B,C,D,106,108,113,117,120,89,90,91,92,86,94,97,J,106,108,110,117,120]),
                      (37,[89,86,91,92,94])]:
            for c,q in enumerate(qs,c0):
                def works(j):
                    a=Q[j]['answers']
                    return set(a[:c]).isdisjoint(a[c:])
                assert q in ids and works(q)
                if next(j for j in sorted(ids) if works(j))!=q:differences.add(c)
                cuts+=1
        hist=Counter(sum(Q[q]['answers'][i]!=Q[q]['answers'][j] for q in ids)
                     for i,j in combinations(range(42),2))
        assert sum(hist.values())==861 and min(hist)==1 and max(hist)==17
        counts.append(hist[1])
    assert len(counts)==14 and (min(counts),max(counts))==(29,31)
    assert cuts==546 and differences=={33,40}
    print('PASS: 546 printed cut witnesses; differences from first-valid choice only at 33 and 40.')
    print('Pairs at distance one in repertoire order:',counts)
    assert obj['tables'][:5]==[dict(k=k,length=17*k,count=sum(row),support17_to21=row)
        for k,row in enumerate([[14,0,0,0,0],[14,25,21,8,1],[14,50,78,58,16],
                                 [14,75,171,187,78],[14,100,300,432,240]],1)]
    for s in (2398,2399,2425,2426,2427,2428,10**20,10**20+1):
        for sign in range(2):
            p=68+sign
            a=p+((s-p)%2)
            assert a in (68,69,70) and (s-a)//2>=600
            assert (s+a)//2==(s+p+1)//2
    tex=(ROOT/'GST_v2.119_EN.tex').read_text(encoding='utf-8')
    assert tex.count(r'\bmod 173')>=3 and 'P=f(169,d)' in tex
    for file in ('GST_v2.119_EN.tex','PROOF_en.md','PROOF_ja.md','ZENODO.txt','README.md'):
        assert '10.5281/zenodo.24860215' in (ROOT/file).read_text(encoding='utf-8')
    print('PASS: index and support tables, parity examples, rotation, fixed factor and DOI.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    limit_pc()
    truths()
    paper()
