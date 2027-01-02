# Generative Structural Theory v2.106 — Exact Extrema and Record Values of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 147-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · DOI 10.5281/zenodo.24784807  
ORCID 0009-0003-9273-9813

**Abstract.** For each pattern length, a collection process records when each new pattern first appears in the increments of the least stabilization threshold. Let $A(H)$ count distinct processes of positive limiting frequency across lengths through $H$. We find every maximizer and minimizer of $A(H)/H^2$ on any subinterval between consecutive convergent denominators using at most four candidates for each extreme. The record at $H=1{,}125{,}630$, with the search starting at 1,000, is first exceeded at $18{,}702{,}832{,}007{,}848$. We compute both extremes through $10^{100}$ and give conditional asymptotics for the peaks. We also prove $K(56)=2{,}021$ and count shortest chains for every fixed pool on 147 arms.

## 1. What is being maximized?

For a star with $2m+1$ unit arms, rank the interior backward-chord spans $1,\ldots,D$, where $D=2m-3$, by absolute error (§4). Define $K(r)$ as the least odd size from which $D,D-1,\ldots,D-r+1$ occupy the first $r$ places in strict order at every odd size. A missing span or a tie in a required comparison fails this condition.

Eventually $K(r+1)-K(r)$ equals 36 or 38. Encode these as 0 and 1. At a starting rank read overlapping words of length $h$. Record the number of increments read at each successive discovery of a distinct word. There are $h+1$ recurring words [7]. Let $S(h)$ count the lists with positive limiting frequency over starting ranks, ignoring word identities. Distinguish lengths and put

$$
 A(0)=0,\qquad A(H)=\sum_{h=1}^H S(h),\qquad B(H)=A(H)/H^2\quad(H\ge1).
$$

For example, at length two the lists $(2,5,6)$ and $(2,3,6)$ have the same completion time but the second discovery occurs at a different step. Reference [1] proves that $B$ oscillates. How many values must we compare to find its exact extremes?

**Theorem 1.** Let $q,Q$ be consecutive convergent denominators of the slope in §2. On any nonempty integer subinterval of $[q,Q-1]$, at most four candidates suffice for all maximizers of $B$, and at most four for all minimizers. Given the preceding denominator and $A(q-1)$, constructing the sets takes a constant number of arithmetic operations. For $q>1$ and $Q>2q$,

$$
 \boxed{B(H+1)<B(H)\qquad(2q-1\le H\le Q-2).}
$$

## 2. Exact sums and the decreasing tail

The slope is $\alpha=(\lambda-36)/2=0.1899668618192\ldots$, where $\lambda$ is the unique positive root of

$$
 f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4.
$$

Write $p,q,Q$ for consecutive convergent denominators with $1\le p<q$ and $Q=aq+p$. Put $T=A(q-1)$. The first four counts are $5,6,7,5$, so $A(4)=23$. By [2, Theorem 1], $S(Q-1)=Q$. For $q\le h\le Q-2$, the count is $Q+q-2$ if $a=1$. For $a\ge2$ it is

$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2 .
 \end{cases}
$$

Ignore empty ranges. Thus $S(h)\ge h+1$ and $2A(H)\ge H(H+3)$. For $q\le H<Q$ let $j=\min(H,Q-2)$ and $e=Q\mathbf1_{\{H=Q-1\}}$. If $a=1$, then

$$
 A(H)=T+(j-q+1)(Q+q-2)+e.
$$

For $a\ge2$, start with $Q+h-1$ and subtract one for each initial term, $q-1$ for each exceptional residue and successive integers for the last plateau. This gives

$$
\begin{aligned}
 D_j&=\min(j-q+1,p-1)+(q-1)\min\left(a-1,\left\lfloor\frac{j+1-p}{q}\right\rfloor\right),\\
 t_j&=\max(0,j-Q+q+1),\\
 A(H)&=T+\frac{(j-q+1)(2Q+q+j-2)}2-D_j-\frac{t_j(t_j+1)}2+e.
\end{aligned}\tag{1}
$$

The value at $Q-1$ supplies $T$ for the next interval.

**Proof of the tail inequality.** Suppose $a\ge2$ and $2q-1\le H\le Q-2$. We have $D_H\le p-1+(q-1)\lfloor(H+1-p)/q\rfloor\le H$. Put $t=t_H$ and $u=\max(0,H-Q+q+2)$. Then $S(H+1)\le Q+H-u$, including the terminal case since $Q\le2Q-q-2$. Using $2T\ge(q-1)(q+2)$ in (1) gives

