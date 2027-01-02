"""Rank every span by exact absolute error using the coefficient formula in PROOF_en.md."""
from fractions import Fraction
from math import comb
from pathlib import Path


def binomial_row(n):
    values = [1]
    for j in range(1, n + 1):
        values.append(values[-1] * (n - j + 1) // j)
    return values


def shifted_sum(target, source, shift, scale):
    if scale:
        for i in range(min(len(source), len(target) - shift)):
            target[i + shift] += scale * source[i]


def numerator_row(m):
    """Coefficients of N_s/(s-2) for s >= 9."""
    z = 2*m
    first, second = [0]*(z+1), [0]*(z+1)
    coeff = binomial_row(z - 2)
    shifted_sum(first, coeff, 1, 2*m)
    shifted_sum(first, coeff, 2, m)
    second[:] = first
    coeff = binomial_row(z - 4)
    for p, c in [(2, 4), (3, 4), (4, 1)]:
        shifted_sum(second, coeff, p, c*m*(m-1))
    # Delete the first four j's from the two binomial moments.
    for j in range(1, 4):
        for i in range(j+1):
            term = comb(m, j)*comb(j, i)*2**(j-i)
            first[j+i] -= j*term
            second[j+i] -= j*j*term
    rhs = [0]*(z+1)
    for ell, a, b, c in [(2, 1, 4, -10), (3, 0, 8, -16), (4, 0, 4, -11)]:
        v = 2**(4-ell)
        t = b*ell + c
        shifted_sum(rhs, second, ell, 2*v*a)
        shifted_sum(rhs, first, ell, 2*v*t)
        shifted_sum(rhs, second, ell+1, v*(a+b))
        shifted_sum(rhs, first, ell+1, v*(t-4*b))
    # Triangular division by (2+x)^5.
    den = [comb(5,i)*2**(5-i) for i in range(6)]
    result = []
    for s, value in enumerate(rhs):
        value -= sum(den[i]*result[s-i] for i in range(1,min(5,s)+1))
        q, rem = divmod(value, den[0])
        if rem:
            raise ArithmeticError("Nonintegral coefficient")
        result.append(q)
    return result


def errors(m):
    z = 2*m
    coeff, choose_z = numerator_row(m), binomial_row(z)
    low = {4: -12*comb(m,2)-48*comb(m,3), 5: 54*comb(m,3),
           6: 12*comb(m,3)+128*comb(m,4), 7: 320*comb(m,4)+600*comb(m,5),
           8: 120*comb(m,4)+1800*comb(m,5)+2304*comb(m,6)}
    for s in range(4,z+1):
        w = 2*z-s
        B = s*(s-1)*(s-2)*choose_z[s]
        N = low[s] if s in low else (s-2)*coeff[s]
        denominator = 4*m*w**4
        U = 4*m*s*s*w*w-s*(48*z**3-44*s*z**2+6*s*s*z-s**3)
        if s == 4:
            U -= 2*w**4
        yield Fraction(U*B-denominator*N,denominator*B)


def rank_table(gap_values):
    lines = ["arms\tranks_1_to_37"]

    if set(gap_values) != set(range(1293, 2014, 2)):
        raise ValueError("Incomplete last-gap table")
    for m in range(645,1007):
        signed = list(errors(m))
        if m >= 646:
            difference = 2*signed[-35] - signed[-34] - signed[-36]
            if gap_values[2*m+1] != difference:
                raise ValueError(f"Last-gap fraction mismatch at {2*m+1} arms")
        if m == 1006:
            break
        values = list(map(abs,signed))
        order = sorted(range(1,len(values)+1),key=lambda d: values[d-1],reverse=True)
        top = order[:37]
        if not all(values[d-1] > values[e-1] for d,e in zip(order[:37],order[1:38])):
            raise ValueError(f"Rank tie at {2*m+1} arms")
        if m == 645:
            assert top[35:] == [2,1252]
        else:
            assert top[:36] == list(range(2*m-3,2*m-39,-1))
        lines.append(f"{2*m+1}\t" + ",".join(map(str,top)))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    stored = Path(__file__).resolve().parents[1]/"data/rankings.tsv"
    rows = (stored.parent/"last_gap.tsv").read_text(encoding="ascii").splitlines()[1:]
    gap_values = {}
    for row in rows:
        star, num, den = map(int, row.split("\t"))
        gap_values[star] = Fraction(num, den)
    if rank_table(gap_values) != stored.read_text(encoding="ascii"):
        raise SystemExit("Rank table mismatch")
    print("Verified 361 full-span sorts, the top 37 positions and 361 exact last-gap fractions.")
