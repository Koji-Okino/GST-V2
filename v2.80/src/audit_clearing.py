"""Read serialized sign certificates and compare cleared rows to the error formula."""
import csv
from math import comb, perm
from certificate import LARGE, THRESHOLD
from correction import evaluate
from runner import ROOT, denominator_factor, rows, endpoint_error

def check_clearing():
    cases = 0
    for s in (4, 5, 6, 7, 8, 9, 17, 80, 1044, 1045, 1046, LARGE-1, LARGE, LARGE+1):
        base = max(THRESHOLD, (s+30)//2)
        for m in (base, base+1, base+13):
            kerr = endpoint_error(m)
            _, z, _, _, approx = evaluate(m, s-3)
            error = approx - z
            B = s*(s-1)*(s-2)*comb(2*m,s)
            multiplier = 4*m*denominator_factor(m)*(4*m-s)**4*B*perm(2*m-s,29)
            for row, sign in zip(rows(s), (1,-1)):
                direct = multiplier * (kerr + sign*error)
                cleared = sum(c*comb(m,j) for j,c in enumerate(row) if j<=m)
                assert direct == cleared
                assert (cleared == 0) == (sign == -1 and s == 2*m-29)
                cases += 1
    print(f'{cases} cleared-row identities agree, including both sides of s={LARGE}.')

if __name__ == '__main__':
    check_clearing()
