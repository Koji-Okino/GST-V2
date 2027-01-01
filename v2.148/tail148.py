"""Exact checks of Section 6 for every n from 720 through 1500.

All comparisons use positive integer cross-products, including the tenth
power of the displayed exponential bound and the fifteenth power of the
final tail comparison. This finite check supplements the all-n proof.

Each row digest hashes the integers listed in digest_fields, in order.
An integer is encoded as its minimal unsigned big-endian byte string,
preceded by its byte length in eight unsigned big-endian bytes. Each row
starts with the fixed domain separator below. The stream digest hashes
the raw 32-byte row digests in increasing n order.
"""
from budget import ROOT, cap
from hashlib import sha256
from math import comb
import json
import sys

FIRST, LAST = 720, 1500
FIELDS = ['n', 'B0', 'k', 't', 'V', 'modal_numerator', 'modal_denominator',
          'tenth_left', 'tenth_right', 'tail_left', 'tail_right', 'height_right']
CHECKS = ['mode_5_43', 'mode_10_33', 'unweighted_binomial',
          'first_modal_bound', 'second_modal_bound', 'combined_modal_bound',
          'displayed_bound_tenth_power', 'final_tail_fifteenth_power',
          'required_height_bound']


def row_digest(values):
    h = sha256(b'GST-v2.148-tail148-v1\0')
    for value in values:
        assert value > 0
        raw = value.to_bytes((value.bit_length() + 7) // 8, 'big')
        h.update(len(raw).to_bytes(8, 'big'))
        h.update(raw)
    return h.digest()


def run():
    # Lambda as displayed in Section 6; reduction is unnecessary.
    lam_num = 3**10 * 43**43 * 33**33
    lam_den = 4**33 * 5**5 * 38**38 * 10**10 * 23**23
    assert lam_num**3 > 16 * lam_den**3
    assert 9 * 5 > 38
    assert 120 * 12 * 4096 < 2**23
    assert 2**96 > 2**23 * 720**7
    assert 721**105 < 4 * 720**105
    rows = []
    stream = sha256()
    counts = dict.fromkeys(CHECKS, 0)
    for n in range(FIRST, LAST + 1):
        B = 33 * n // 10
        M = B + n
        k, t = (n + 1) // 2, n // 2
        assert (M + 1) * 5 // 43 == t, ('mode_5_43', n)
        assert (B + 1) * 10 // 33 == n, ('mode_10_33', n)
        u, v = comb(M, k), comb(B, n)
        assert u >= comb(M, t), ('unweighted_binomial', n)

        # u >= (43/38)^M (38/5)^t / (M+1).
        p_num, p_den = 43**M * 38**t, 38**M * 5**t * (M + 1)
        # v >= (33/23)^B (23/10)^n / (B+1).
        q_num, q_den = 33**B * 23**n, 23**B * 10**n * (B + 1)
        assert u * p_den >= p_num, ('first_modal_bound', n)
        assert v * q_den >= q_num, ('second_modal_bound', n)
        V = 3**n * u * v
        modal_num = 3**n * p_num * q_num
        modal_den = p_den * q_den * 4**B
        assert V * modal_den >= modal_num * 4**B, ('combined_modal_bound', n)

        # modal_num/modal_den > Lambda^(n/10)/(120*n^2).
        tenth_left = (modal_num * 120 * n**2)**10 * lam_den**n
        tenth_right = modal_den**10 * lam_num**n
        assert tenth_left > tenth_right, ('displayed_bound_tenth_power', n)
        # 2^(2n/15) > 2^23*n^7.
        tail_left, tail_right = 2**(2*n), (2**23 * n**7)**15
        assert tail_left > tail_right, ('final_tail_fifteenth_power', n)
        height_right = 12 * 4096 * n**5 * 4**B
        assert V > height_right, ('required_height_bound', n)

        values = [n, B, k, t, V, modal_num, modal_den, tenth_left,
                  tenth_right, tail_left, tail_right, height_right]
        digest = row_digest(values)
        stream.update(digest)
        rows.append([n, n % 2, B, k, t, digest.hex()])
        for check in counts:
            counts[check] += 1
    even = sum(row[1] == 0 for row in rows)
    odd = len(rows) - even
    assert (len(rows), even, odd) == (781, 391, 390)
    print('PASS Section 6 exact tail: 781 cases, even 391, odd 390, n=720..1500')
    print('PASS nine checks per case: modes, binomials, modal bounds, tenth power, fifteenth power, height')
    print('PASS row stream SHA-256', stream.hexdigest())
    return dict(range_inclusive=[FIRST, LAST], cases=len(rows), even=even,
                odd=odd, failures=0, checks=counts, arithmetic='integer cross-products',
                digest_fields=FIELDS, sha256=stream.hexdigest(),
                columns=['n', 'n mod 2', 'B0', 'k', 't', 'row sha256'], rows=rows)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions; do not use -O')
    cap()
    assert sys.argv[1:] in ([], ['--write'])
    result = (json.dumps(run(), indent=2) + '\n').encode('ascii')
    path = ROOT / 'data/tail148.json'
    if sys.argv[1:]:
        path.write_bytes(result)
    else:
        assert path.read_bytes() == result, 'tail148 data mismatch'
