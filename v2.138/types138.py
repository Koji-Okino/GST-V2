"""Generate base rows and certify all parameter shifts used in the proof."""
from budget import cap
from solve138 import *
def main():
    cap();out=io.StringIO(newline='');wr=csv.writer(out,lineterminator='\n')
    wr.writerow(['r','type']+ORDERS)
    count=0
    for r in range(34):
        base=list(families(r));nxt=list(families(r+33));assert len(base)==len(nxt)
        for j,(t,u) in enumerate(zip(base,nxt)):
            o,y,s,l,k,q=t
            assert -2<=s<=3 and min(y,l,k,q)>=-2 and t[0]==u[0] and [b-a for a,b in zip(t[1:],u[1:])]==[9,2,5,9,4]
            core=dict(zip(CORE,(y,0,s,0,l+s,k,q+s)))
            wr.writerow([r,j]+[core.get(a,o.count(a)) for a in ORDERS])
            count+=int(r>0)
    assert count==1081
    put('bases138.csv',out.getvalue().encode())
    print('PASS 1081 positive-residue type bases and the zero base, all shifts, -2 <= S_r <= 3')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
