# Rank 100 • definitions and certificate audit

The error convention and two-quadrant construction are inherited from GST
v2.149, Section 8, and its rank supplement. In this note \(r\) is a rank and
has no connection to the number of prices. For \(2m+1\) arms use
\(1\le d\le 2m-3\), \(z=2m,\ s=d+3,\ p=z-s,\ w=2z-s\). The signed error is

\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 B_s=s(s-1)(s-2)\binom{2m}s,
\]
\[
 U_s=4ms^2w^2-s(48z^3-44sz^2+6s^2z-s^3)-2{\bf1}_{s=4}w^4 .
\]

Let \(c_j=\binom mj\). For \(s=4,5,6,7,8\), respectively, the numerators are

\[
 -12c_2-48c_3,\quad54c_3,\quad12c_3+128c_4,\quad
 320c_4+600c_5,\quad120c_4+1800c_5+2304c_6 .
\]

For larger s, sum over \(\lceil s/2\rceil\le j\le\min(s-2,m)\).
Set \(a=2j-s,\ b=s-j,\ l=b-2\), and use zero for out-of-range binomials.

\[
 N_s=(s-2)\sum_j c_j2^aj\left[
 (a+5l)\binom{j-4}l+8l\binom{j-4}{l-1}+(4l-3)\binom{j-4}{l-2}
 \right].
\]

The direct and moment implementations are in continuation/.
Each digest in data/spans100.json hashes all signed fractions in increasing
span order. Each ASCII line is the decimal span, numerator and positive
denominator, separated by tabs and terminated with LF.

## Reading the all-larger-count calculation

Write \((x)_t\) for the falling factorial. In ray100.mjs the common positive
denominator for one fixed p is \(4mL_p\), where
\(L_p=(2m+p)^4(2m)_{p+3}\). In the sum take \(j=m-i\).
For fixed p only \(0\le i\le\lfloor p/2\rfloor\) contribute and \(a=p-2i\).
The degree of \(N_s\) is at most \(p+3\) in m by the complementary
binomials with lower indices \(a-2,a-1,a\).
Since \(B_s=(2m)_{p+3}/p!\), this clears the denominator, with the numerator
degree bounded by that of \(4mL_p\). The same reasoning clears the two
denominators for each adjacent difference using their common falling
factorial of larger order and both fourth powers. Interpolation includes
the full degree bound. Extra evaluations are consistency checks.

For fixed s, multiplication of a binomial-basis row by \(Am+C\)
replaces coefficient \(d_j\) by \((Aj+C)d_j+Ajd_{j-1}\).
The routine rows uses this recurrence, the numerator above, and
\(\binom{2m}{s}=\sum_j\binom mj 2^{2j-s}\binom{j}{s-j}\).
It multiplies by \((2m-s)_{99}\), which is strictly positive in the
tested domain \(p\ge99\). The highest rightward shift is bounded by
\(\nu=210\), hence support requires \(a\ge0,\ b\ge-\nu\).
The degree argument for the normalized coefficients appears below. Entries outside
the triangular grid are governed by the total-degree bound. The sign
summary is stored, and full verification regenerates every entry.

For the small range 4 through 2397 the coefficient of order i after
translation by \(m_0\) is \(\sum_{j\ge i}d_j\binom{m_0}{j-i}\).
The packed multiplication offsets signed coefficients by a common c,
uses a digit width exceeding the bit length of \(2c\,2^{m_0}\),
and removes the corresponding partial binomial sum. Rows nonnegative
before translation need only a positive contributing index at the base.

## Why the scaled row has total degree at most 636

Here is a direct justification for the inherited interpolation bound on both
quadrants. Use \(\nu=210\), and fix a sign. In the expression in the fixed-s sign test below,
the multipliers of \(B_s\) and \(N_s\) are polynomials in \(m,s\) of total
degree at most \(\nu\) on these quadrants. Indeed, the three bounds are
\(99+107+4\), \(99+106+5\), and \(99+106+1+4\). All underlying values of s
exceed eight. A term shifting the original binomial index from \(i=j-t\)
to j has a factor \((j)_t\) times a polynomial in \(j,s\) of degree at
most \(\nu-t\), by the multiplication recurrence. In particular \(0\le t\le\nu\).