$$
 2A(H)-H S(H+1)\ge (H-2q+2)Q-3H+4q-4+Hu-t(t+1).
$$

The last two terms sum to a nonnegative number, namely $Hu$ if $t=0$ and $(H-t)(t+1)$ otherwise. The remaining affine expression increases with $H$ and starts at $Q-2q-1\ge0$. Hence

$$
 (2H+1)A(H)-H^2S(H+1)=H\big(2A(H)-HS(H+1)\big)+A(H)>0.
$$

Cross multiplication proves strict decrease. If $a=1$ and the final step exists, then $S(Q-1)=H+2$ at $H=Q-2$. The bound $2A(H)\ge H(H+3)$ gives the same strict sign for that step.

## 2.1. How to keep all ties with four candidates

**Proof of Theorem 1, continued.** Intersect each applicable row of the table with the requested interval. On a nonempty intersection $[l,r]$ we need the relation $S(H)=sH+d$ only for $l<H\le r$.

| Condition | Unclipped interval | Slope $s$ | Intercept $d$ |
|---|---|---|---|
| $a=1$ | $[q,Q-2]$ | 0 | $Q+q-2$ |
| $a\ge2$ | $[q,q+p-2]$ | 1 | $Q-2$ |
| $a=2$ | $[q+p-1,2q-1]$ | 0 | $2Q-q-2$ |
| $a\ge3$ | $[q+p-1,2q-1]$ | 1 | $Q-1$ |

The first exceptional term, at $q+p-1$, is already included in the starting value of the second piece. The next exception cannot occur before $2q$. Summation gives

$$
 2A(H)=sH^2+vH+w,\quad v=s+2d>0,\quad w=2A(l)-sl^2-vl .
$$

For the real extension of this piece,

$$
 B'(H)=-\frac{vH+2w}{2H^3}.
$$

Thus the piece is strictly monotone or increases and then decreases. For a maximum take the floor and ceiling of $-2w/v$, each clipped to $[l,r]$. For a minimum take both endpoints. This also covers a singleton. Compare $A(i)j^2$ and $A(j)i^2$ and keep every equality at the winning value.

**Joining the pieces.** For $a\ge2$, a query wholly beyond $2q-1$ has its maximum at the left end and its minimum at the right. If it crosses $2q-1$, the tail supplies no new maximizer. Replace the second piece's right minimum candidate by the query's right endpoint. Retain its left candidate, even when the two endpoints coincided. We still have at most two candidates per piece for each extreme.

For $a=1$, add $Q-1$ as a minimum candidate when present. Its predecessor beats it if both are present. A query consisting only of $Q-1$ uses that point for both sets. For $q=1$, inspect the at most four initial lengths directly. This proves the theorem.

**Example.** For $(p,q,Q)=(16,21,79)$ and $T=427$, the whole interval has maximum candidates $34,35,36$ and minimum candidates $21,35,36,78$. The unique winners are $34$ and $21$, respectively. Here the first exceptional index is 36. The winning maximum lies two steps before it.

**Why keep both integers?** As a test of the general arithmetic, take $(p,q,Q,T)=(3,5,8,14)$. The counts at $5,6,7$ are $11,11,8$, respectively. Hence $B(5)=25/25=B(6)=36/36=1$ while $B(7)=44/49$. The two rounded points tie. This input satisfies the proof's lower bound on $T$ and is a synthetic test, separate from the GST slope.

## 3. Peak location and height

For $a\ge3$ set

$$
 x=Q/q,\qquad b=T/q^2,\qquad c=x+\tfrac12-b,\qquad y=H/q.
$$

The lower bound in §2 gives $b\ge1/2$. For all $h<q$ the preceding intervals give $S(h)\le q+h-1$, hence $b<3/2$ [1]. Thus $x-1<c\le x$. In the range $q\le H\le2q-1$, we have $t_H=0$. Formula (1) gives

$$
 F(y)=\frac12+\frac{x}{y}-\frac{c}{y^2},\qquad
 B(H)-F(y)=\frac{Q-H/2+3q/2-1-D_H}{H^2}.
$$

Since $0\le D_H\le H$ and $Q\ge3q$, this remainder lies in $[0,(x+1)/q]$. Completing the square in $1/y$ gives

$$
 y_*=\frac{2c}{x}=2-\frac{2b-1}{x}\in[1,2],\qquad F_*=\frac12+\frac{x^2}{4c},
 \qquad F_*-F(y)=c(1/y-1/y_*)^2 .
$$

**Theorem 2.** Write $M$ for the maximum on $[q,Q-1]$ and $H_*$ for any point attaining it. Then

