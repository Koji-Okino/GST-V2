"""Derive all six class counts from the type data and the two exceptional components."""
from budget import cap,ROOT
from collections import Counter
import json,sys
D=ROOT/'data'
def load(name):return json.loads((D/name).read_bytes())
def evalrow(co,m):return sum(v*m**i for i,v in enumerate(co))
def make():
    poly=load('isolation137.json');restart=load('restart137.json')
    out=[]
    for r,row in enumerate(poly['coefficients'],1):
        u=[0,0,0]
        for t in poly['types']:
            if t['residue']!=r or not t['up']:continue
            if set(t['removable'])&(set(t['outside'])|{'ABCD','CABD','CADB','CBAD'}):continue
            q=3-len(t['forced_triangle_zero']);s=t['S']
            co=[[0,0,0],[1,0,0],[s+1,2,0],[(s+1)*(s+2)//2,2*s+3,2]][q]
            u=[x+y for x,y in zip(u,co)]
        one=u.copy()
        one[0]+={7:-4,9:-1,10:7}.get(r,0)
        two=[3*int(r==9),0,0];three=[int(r==8),0,0];four=[4*int(r==7),0,0]
        iso=row['isolated'];tot=row['total']
        zero=[a-sum(b) for a,*b in zip(tot,iso,one,two,three,four)]
        out.append(dict(r=r,total=tot,isolated=iso,zero=zero,one=one,two=two,three=three,four=four,up_only=u))
    fields=['zero','one','two','three','four','isolated']
    ex=[]
    for n,*vals in restart['histograms'][1:]:
        m,i=divmod(n-1,33)
        predicted=[evalrow(out[i][k],m) for k in fields]
        if predicted!=vals:ex.append(dict(n=n,actual=vals,polynomial=predicted))
    assert all(e['n']<=13 for e in ex)
    lead=[sum(row[k][2] for row in out) for k in fields]
    assert sum(lead)==2162
    print('PASS exact class counts. Exceptions:',[e['n'] for e in ex], 'leading sums:',lead)
    return dict(fields=fields,convention='N=33*m+r, 1<=r<=33. Arrays in ascending powers of m. Use actual rows at exceptions.',coefficients=out,histogram_exceptions=ex,leading_sums=lead)
def query(n):
    if n<1:raise ValueError('Positive N required')
    d=load('counts137.json');m,i=divmod(n-1,33)
    a=next((e['actual'] for e in d['histogram_exceptions'] if e['n']==n),None)
    return dict(zip(d['fields'],a or [evalrow(d['coefficients'][i][k],m) for k in d['fields']]))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    if sys.argv[1:2]==['--tickets']:print(query(int(sys.argv[2])))
    else:
        assert sys.argv[1:] in ([],['--write'])
        raw=(json.dumps(make(),indent=2)+'\n').encode('ascii');p=D/'counts137.json'
        if '--write' in sys.argv:p.write_bytes(raw)
        else:assert p.read_bytes()==raw
