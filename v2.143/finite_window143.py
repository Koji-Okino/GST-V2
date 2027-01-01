"""Certify the finite construction window by direct integer binomial sums.

Uses the supplied catalogue, but neither census143.py nor recheck143.py.
For b = m-j-1 >= 0, one coefficient sign variation, a positive constant
and a negative leading coefficient imply exactly one integer reversal.
The variation-diminishing argument is the one in Section 7 of the paper.
"""
from budget import ROOT, cap
from hashlib import sha256
from math import comb
import json
import sys


def direct_r(m, a, b):
    if a < 0 or b < 0 or a > m:
        return 0
    return (comb(m, a) << a) * sum(
        comb(m, ell) * comb(m-a, b-ell) * 3**(b-ell)
        for ell in range(max(0, b-m+a), min(m, b)+1)
    )


def newton(values):
    out = []
    while values:
        out.append(values[0])
        values = [b-a for a, b in zip(values, values[1:])]
    return out


def verify():
    codes = {
        r['code']: r['terms']
        for r in json.loads((ROOT/'data/catalog141.json').read_bytes())['groups'][1]
    }
    census = json.loads((ROOT/'data/census143.json').read_bytes())
    rows = []
    for j in range(1, 129):
        for x in range((334*j+999)//1000, 337*j//1000+1):
            assert 0 < x-2 < x < j

            def q(m, pos, code):
                return sum(c*direct_r(m, pos-i-k, j-pos+k)
                           for i, k, c in codes[code])

            vals = [q(m, x-2, '10120')-q(m, x, '10420')
                    for m in range(j+1, 2*j+2)]
            coeff = newton(vals)
            signs = [1 if a > 0 else -1 for a in coeff if a]
            variations = sum(a != b for a, b in zip(signs, signs[1:]))
            assert coeff[0] > 0 and coeff[-1] < 0 and variations == 1
            labels = {(j-x, '10420'), (j-x+2, '10120')}
            assert not any({(e[2], e[3]), (e[4], e[5])} == labels
                           for e in census[j-1]['events'])
            digest = sha256((','.join(map(str, coeff))+'\n').encode('ascii')).hexdigest()
            rows.append(dict(j=j, x=x, y=j-x, coefficient_variations=1,
                             constant_sign=1, leading_sign=-1, reversals=1,
                             difference_coefficients_sha256=digest))
    assert [(r['j'], r['x']) for r in rows] == [(92+3*k, 31+k) for k in range(13)]
    return dict(range_degrees=[1, 128], codes=['10420', '10120'],
                positions=['x', 'x-2'], interval=['334j/1000', '337j/1000'],
                difference='Q_10120(x-2;m) - Q_10420(x;m)',
                basis='binomial(m-j-1,i)', pairs=13, double_reversals=0, rows=rows)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    cap()
    assert sys.argv[1:] in ([], ['--write'])
    result = verify()
    dest = ROOT/'data/finite_window143.json'
    raw = (json.dumps(result, indent=2)+'\n').encode('utf8')
    if sys.argv[1:]:
        dest.write_bytes(raw)
    else:
        assert raw == dest.read_bytes()
    print('PASS construction window through degree 128: 13 pairs, each exactly one reversal')
    print('degrees:', ', '.join(str(r['j']) for r in result['rows']))
    print('positions x:', ', '.join(str(r['x']) for r in result['rows']))
    print('data_sha256', sha256(raw).hexdigest())