$$
 \boxed{F_*-\frac{x}{q^2}\le M\le F_*+\frac{x+1}{q},\qquad
 \left|\frac{H_*}{q}-y_*\right|^2\le\frac{48}{q}.}
$$

**Proof.** By Theorem 1 every maximizer is in the first $q$ positions. Choose an integer there with $|H/q-y_*|\le1/q$, which is possible even at the right endpoint $y_*=2$. The square identity, $c\le x$ and $y,y_*\ge1$ give the lower bound. The upper bound follows from the uniform remainder. At a maximizer,

$$
 F_*-F(H_*/q)\le x/q^2+(x+1)/q .
$$

With $y=H_*/q$, multiply by $(yy_*)^2/c$. As $yy_*\le4$, $c\ge2x/3$, $q\ge2$ and $x\ge3$, the result is at most $24(1/q+1+1/x)/q\le48/q$.

**Corollary.** Along any subsequence with $x\to\infty$,

$$
 \frac{H_*}{q}\longrightarrow2,\qquad \frac Mx\longrightarrow\frac14,\qquad
 M=\frac x4+\frac b4+\frac38+O(1/x+x/q).
$$

Indeed, divide $x^2$ by $x-(b-1/2)$ in $F_*$. The remainder tends to zero for this algebraic irrational slope since $x=q^{o(1)}$ by Roth's theorem [1,3]. Indeed, for a convergent $u/q$, the inequalities $q^{-2-\varepsilon}<|\alpha-u/q|<1/(qQ)$ hold eventually for each $\varepsilon>0$, so $x<q^\varepsilon$. The two ratio limits themselves require only $q,x\to\infty$. Whether the GST slope admits such a subsequence remains open.

## 3.1. When does the old record fall?

Take the lower search limit to be 1,000. The previous scan [1] ended at $10{,}154{,}449$. Its unique maximizer and associated numerator were

$$
 H_0=1{,}125{,}630,\qquad A_0=6{,}348{,}599{,}859{,}901.
$$

**Record calculation.** The unique maximizer remains $H_0$ through $R_*-1$. The first strict improvement is

$$
 \boxed{R_*=18{,}702{,}832{,}007{,}848.}
$$

It occurs in the interval with $(p,q,Q)=(5920574308515,16561934176274,651836007183201)$. With $\Delta(H)=H_0^2A(H)-A_0H^2$, the adjacent witnesses are

$$
 \begin{aligned}
 \Delta(R_*-1)&=-439108987405015230551221509,\\
 \Delta(R_*)&=\phantom{-}173018892558027058807686596.
 \end{aligned}
$$

These signs settle the local comparison. To exclude an earlier crossing, we also found every maximizer on $[1000,R_*-1]$ using Theorem 1 and repeated the search with all residue exceptions separated (§8). Both gave only $H_0$.

**Figure 1 (PDF).** The rising side first beats the old record at $H/q\approx1.129266$. This interval peaks at $H=32{,}564{,}639{,}641{,}307$, or $H/q\approx1.966234$. The line joins samples for $q\le H\le4q$. The marked points are computed by integer comparisons.

**Cost of a first crossing.** Given the continued-fraction prefix through the first denominator above $R$, advance $T$ once per interval, retaining all tied extremes. Every two denominator steps at least double the denominator. Thus an interval query through $R$ costs $O(\log R)$ arithmetic operations. To find the first strict crossing of a fixed level, skip blocks whose maxima do not exceed it. In the first successful block, bisect the right endpoint using the monotone predicate that the prefix maximum exceeds the level. Each bisection costs constant work with that block's $T$ fixed. The total remains $O(\log R)$, excluding bit costs and prefix generation. Listing every successive record is a different task.

## 3.2. Finite extrema and certified denominators

Every row uses $1000\le H\le R$. The two candidate columns count points tested for a maximum and a minimum, respectively. The two sets may intersect. All six ranges have unique extrema. The ratios below are rounded after the exact comparisons.

| Upper limit $R$ | Blocks | Max. pts. | Min. pts. | Maximum | Minimum |
|---|---|---|---|---|---|
| 10,154,449 | 10 | 22 | 32 | 5.010564263794 | 1.017690308433 |
| $10^{12}$ | 17 | 43 | 60 | 5.010564263794 | 1.017690308433 |
| $10^{20}$ | 32 | 77 | 113 | 10.530612927043 | 1.017690308433 |
| $10^{30}$ | 54 | 124 | 190 | 23.927496043752 | 1.016500423528 |
| $10^{50}$ | 106 | 249 | 374 | 23.927496043752 | 1.000413877187 |
| $10^{100}$ | 217 | 512 | 768 | 36.564042145870 | 1.000413877187 |

