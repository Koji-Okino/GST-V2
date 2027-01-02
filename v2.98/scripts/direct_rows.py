"""Optional direct check of the binomial coefficients in section 4."""
from fractions import Fraction
from math import comb

from exact_rows import errors
from pc_limit import limit_pc


def direct(m):
    z = 2*m
    C = [comb(m,j) for j in range(m+1)]
    N = [0]*(z+1)
    low = {4: [(2,-12),(3,-48)], 5: [(3,54)], 6: [(3,12),(4,128)],
           7: [(4,320),(5,600)], 8: [(4,120),(5,1800),(6,2304)]}
    for s, entries in low.items():
        N[s] = sum(C[j]*v for j,v in entries)
    for j in range(5,m+1):
        # Row j-4. Its last coefficient and sum guard against an index shift.
        cb = [1]
        for k in range(1,j-3):
            cb.append(cb[-1]*(j-3-k)//k)
        assert cb[0] == cb[-1] == 1 and sum(cb) == 2**(j-4)
        assert cb[j//2-2] == comb(j-4,j//2-2)

        def choose(k):
            return cb[k] if 0 <= k < len(cb) else 0

        for b in range(max(2,9-j),j+1):
            k, s, a = b-2, j+b, j-b
            T = (a+5*k)*choose(k) + 8*k*choose(k-1) + (4*k-3)*choose(k-2)
            N[s] += (C[j]*j*(s-2)*T) << a
    for s in range(4,z+1):
        w = 2*z-s
        B = s*(s-1)*(s-2)*comb(z,s)
        U = 4*m*s*s*w*w - s*(48*z**3-44*s*z*z+6*s*s*z-s**3) - 2*(s==4)*w**4
        yield Fraction(U,4*m*w**4) - Fraction(N[s],B)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    limit_pc()
    for m in (863,864,865,866):
        actual = list(direct(m))
        assert actual == list(errors(m))
        print(f'{2*m+1} arms: direct sum and moments agree on all {len(actual)} spans.')
