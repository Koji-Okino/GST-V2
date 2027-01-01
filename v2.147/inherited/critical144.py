"""Exact power-basis certificates for the selected two-code comparison.

All arithmetic is integer. Coefficients represent (y+2)! times the reduced
comparison at m=j+1+b, in increasing powers of b. Descartes bounds all real
roots b>0, with multiplicity. Strict opposite adjacent samples then locate
every integer sign change and exclude all integer ties.
"""
from budget import cap,ROOT
from hashlib import sha256
import json,sys,time
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
from math import factorial

def add(a,b):
 out=a+[0]*max(0,len(b)-len(a))
 for i,v in enumerate(b):out[i]+=v
 return out

def lin(a,slope,constant):
 out=[constant*v for v in a]+[0]
 for i,v in enumerate(a):out[i+1]+=slope*v
 return out

def coeff(j,x):
 y=j-x;m=j+1;lo=[0];hi=[1];keep={}
 for l in range(y+2):
  if l>=y:keep[l]=hi
  lo,hi=hi,add(lin(hi,4,4*m+4-3*x-4*l),lin(lo,6*l,l*(6*m+9-3*x-3*l)))
 keep[y+2]=hi;C0=keep[y];C1=keep[y+1];C2=keep[y+2]
 p=add(lin(C2,1,m+1),lin(C1,3*(y+2),3*(y+2)*(m+x-1)))
 p=add(p,[9*(x-2)*(y+2)*(y+1)*v for v in C0]);p=[x*(x-1)*v for v in p]
 n=C0
 for c in [m+1,m+3-x,m+2-x]:n=lin(n,1,c)
 p=add(p,[-4*(y+2)*(y+1)*v for v in n])
 return p

def at(a,b):
 r=0
 for c in reversed(a):r=r*b+c
 return r

def direct_reduced(j,x,m):
    y=j-x;prev,current=0,1;keep=[]
    for ell in range(y+2):
        if ell>=y:keep.append(current)
        v=(4*m+4-3*x-4*ell)*current+(6*m+9-3*x-3*ell)*prev
        assert v%(ell+1)==0
        prev,current=current,v//(ell+1)
    keep.append(current);u,v,w=keep
    return x*(x-1)*((m+1)*w+3*(m+x-1)*v+9*(x-2)*u)-4*(m+1)*(m+3-x)*(m+2-x)*u

def certify(j,x):
    assert 3<=x<j
    y=j-x;p=coeff(j,x);delta=4*x*(x-1)-(y+1)*(y+2)
    assert len(p)==y+4 and p[-1]==4**(y+1)*delta and delta!=0
    assert (delta>0)==(3*x-j>=3)
    signs=[1 if a>0 else -1 for a in p if a]
    variations=sum(a!=b for a,b in zip(signs,signs[1:]))
    expected=1 if delta<0 else 2
    assert variations==expected and p[0]>0
    assert p[0]==factorial(y+2)*direct_reduced(j,x,j+1)
    middle=3*j
    assert at(p,middle-j-1)<0
    def locate(lo,hi,left_sign):
        assert at(p,lo-j-1)*left_sign>0>at(p,hi-j-1)*left_sign
        while hi-lo>1:
            mid=(lo+hi)//2;v=at(p,mid-j-1)
            # No encountered exact root is discarded silently.
            assert v!=0,('integer tie',j,x,mid)
            if v*left_sign>0:lo=mid
            else:hi=mid
        assert at(p,lo-j-1)*left_sign>0>at(p,hi-j-1)*left_sign
        return hi
    changes=[locate(j+1,middle,1)]
    if delta>0:
        stop=2*middle
        while at(p,stop-j-1)<=0:stop*=2
        changes.append(locate(middle,stop,-1))
    # These are as many distinct sign-changing real roots as Descartes permits.
    # Each is in an open unit interval. There can be no other root or integer tie.
    assert len(changes)==variations
    signature=sha256((','.join(map(str,p))+'\n').encode('ascii')).hexdigest()
    return dict(j=j,x=x,y=y,c=3*x-j,degree=y+3,tail_numerator=delta,
                power_variations=variations,changes=changes,integer_ties=0,
                power_coefficients_sha256=signature)

def run():
    rows=[]
    for j in range(1,1025):
        for x in range((334*j+999)//1000,337*j//1000+1):rows.append(certify(j,x))
        if j%128==0:print('window through',j,'pairs',len(rows),flush=True)
    assert len(rows)==1575
    assert sum(len(r['changes'])==1 for r in rows)==410
    assert sum(len(r['changes'])==2 for r in rows)==1165
    first=min((r for r in rows if len(r['changes'])==2),key=lambda r:(r['j'],r['x']))
    last=max((r for r in rows if len(r['changes'])==1),key=lambda r:(r['j'],r['x']))
    assert (first['j'],first['x'],first['changes'])==(273,92,[383,8349])
    assert (last['j'],last['x'])==(1000,334)
    longest=max((r['changes'][1]-r['changes'][0],r['j'],r['x'],*r['changes']) for r in rows if len(r['changes'])==2)
    rays=[]
    for c in [1,2,3,4,5,8]:
        for x in [301,501,701,1001]:
            rays.append(certify(3*x-c,x))
    assert len(rays)==24
    print('window totals:',len(rows),410,1165,'first',first['changes'],'last single degree',last['j'],flush=True)
    print('longest window interval:',longest,flush=True)
    print('critical-ray cases:',len(rays),flush=True)
    return dict(window_max_degree=1024,pairs=1575,one_reversal=410,two_reversals=1165,
                first_double=[273,92,383,8349],last_single=[last['j'],last['x'],*last['changes']],
                longest_window_interval=longest,rows=rows,rays=rays)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    cap();assert sys.argv[1:] in ([],['--write'])
    raw=(json.dumps(run(),indent=2)+'\n').encode('ascii')
    dest=ROOT/'data/critical144.json'
    if sys.argv[1:]:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes()