In the last row, 159 points belong to both candidate sets, leaving 1,121 distinct points. The 512 maximum candidates include losing candidates. They do not count record changes. In the first row the minimum occurs at $H=6{,}637$.

**Exact locations in the final row.**

- Maximizer $H$ = 530391503031458207336619188543253659511836693997336161231811205364438143842389502043751711340
- Minimizer $H$ = 364412970874736114915824269112610945

The corresponding integers $A(H)$, the endpoints for all six searches and the continued-fraction data are in `data/ranges.json`. The maximizing block has partial quotient 143. These finite computations decide neither boundedness of the partial quotients nor finiteness of $\limsup B(H)$.

**Certifying the slope.** Take $D_0=10^{256}$. Integer bisection on $[0,D_0/2]$ produces adjacent integers $z,z+1$ with opposite signs of

$$
 D_0^6 f(36+2t/D_0),\qquad t=z,\ z+1.
$$

There is one positive root by the sign changes of $f$ and its endpoint signs. Both rational bounds on $\alpha$ give the same continued-fraction prefix through the first denominator exceeding $10^{100}$. A fixed prefix describes an interval. As an additional check, at every convergent the determinant with its predecessor has absolute value one, and the signs at the convergent and its mediant with that predecessor are opposite. Both integers defining the bracket are stored in full.

There are 223 blocks starting at $q=1$, including the last truncated block. Six end below 1,000. The search therefore intersects 217 blocks, with their starting sums obtained by (1) and its $a=1$ counterpart.

## 4. The exact threshold at rank 56

**Theorem 3.** $K(56)=2021$, an increase of 36 arms from $K(55)=1985$ [1, Theorem 3].

For the rest of the rank calculation use $n=2m$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. Let $R$ be the weight of an interior backward chord at start zero divided by $n!/2^m$. The weight counts shortest chains using that chord (§7). Put

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R).$$

The signed error of the corrected approximation is

$$E_p=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf{1}_{s=4}}2\right)-Z.$$

**Exact rows.** Let $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4(E_p+Z)$. Then

$$E_p=\frac{UB-4mw^4N}{4mw^4B}.$$

For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [4, §2]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is

$$2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].$$

Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{55}|-|E_{D-2}|$.

| Arms | Spans tested | $D-55$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,015 | 2,011 | 1,956 | 57 | 56 | 55 |
| 2,017 | 2,013 | 1,958 | 57 | 56 | 55 |
| 2,019 | 2,015 | 1,960 | 57 | 56 | 55 |
| **2,021** | **2,017** | **1,962** | **56** | **57** | **56** |
| 2,023 | 2,019 | 1,964 | 56 | 57 | 56 |
| 2,025 | 2,021 | 1,966 | 56 | 57 | 56 |


Failure at 2,019 gives the lower bound. The scan proves success at 2,021. The certificate begins at 2,023, overlapping the last two rows.

## 5. A certificate from 2,023 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=55$ and $m\ge1011$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$

Thus $P_q$ is recovered exactly from 64 consecutive integer arguments beginning at 1011. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<55$, a common denominator for $E_p-E_{p+1}$ is

$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1011+y$. In every one of the 55 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=122$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$(Aj+C)c_j+Ajc_{j-1}.$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting

$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$

The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=372$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le372$. These $\binom{374}{2}=69{,}751$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 50,083 | 19,668 | 0 |
| $(0,600)$ | $-$ | 49,767 | 19,984 | 0 |
| $(1200,-122)$ | $+$ | 66,725 | 3,026 | 0 |
| $(1200,-122)$ | $-$ | 66,669 | 3,082 | 0 |

At the first base the first positive horizontal orders are 55 for plus and 56 for minus. Choose the smallest $a$ of the parity of $s$ at or above the respective order. For odd $s$ take 55 and 57 respectively, and for even $s$ take 56 for both. Plus requires $2m-s\ge55$ and minus is needed only for $2m-s\ge56$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1011,\lceil(s+55)/2\rceil)$. Of 4,788 signed rows, 3,839 are already nonnegative. For the other 949, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 216 minus rows vanish at the base, all at $s=2m_0-55$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

## 7. Shortest chains for every 147-arm pool

Number the leaves modulo 147. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{21315}$ pools the distance is 74 moves. Put $C=146!/2^{73}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod147,(v-b)\bmod147\big).$$

