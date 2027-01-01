"""Publish all finite certificates and verify the exceptional support polynomials."""
import sys,json,io,csv
from collections import Counter
from budget import cap,ROOT
from tickets133 import UNIVERSAL,templates,requirements,slack,parts,HITS,families,poly_histogram,ticket_rule
D=ROOT/'data'
def save(name,rows):
    f=io.StringIO(newline='')
    csv.writer(f,lineterminator='\n').writerows(rows)
    raw=f.getvalue().encode('ascii')
    if sys.argv[1:]==['--write']:(D/name).write_bytes(raw)
    else:assert raw==(D/name).read_bytes(),name
def main():
    db=json.loads((D/'tickets133.json').read_bytes())
    dp=json.loads((D/'dp133.json').read_bytes())
    co=[['r','support','valid_from_N','c0','c1','c2']]
    sm=[['N','total','minimum_support']+['support_'+str(i) for i in range(1,11)]+UNIVERSAL]
    tb=[['r','v','w','outside','h','e_C','e_A','e_AC','e_AB','e_diag','e_ABC','e_ACD','y','S','L','J','R0']]
    for x in db['small']:
        n=x['N']
        sm.append([n,x['total'],x['minimum_support']]+x['support_counts'][1:]+ticket_rule(n))
    for row in db['residues']:
        r=row['r'];v,w=slack(r)
        co.append([r,'all',14]+row['total_coefficients'])
        co.extend([r,i,47]+z for i,z in enumerate(row['support_coefficients']) if i)
        for (H,shift),(U,*vals) in zip(templates(v,w),families(r),strict=True):
            assert H==U
            e=[t+sum(HITS[o][i] for o in H) for i,t in enumerate(shift)]
            assert min(e)>=0
            tb.append([r,v,w,' '.join(H),len(set(H)),*e,*vals])
    assert len(tb)==1082 and len(co)==364 and len(sm)==47
    save('small133.csv',sm);save('quasipolynomials133.csv',co);save('templates133.csv',tb)
    print('PASS 1081 residue cases, 363 polynomial rows, 46 small rows')
    raw=Counter()
    for H,y,S,L,J,R in families(13):
        assert S>=-2 and min(y,J)>=0
        for p,l,u in parts(S,3):
            raw[L+2*u+l<0,R+p+l<0]+=1
    assert raw=={(False,False):922,(True,False):2,(False,True):12}
    print('PASS N=13 before sign restrictions 936, rejected in row 5 only: 2, row 7 only: 12')
    cases={}
    for n in range(25,58):
        zeros=[]
        for H,y,S,L,J,R in families(n):
            assert min(y,L,J,R)>0 and S>=0
            if S==0:zeros.append(H)
        if zeros:
            assert sorted(zeros)==[('ADBC',),('ADBC','BCAD'),('ADBC','DACB')]
            cases[n]=zeros
        delta=[i-j for i,j in zip(dp[n-1]['support'],poly_histogram(n))]
        assert delta==([0]*5+[1,-1,-3,5,-2,0] if zeros else [0]*11)
    assert list(cases)==[25,28,31,34,40,46]
    print('PASS S=0 outside multisets and support corrections at',list(cases))
    for r in range(1,34):
        a=[x for x in tb[1:] if x[0]==r]
        assert len(a)==db['residues'][r-1]['templates']
        for n in (r,r+33,r+66,r+99):
            z=(n-r)//33
            v=[tuple(a0+z*d for a0,d in zip(x[-5:],(9,2,5,9,4))) for x in a]
            assert v==[x[1:] for x in families(n)]
    print('PASS translation by 33 for all recorded residue cases through N=132')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write']);main()
