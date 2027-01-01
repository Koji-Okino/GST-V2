"""Query degree counts or a clipped address. Use only the small new tables."""
from budget import cap,ROOT
import sys,json
from collections import Counter
from fractions import Fraction
from math import comb
from solve138 import put

def census(j,m=None):
    if j<0:raise ValueError('Need j >= 0')
    if m is not None and m<=j:raise ValueError('Need m > j')
    a=dict(degree=j,starts=307*j+286 if j else 300,total_forms=18*j+7 if j>=2 else (21 if j else 4),
           by_spare_forms=25*j+12 if j>=2 else (33 if j else 8),
           top_two_ambiguities=int(j>=5 and j%5==0))
    if j>=2:
        a.update(total_forms_with_1_2_3_profiles=[13*j+3,3*j+3,2*j+1],
                 multiplicity_table={1:6*j+4,2:4*j,3:j,4:1,5:2*j-1,6:j-1,10:1,12:j-1,13:1,20:1,42:j-1,44:1,47:1,62:j-1,64:1,138:1,158:j-1,227:1})
        if m is not None:
            u=Fraction(j,2*(m-j+1));tab=Counter()
            for b,c,n in [(1,0,227),(1,2,47),(1,3,1),(2,0,20),(2,2,1),(2,4,4),(3,0,1)]:tab[b+c*u]+=n
            a.update(m=m,unit='2^j C(m,j)',first_301=[[str(q),n] for q,n in sorted(tab.items())],
                     next_62=str(2*j+(j-1)*u))
    return a

def describe(r,t,p,l):
    if min(p,l)<0:raise ValueError('Need nonnegative counts')
    tab=json.loads((ROOT/'data/addresses141.json').read_bytes())['rows']
    a=next((row for row in tab if row[:4]==[r,t,min(p,3),min(l,3)]),None)
    if a is None:raise ValueError('No below-cap family')
    x,y=p+a[4],l+a[5];j=x+y
    v=Counter()
    for i,k,c,n in a[6]:v[i,k]+=n
    code=[v[b] for b in [(0,0),(0,1),(1,-1),(1,0),(1,1)]]
    group=0 if not y else 2 if not x else 1
    z=dict(address=[r,t,p,l],j=j,from_block=j+1,x=x,y=y,terms_R_m=[[x-i-k,y+k,c,n] for i,k,c,n in a[6]])
    if j>=2:
        rows=json.loads((ROOT/'data/catalog141.json').read_bytes())['groups'][group]
        def restrict(L):return [q for q in L if x>=q[0]+q[1] and y>=-q[1]]
        row,=[z for z in rows if restrict(z['terms'])==[[i,k,n] for (i,k),n in sorted(v.items())]]
        mult,=[n for n,w in row['profiles'] if restrict(w)==a[6]]
        z.update(catalog_code=row['code'],multiplicity=row['multiplicity'],profile_multiplicity=mult)
    return z
def test():
    from polynomial140 import query,templates
    examples=[query(*a) for a in [(13,2,0,4,6),(13,6,1,4,6),(25,1,7,1,48),(29,0,7,0,48)]]
    assert [v['quotient'] for v in examples]==[73930,71940,2061614016000,2061614016000]
    assert examples[0]['newton'][-2:]==examples[1]['newton'][-2:]
    huge=describe(3,0,10**9,0)
    assert huge['j']==10**9 and huge['multiplicity']==227
    d=census(10**9,3*10**9-1)
    assert d['total_forms']==18000000007 and d['by_spare_forms']==25000000012
    for j in (2,3,5,8,1000,10**9):
        for m in [j+1,2*j-1,3*j-1,5*j]:
            u=census(j,m)
            assert sum(u['multiplicity_table'].values())==u['total_forms']
            assert sum(k*v for k,v in u['multiplicity_table'].items())==u['starts']
            assert sum(k for s,k in u['first_301'])==301
    put('examples141.json',dict(examples=examples,large_address=huge,billion=d))
    print('PASS 211-ticket pair, degree-eight coincidence, billion-degree census and address')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    if sys.argv[1:] in ([],['--write']):test()
    else:
        args=list(map(int,sys.argv[1:]))
        if len(args) not in (1,2,4):raise ValueError('Use j [m] or r type p ell')
        print(json.dumps((census if len(args)<4 else describe)(*args),indent=2))