**Proof.** Each of the 147 rim arcs must be deleted, requiring at least 74 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 148 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $147\cdot145=21{,}315$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le74$, giving $\binom{74}{2}=2701$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=146$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 290 | 145 | 10,658 | 772,632 |
| Forward | 10,440 | 144 | 28,188,000 | 10,440 |
| Interior backward | 10,296 | 143 | 27,057,888 | 751,608 |
| One boundary contact | 288 | 144 | 275,064 | 502,824 |
| Both boundary contacts | 1 | 1 | 73 | 2,628 |
| **Total** | **21,315** | **577** | **55,531,683** | **2,040,132** |


The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/10585$. Allowing all optional arcs gives the reduced ratio

$$\frac{N_b(S_{\rm full})}{C}=\frac{199465047531212491314134612899661590296739480232257419235229383}{14212243759230308614214870464886424505564359457767212556000}.$$

## 8. Reproduction and scope of the checks

From the extracted archive run `python scripts/verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The launcher verifies the manifest and runs the calculations sequentially. On Windows it sets a 27,500,000,000-byte job limit. The recorded run used Linux. The README gives commands for arbitrary interval and pool queries.

**Extrema and ties.** We used all 6,606 triples satisfying $2\le q\le60$, $1\le p<q$, $\gcd(p,q)=1$ and $1\le a\le6$, taking

$$
 T=(q-1)(q+2)/2+((pq+37a)\bmod(q^2+1)).
$$

We checked 796,140 prefixes and, for $q\le12$, all 127,427 subintervals. The groups overlap. Of the distinct tests, 434 had tied extrema. We checked 552,875 tail steps even with $T$ lowered to its minimum allowed value. On the GST slope, successive addition through $10{,}154{,}449$ gave $A=148{,}779{,}427{,}848{,}164$ and matched each block's extrema.

**Large intervals.** A second search separates every exceptional residue and the terminal point. Within each resulting piece it bisects on the sign of the adjacent change and tests the peak, its next point when present, and both ends. This uses an alternative prefix sum. Across 228 distinct block queries the method used 2,134 pieces. We also merged its winners separately for all six global ranges and the range ending immediately before the crossing. The bounds of Theorem 2 were checked on 81 full blocks with $a\ge3$, $q>1$, including the full block containing $10^{100}$. The global search clips that block at the stated limit.

**Rank and pool evidence.** Direct sums agree with the moment computation on all 12,096 spans. There are 279,004 nonnegative mixed differences and 4,788 signed small-span rows. The Python decoder agrees with the Node.js formula at all 1,558,477 profile entries. The two ways to generate the expanded table give 57,571,815 data rows and 13,474,608,791 bytes including the header. Their common SHA-256 is

b4bdb0a82dac202082e9ece3d12266f00e17f6f5172312988ebd0ccc0fafcce3

The 147-arm check covers 143 interior spans and 10,296 labelled interior arcs. Five-arm state enumeration checks 45 bins. Both 145-arm tables reproduced [1] byte for byte. The expanded table is hashed in memory, one arc at a time.

**Decoding.** Each timing profile stores its first row, its diagonal $j=i+1$ for $i\ge2$, and two difference arrays. For fixed $j$ the horizontal change from $j$ to $j+1$ at $i\ge2$ is the change at $i=2$ plus $i-2$ times the stored slope. A common divisor and signed base-36 differences encode these arrays. Comparing each reconstructed entry with the direct formula checks this representation.

These checks compare implementations and exact arithmetic. They reuse the cited counting laws. The infinite claims rest on the proofs, including the degree and sign arguments in §§5–6.

## Relation to earlier work

The increment patterns come from [7]. The interval law for their discovery lists is due to [2]. Reference [1] proves that the cumulative count has growth exponent two and that the upper and lower limits after quadratic normalization differ by at least $7/26$. Its scan supplied the record used in §3.1.

Here the decreasing tail removes all but the first exceptional residue from the search for a maximum. The two remaining pieces yield the finite candidate sets, including ties. The same reduction leads to a uniform estimate for the peak in a long block. Roth's theorem [3] enters only in making the additive error in the peak expansion tend to zero for the GST slope.

The exact rank and pool computations specialize [4–6] to rank 56 and 147 arms. They do not enter the proof of the candidate bound. The archive includes the comparison programs and the exact integer inputs needed to check the finite claims.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.105 — The Growth Exponent of Cumulative Counts of Full Collection Processes, Oscillation after Quadratic Normalization, and Shortest-Chain Counts for Every 145-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784789

[2] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[3] Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika, 2(1), 1–20. [https://doi.org/10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644)

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[7] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

© 2026 Koji Okino · CC BY 4.0
