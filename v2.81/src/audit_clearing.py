"""Read serialized sign certificates and compare cleared rows to the error formula."""
import argparse
import csv
import sys
from math import comb, perm
from certificate import LARGE, THRESHOLD
from certificates import summary
from correction import evaluate
from runner import ROOT, denominator_factor, rows, endpoint_error, shift

def check_clearing():
    cases = 0
    for s in (4, 5, 6, 7, 8, 9, 17, 80, 1079, 1080, 1081, LARGE-1, LARGE, LARGE+1):
        base = max(THRESHOLD, (s+31)//2)
        for m in (base, base+1, base+13):
            kerr = endpoint_error(m)
            _, z, _, _, approx = evaluate(m, s-3)
            error = approx - z
            B = s*(s-1)*(s-2)*comb(2*m,s)
            multiplier = 4*m*denominator_factor(m)*(4*m-s)**4*B*perm(2*m-s,30)
            for row, sign in zip(rows(s), (1,-1)):
                direct = multiplier * (kerr + sign*error)
                cleared = sum(c*comb(m,j) for j,c in enumerate(row) if j<=m)
                assert direct == cleared
                assert (cleared == 0) == (sign == -1 and s == 2*m-30)
                cases += 1
    print(f'{cases} cleared-row identities agree, including both sides of s={LARGE}.')

def cleared_minus(s, m):
    _, z, _, _, approx = evaluate(m, s-3)
    B = s*(s-1)*(s-2)*comb(2*m, s)
    multiplier = 4*m*denominator_factor(m)*(4*m-s)**4*B*perm(2*m-s, 30)
    return multiplier * (endpoint_error(m) - (approx-z))


def endpoint_linear():
    """Rebuild the zero-constant rows and verify the first difference by evaluation."""
    with (ROOT/'data/translated_rows.tsv').open(encoding='ascii', newline='') as f:
        records = [r for r in csv.DictReader(f, delimiter='\t') if r['constant_sign']=='0']
    expected = list(range(2*THRESHOLD-30, LARGE, 2))
    assert len(expected)==319 and [int(r['s']) for r in records]==expected
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(('s', 'base', 'sign', 'constant', 'linear', 'row_sha256'))
    for r in records:
        s, base = int(r['s']), int(r['base'])
        assert r['sign']=='-' and s==2*base-30
        coeff = shift(s, base, 1)
        assert summary(coeff)==(int(r['positive']), int(r['zero']), r['sha256'])
        v0, v1 = cleared_minus(s, base), cleared_minus(s, base+1)
        assert coeff[0]==v0==0 and coeff[1]==v1-v0 and coeff[1]>0
        writer.writerow((s, base, '-', coeff[0], coeff[1], r['sha256']))
        rows.cache_clear()


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--endpoint-linear', action='store_true',
                        help='emit the 319 checked rows as a TSV')
    if parser.parse_args().endpoint_linear:
        endpoint_linear()
    else:
        check_clearing()
