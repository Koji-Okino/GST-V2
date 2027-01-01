"""Compare stored coefficients against forward propagation on two unit vectors."""
from budget import ROOT,cap
from fractions import Fraction as F
from hashlib import sha256
import sys,json
def test(n,m,r,g,h):
    x=n+1;y=2*n-1
    vals=[h,g]
    for l in range(y-r,y+2):
        vals.append((4*m+4-3*x-4*l)*vals[-1]+l*(6*m+9-3*x-3*l)*vals[-2])
    a,b,c=vals[-3:]
    return x*(x-1)*((m+1)*c+3*(y+2)*(m+x-1)*b+9*(x-2)*(y+2)*(y+1)*a)-4*(y+2)*(y+1)*(m+1)*(m+3-x)*(m+2-x)*a
def derivative(n,m):
    def value(i,j):
        return test(n,m+j,0,1-i,i)
    def diff(i):
        # Exact centered derivative for either cubic.
        return (value(i,-2)-8*value(i,-1)+8*value(i,1)-value(i,2))/12
    k=2*n-2
    a=4*m+1-3*n-4*k
    b=a+4
    w=a*b+k*(6*m+6-3*n-3*k)
    return w*a*a*b*(diff(0)+diff(1)*b/w-value(1,0)*(4+F(6*k)/b)/(a*a))
def run():
    tables=json.loads((ROOT/'data/proof147.json').read_bytes())['tables']
    points=0;digest=sha256()
    for name,obj in tables.items():
        poly={(i,j):F(a) for i,j,a in obj['coefficients']}
        assert len(poly)==obj['nonzero'] and all(i<100 and j<(8 if name=='Z' else 1) for i,j in poly)
        for u in range(100):
            n=16+u;q=F(16*n*n+12*n-13,16)
            if name=='Z':
                for v in range(8):
                    lhs=derivative(n,q-1+v)
                    assert lhs==sum(a*u**i*v**j for (i,j),a in poly.items())
                    digest.update(f'Z {u} {v} {lhs}\n'.encode());points+=1
            else:
                s=int(name[1:]);r=9 if s else 8
                m=q+F(81,32*n)+F(2463,256*n**2)+F(18291,512*n**3)+F(264447,2048*n**4)+F(s,n**5) if s else F(3*n+1)
                h=int(name[0]=='H');d=2048*n**5 if s else 1
                lhs=test(n,m,r,1-h,h)*d**(r+3+h)
                assert lhs==sum(a*u**i for (i,j),a in poly.items())
                digest.update(f'{name} {u} {lhs}\n'.encode());points+=1
    assert points==1400
    print('PASS 800 derivative values and 600 unit-vector values')
    extra=json.loads((ROOT/'data/first147.json').read_bytes())['tables']
    for name,obj in extra.items():
        poly={(i,j):F(a) for i,j,a in obj['coefficients']}
        assert len(poly)==obj['nonzero'] and all(i<32 and j<13 for i,j in poly)
        for u in range(32):
            n=16+u;q=F(16*n*n+12*n-13,16)
            for v in range(13):
                den=v+1
                if name=='crossing':
                    m=(4*n+F(43*n*v,10))/den
                    def val(h,a):return test(n,m+a,0,1-h,h)
                    def prime(h):return (val(h,-2)-8*val(h,-1)+8*val(h,1)-val(h,2))/12
                    lhs=(prime(0)*val(1,0)-val(0,0)*prime(1)-3*val(0,0)**2)*den**6
                else:
                    r=8 if name.startswith('left') else 5
                    m=(F(3*n+1+4*n*v) if r==8 else F(43*n,10)+(q-1)*v)/den
                    h=int(name.endswith('H'))
                    lhs=test(n,m,r,1-h,h)*den**(r+3+h)
                assert lhs==sum(a*u**i*v**j for (i,j),a in poly.items())
                digest.update(f'{name} {u} {v} {lhs}\n'.encode());points+=1
    assert points==3480
    print('PASS 2080 first-crossing grid values')
    return dict(grid_checks=points,exact_values_sha256=digest.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    b=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/grid147.json'
    if sys.argv[1:]:p.write_bytes(b)
    else:assert p.read_bytes()==b