Put \(A=a-2t\), \(B=b+t\). The common unshifted combinatorial factor at i
is \(2^A i!/(A!B!)\). In the row of \(B_s\) it is multiplied by
\((s)_3\). In the row of \(N_s\) it is multiplied by
\[
 \frac{s-2}{(i-1)_3}
 \left[(A+5(B-2))(B)_2(A)_2+8(B-2)(B)_3 A+
              (4(B-2)-3)(B)_4\right].
\]
This follows by taking the three binomial ratios in the definition of
\(N_s\). All relevant i exceed four since \(j\ge600\) and \(t\le210\).

The positive scale is
\(2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}/(2^a j!)\).
After including the shift factor, the scaled common factor becomes
\[
 2^{2\nu-2t}(a)_{2t}(b+\nu)_{\nu-t}(j-1)_{\nu+3}.
\]
When A or B is negative the falling factorials give exactly zero.
The denominator \((i-1)_3\) divides the last falling factorial for
every permitted t. The common factor has degree \(2\nu+t+3\).
The first row adds at most three degrees and the second adds at most
six minus three. Including the shift polynomial gives at most
\(2\nu+t+3+3+\nu-t=3\nu+6=636\). With \(j=a+b\) and \(s=a+2b\)
these are polynomial expressions in a and b. Thus the triangular grids
determine every coefficient of the translated bivariate Newton expansions.


## Instantiation at rank 100

Use q=99 and base 1810. The adjacent tests run for p=0 through 98.
For p=q the cleared numerator has degree at most 107. The positive scaling factor is applied to the fixed-s coefficients only on the two large quadrants. A polynomial
of total degree 636 has 637 times 638 divided by two, or 203,203, Newton
coefficients. Each forward difference at the corner is a coefficient in the
product binomial basis. Nonnegative coefficients imply nonnegativity
at every integer point of the quadrant. A positive coefficient at horizontal
order a and vertical order zero contributes positively at horizontal offset
a for every nonnegative vertical offset.

At s up to 2397 the translation origin max(1810,ceil((s+99)/2)) always
equals 1810. At larger s, p and s have the same parity. For plus and
minus respectively choose horizontal indices (100,100) at even s and
(99,101) at odd s. The minus test requires p>99. The edge check recomputes
the orders through 101, including both zero prefixes. The full program checks
the complete grids and all small rows as well as the adjacent tests. The
stored report contains the sign totals. Its regeneration requires no
floating-point sign decisions.

## Fixed-s sign test and threshold

With q=99 and the falling factorial convention put
\(P_q=4mL_qE_q\). For each sign the tested expression is
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_s B_s-4mw^4N_s)\right].
\]
It equals a positive factor times \(E_q\pm E_p\) whenever \(p\ge q\).
The quadrants start at (0,600) and (1200,-210). Outside both, a and b
are at most 1199 and 599, respectively, so s is at most 2397.
For larger s the stated parity choices ensure b at least 600 and
j=(s+a)/2 at most m, including p=q for the plus test. This follows from
a at most p and the common parity of p and s. Small rows and the two
quadrants establish strict positivity for plus, and for minus when p>q.
The adjacent tests give E_0 > ... > E_99. Taking plus at p=q yields
E_99 positive, and taking both signs for p>q gives strict dominance over
all remaining absolute errors. At 3,619 arms span 3,516 has rank 101,
so no earlier threshold works. The final value is K(100)=3,621.


The four grids contain 678,612 positive and 134,200 zero coefficients,
with no negative entries. Of the 4,788 small rows, 1,709 require explicit
translation. The edge-only output is leastPositive=[99,100], checkedThrough=101.
