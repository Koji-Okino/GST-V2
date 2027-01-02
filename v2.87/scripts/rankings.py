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


def check_power_certificate(fractions, root):
    """Check reduction modulo a prime and evaluate the translated fraction exactly."""
    import json
    from functools import reduce
    from math import gcd

    data = json.loads((root / "gap_certificate.json").read_text(encoding="ascii"))
    numerator, denominator = [list(map(int, p)) for p in data["coefficients"]]
    if (data["base"], len(numerator), len(denominator)) != (1035, 46, 50):
        raise ArithmeticError("Gap polynomial degrees or origin")
    if min(numerator + denominator) <= 0 or reduce(gcd, numerator + denominator) != 1:
        raise ArithmeticError("Gap polynomial signs or content")
    prime = 1000000007
    if not numerator[-1] % prime or not denominator[-1] % prime:
        raise ArithmeticError("Degree lost modulo the prime")
    a = [v % prime for v in numerator]
    b = [v % prime for v in denominator]
    while b:
        inverse = pow(b[-1], prime - 2, prime)
        while len(a) >= len(b):
            shift, factor = len(a) - len(b), a[-1] * inverse % prime
            for index, coeff in enumerate(b):
                a[index + shift] = (a[index + shift] - factor * coeff) % prime
            while a and a[-1] == 0:
                a.pop()
        a, b = b, a
    if len(a) != 1:
        raise ArithmeticError("Reduced numerator and denominator share a factor")

    def evaluate(poly, y):
        value = 0
        for coeff in reversed(poly):
            value = value * y + coeff
        return value

    for k, expected in fractions.items():
        y = (k - 1) // 2 - data["base"]
        if Fraction(evaluate(numerator, y), evaluate(denominator, y)) != expected:
            raise ArithmeticError(f"Translated polynomial mismatch at {k} arms")


def main():
    import argparse
    from hashlib import sha256
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate rankings.tsv")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "data"
    fractions = {}
    for line in (root / "last_gap.tsv").read_text().splitlines()[1:]:
        k, n, d = map(int, line.split("\t"))
        fractions[k] = Fraction(n, d)
    if set(fractions) != set(range(1331,2074,2)):
        raise ArithmeticError("Incomplete gap table")
    check_power_certificate(fractions, root)
    rows = ["arms\tranks_1_to_38"]
    overlap = []
    for m in range(664,1037):
        k = 2*m+1
        signed = list(errors(m))
        if m >= 665 and fractions[k] != 2*signed[-36]-signed[-35]-signed[-37]:
            raise ArithmeticError(f"Last-gap mismatch at {k} arms")
        if m == 1036:
            break
        values = list(map(abs,signed))
        order = sorted(range(1,len(values)+1), key=lambda d: values[d-1],reverse=True)
        if any(values[d-1] <= values[e-1] for d,e in zip(order[:38],order[1:39])):
            raise ArithmeticError(f"Tied ranks at {k} arms")
        expected = list(range(k-4,k-4-37,-1))
        if m == 664:
            expected = expected[:36]+[2]
        if order[:37] != expected:
            raise ArithmeticError(f"Rank order at {k} arms")
        if k <= 2011:
            overlap.append(str(k)+"\t"+",".join(map(str,order[:37])))
        rows.append(str(k)+"\t"+",".join(map(str,order[:38])))
    digest = sha256(("\n".join(overlap)+"\n").encode("ascii")).hexdigest()
    if len(overlap) != 342 or digest != "0df86210b95f785d7bd7f3fbfc607bdcb37e0d76ce9afc14e991e191dc2eeaab":
        raise ArithmeticError("v2.86 common rank rows differ")
    output = "\n".join(rows)+"\n"
    path = root / "rankings.tsv"
    if args.write:
        path.write_bytes(output.encode("ascii"))
    elif path.read_text() != output:
        raise ArithmeticError("Rank table differs")
    print("372 full-span rankings and 372 gap fractions verified; 342 common rows agree with v2.86.")
if __name__ == "__main__":
    main()
