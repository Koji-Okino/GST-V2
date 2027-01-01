# Mathematical review of v2148c

Revision v2148b addressed the Section 6 floor correction reported after
v2148a. The factor (38/5)^floor(n/2) is reduced relative to
(38/5)^(n/2) when n is odd. Its correction is sqrt(5/38)>1/3.
The denominator 120*n^2 includes this loss, and 2^23 replaces 2^21
in the closing integer bound. The theorem statements and the original
data files are unchanged. Review the English and Japanese proof,
height148.py and the updated height receipt together.

Revision v2148c clarifies the PDF comparison in README.md and supplies
tail148.py with its 781-row data, stdout and execution receipt. Check
its integer cross-products against the displayed inequalities in
Section 6. The comparisons are exact after raising positive quantities
to the tenth and fifteenth powers. The finite test supplements the
all-n proof. Both quick and full verification invoke it. The paper
and proof sources are byte-identical to v2148b.

1. Derive WT'−VT for the prefix ending at y−1. Check the integer
   series division and the step from p^h dividing i*t_i to the
   support of T/F modulo p. A series supported on multiples of Q
   becomes a rational function in z^Q by multiplying by F^Q.
2. Check multiplicities after reducing and merging factors. Test
   p=2, p=3 and p>=5 separately. The converse is for p>y. Check
   the failure at Q=25, y=5 and the bound g_y dividing 12 L_b.
3. Verify the catalogue extraction, the factor 3K(N−y+1), the
   removal of y! and the fact that the reduced numerator divides J.
   Check positivity and the 4096*n^5 bound throughout the region.
4. Check b>=n+ceil(n/2)+2 and b<=floor(33n/10). Verify unimodality,
   both mode indices, all three floor losses, the factor 120 and the
   strict exponential estimate from n=720. Check both transitions
   between finite and analytic arguments at 20/21 and 719/720.
5. Recount the small domain, verify the 464,345 inequalities in both
   orders and inspect the minimum at (22,71). Check the distinction
   between the region theorem, the all-n conclusion at c=3 and the
   eventual result for each fixed c. The latter uses the endpoint
   neighborhood and the nonintegral phase proved in v2.145.
6. Review both rank parity witnesses at q=97, the triangular degree
   624 and the failure at 3,547 arms. Check the 231-arm formulas,
   25,878 interior arcs, 26,335 singleton denominator, rotations,
   duplicate handling and matching whole and 26 part hashes.
7. Compare the staged arithmetic inventory with the distribution.
   Check the source against v2147b, the 12 receipts and the delivery
   PDF against the copy in the ZIP. The earlier OPEN items in
   historical texts should be interpreted at their original dates.
