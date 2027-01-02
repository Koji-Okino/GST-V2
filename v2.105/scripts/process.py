"""Binary-window scan from GST v2.103."""
from collections import defaultdict, OrderedDict
from fractions import Fraction
import waiting as w


def direct(h,R):
    # This bracket is separate from the bracket used to round probabilities.
    den=2*10**13
    low=3799337236384
    assert w.polynomial(Fraction(low,den))<0<w.polynomial(Fraction(low+1,den))
    floors=[i*low//den for i in range(-R,R+1)]
    assert floors==[i*(low+1)//den for i in range(-R,R+1)]
    tape=bytes(b-a for a,b in zip(floors,floors[1:]))
    cuts=sorted(range(R+1),key=lambda i:(i-R)*low%den)
    assert cuts==sorted(cuts,key=lambda i:(i-R)*(low+1)%den)
    lengths=[None]*(R+1)
    for i,k in zip(cuts,cuts[1:]+[R]):
        lengths[i]=(floors[i]-floors[k]+int(k==R),k-i)
        assert w.positive(lengths[i])
    first=OrderedDict()
    out=defaultdict(lambda:w.ZERO)
    cells_without=0
    distinct=set()
    for i in range(2*R-h,-1,-1):
        block=tape[i:i+h]
        first[block]=i
        first.move_to_end(block,last=False)
        if i>R: continue
        assert len(first)==h+1
        distinct.add(tape[i:i+R])
        J,E=h+1,0
        previous=i
        # Inspect all h adjacent first-arrival differences, not only the last.
        for j,pos in enumerate(first.values()):
            if j:
                gap=pos-previous
                assert gap>=1
                if gap>1:
                    assert E==0,('second stall',h,i,j)
                    assert previous-i==j-1,('late stall',h,i,j)
                    J,E=j,gap-1
            previous=pos
        assert previous-i+h==2*h+E<=R
        cells_without+=int(E==0)
        out[J,E]=w.add(out[J,E],lengths[i])
    assert len(distinct)==R+1
    return dict(out),cells_without
