import itertools as it
from functools import lru_cache
from collections import Counter
orders=[''.join(p) for p in it.permutations('ABCD')]
def hits(o):
    u,v,w=o[0],''.join(sorted(o[:2])),''.join(sorted(o[:3]))
    return (u=='C',u=='A',v=='AC',v=='AB',v in ['AD','BC'],w=='ABC',w=='ACD')
orders.sort(key=lambda o:(sum(hits(o)),hits(o)[2],o))
matrix=list(map(hits,orders))
left=[[any(row[j] for row in matrix[i:]) for j in range(7)] for i in range(25)]
def dp(n):
    a=max(min(2*i,n-i) for i in range(n+1))
    b=max(min(i,2*j,3*(n-i-j)) for i in range(n+1) for j in range(n-i+1))
    @lru_cache(None)
    def solve(i,n,t):
        if n==0:return ((0,1),) if not any(t) else ()
        if i==24 or any(d and not seen for d,seen in zip(t,left[i])):return ()
        req=(t[0]+t[1],t[2]+t[3]+t[4],t[5]+t[6])
        if max(req)>n:return ()
        hit=matrix[i]
        # Remaining tickets must cover each target even if every future ticket can help.
        upper=min([n]+[n-need for need,bit in zip(t,hit) if not bit]+[n-s for s,h in zip(req,[any(hit[:2]),any(hit[2:5]),any(hit[5:])]) if not h])
        lower=max([0]+[need for need,avail in zip(t,left[i+1]) if not avail])
        acc=Counter()
        for m in range(lower,upper+1):
            tt=tuple(max(0,d-m*h) for d,h in zip(t,hit))
            for size,x in solve(i+1,n-m,tt):acc[size+int(m>0)]+=x
        return tuple(acc.items())
    result=dict(solve(0,n,(a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2)))
    solve.cache_clear()
    return result
from budget import cap
from fractions import Fraction as F
from pathlib import Path
from math import comb
import sys,json
R=Path(__file__).resolve().parent
def ratios(k):
    # Membership cells for exclusive and shared B and E coordinates. G cancels.
    bi=comb(k+2,2);ei=comb(k+3,3)
    b=[(k+1)**3-comb(k+2,3)-bi,comb(k+4,4)-bi,bi]
    e=[comb(k+6,6)-ei,(k+1)*(k+2)*(k+3)*(3*k+4)//24-ei,ei]
    def size(T):
        return sum(b[i]*e[j] for i in range(3) for j in range(3)
            if any((i==2 or i==p//2) and (j==2 or j==p%2) for p in T))
    out={}
    for r in range(1,5):
        table={''.join('ABCD'[j] for j in t):size(t) for t in it.combinations(range(4),r)}
        for t,z in table.items():out[t]=F(z,max(table.values()))
    return out
def main():
    cap();db=json.loads((R/'data/tickets133.json').read_bytes())
    assert db['version']=='v2.133' and db['doi']=='10.5281/zenodo.24938456' and db['date']=='2026-12-09'
    assert len(db['residues'])==33 and len(db['small'])==46
    targets=[[F(35,54),F(1)],[F(7,8),F(35,36),F(1)],[F(2464793,2512451),F(1,1)],[F(1)]]
    ks=[[24,3],[6,2,1],[2,26]]
    wanted=[[{'C'},{'A'}],[{'AC'},{'AB'},{'AD','BC'}],[{'ABC'},{'ACD'}]]
    for k in range(1,1001):
        rr=ratios(k)
        for r,ts in enumerate(targets,1):
            for j,t in enumerate(ts):
                W={s for s,x in rr.items() if len(s)==r and x>=t}
                if r==4:assert W=={'ABCD'};continue
                if k==ks[r-1][j]:assert W==wanted[r-1][j]
                assert any(g<=W for g in wanted[r-1][:j+1])
    assert db['signature']=={o:list(map(int,hits(o))) for o in orders}
    assert db['core']==sorted(o for o in orders if sum(hits(o))==3)
    assert db['b_mod_11']==[max(min(i,2*j,3*(n-i-j)) for i in range(n+1) for j in range(n-i+1)) for n in range(11)]
    recorded=0;exception=[];hist_exception=[];results=[]
    for n in range(1,133):
        actual=dp(n);recorded+=sum(actual.values())
        m,i=divmod(n-1,33)
        v=db['residues'][i]
        assert v['r']==i+1
        def val(row):return sum(c*m**j for j,c in enumerate(row))
        h=[actual.get(j,0) for j in range(11)]
        assert max(actual)<=10
        if val(v['total_coefficients'])!=sum(h):exception.append(n)
        if h!=list(map(val,v['support_coefficients'])):hist_exception.append(n)
        if n<=46:
            row=db['small'][n-1];x=row['one_minimum_law']
            assert row['N']==n and h==row['support_counts'] and sum(h)==row['total']
            assert row['minimum_support']==min(actual)==len(x)
            assert set(x)<=set(orders) and sum(x.values())==n and min(x.values())>0
            c,a,z,y,d,r,t=[sum(m*hits(o)[j] for o,m in x.items()) for j in range(7)]
            assert min(c,2*a)==min(r,2*t)==2*n//3
            assert min(z,2*y,3*d)==max(min(i,2*j,3*(n-i-j)) for i in range(n+1) for j in range(n-i+1))
        if n<=57:
            fixed=dict(zip(db['universal_orders'],db['base_rule_1_to_57'][n-1]))
            assert len(fixed)==5 and sum(fixed.values())==n and min(fixed.values())>=0
            assert sum(v>0 for v in fixed.values())==min(actual)
            c,a,z,y,d,r,t=[sum(m*hits(o)[j] for o,m in fixed.items()) for j in range(7)]
            assert min(c,2*a)==min(r,2*t)==2*n//3
            assert min(z,2*y,3*d)==max(min(i,2*j,3*(n-i-j)) for i in range(n+1) for j in range(n-i+1))
        if n>=25:assert min(actual)==5
        results.append(dict(N=n,total=sum(h),support=h))
    assert exception==db['total_exceptions']==[1,2,4,5,7,13]
    assert hist_exception==db['support_exceptions'] and max(hist_exception)==46
    assert recorded==db['laws_enumerated']==72363
    print('PASS 15,000 coverage ratios, 7 exact witness sets, 8,000 endpoint inclusions')
    print('PASS direct 24-column DP, N=1..132, all support histograms, total laws',recorded)
    print('PASS minimum laws supplied for N=1..46 and exact exceptions to both polynomial formulas')
    return results
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    b=(json.dumps(main(),separators=(',',':'))+'\n').encode()
    f=R/'data/dp133.json'
    if sys.argv[1:]==['--write']:f.write_bytes(b)
    else:assert f.read_bytes()==b
