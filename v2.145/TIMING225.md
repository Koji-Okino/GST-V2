# Exact timing formulas for 225 arms

Let C=224!/2^112, h=113, and L_t=226−2t. Write f(n,r)=(n)_r for 0≤r≤n and zero otherwise. Empty sums vanish. A single optional arc is introduced at i and removed at j, with 1≤i<j≤113. Its contribution at these times is x_ij/2^112. Sum over times to obtain its weight. The code computes these integers without rounding.

Arcs incident with the starting leaf zero have span d=(v−u) mod 225. All others have d=|v−u|. A forward arc has u<v. A backward arc has one boundary contact for each true condition u=224, v=1.

**Start-incident.** Only i=1 and k=2(j−2)≤d−2 contribute:

\[
x_{1j}=2(222-k)!f(d-2,k).
\]

**Forward.** In the first sum, 0≤t≤j−3 and 2t≤d−2:

\[
x_{1j}=4\sum_t f(d-2,2t)(221-2t)!,\qquad
x_{ij}=(16(113-i)-4)221!\quad(i>1).
\]

**Both boundary contacts.** Only i=1 contributes, with x_1j=4·223!.

**One boundary contact.** Put

\[
U_j=f(L_j,d-1),\qquad
V_t=f(L_t,d)+2(t-2)(d-1)f(L_t-1,d-2).
\]

Then

\[
x_{1j}=2d(222-d)![(223-d)U_j+2\sum_{t=2}^{j-1}V_t],
\qquad x_{ij}=4d(222-d)!U_j\quad(i>1).
\]

**Interior backward.** The first row vanishes. For i>1 put z=L_i−1, P=f(221,d),

\[
B_i=4(P-f(z,d))+8z(P-f(z-1,d)),\qquad
T_{it}=2f(L_t,d)+(d-1)(4(t-i)-3)f(L_t-1,d-2).
\]

The timing value is

\[
x_{ij}=(221-d)!\left[B_i+8d(222-d)U_j+8d\sum_{t=i+1}^{j-1}T_{it}\right].
\]

The optional-arc set has 225·223=50175 members. For a pool S and starting leaf b, use both residues modulo 225:

\[
N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod225,(v-b)\bmod225).
\]

`weights225.py --pool pool.tsv --start b` evaluates a pool; the TSV needs `tail` and `head` columns. Duplicate input arcs are counted once. Invalid arcs are rejected. The table at `data/arcs.tsv` uses starting leaf zero.
