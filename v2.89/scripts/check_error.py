"""Test the envelope through an independent all-span generating function."""
from fractions import Fraction
from math import comb

# Binomial moments from GST v2.88, section 7 (CC BY 4.0).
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


def main():
    from certificate import direct_pair
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    nodes = (128, 129, 191, 256, 511, 683, 1024)
    checked = 0
    for m in nodes:
        signed = list(errors(m))
        e0 = Fraction(9, 4*m*(2*m-1))
        assert signed[-1] == e0
        for s,e in enumerate(signed, 4):
            p, w = 2*m-s, 4*m-s
            limit = e0-Fraction(p,8*m*m*(m+5))
            assert abs(e) <= limit, (m,s)
            if s in {4,5,8,9,63,124,125,126,127,m,2*m-2,2*m-1,2*m}:
                factor = 8*m*m*(m+5)*(2*m-1)*w**4*s*(s-1)*(s-2)*comb(2*m,s)
                assert direct_pair(m,s) == (factor*(limit+e),factor*(limit-e))
            checked += 1
    print(f"Generating-function cross-check: {checked} exact errors at seven sizes.")


if __name__ == "__main__":
    main()
