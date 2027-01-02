# Generative Structural Theory v2.107 — A Sharp Two-Interval Bound for Upper and Lower Records of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 149-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · DOI 10.5281/zenodo.24784830  
ORCID 0009-0003-9273-9813

**Abstract.** Let $A(H)$ count first-arrival vectors of positive limiting frequency, summed over pattern lengths through $H$ in the increments of the least stabilization threshold. Between consecutive convergent denominators, the positions of new strict highs of $A(H)/H^2$ form at most two integer intervals. The same bound holds for new strict lows. Both bounds are attained in a single block. Given the continued-fraction prefix, we find all interval endpoints and both counts in $O(\log R)$ arithmetic operations through $R$, including integer square root as a primitive. From 1,000 through $10^{100}$, nine intervals in each direction suffice. We also prove $K(57)=2057$ and count shortest chains for every fixed pool on 149 arms.

## 1. Where does the record change?

On a star with $2m+1$ unit arms, rank the interior backward-chord spans $1,\ldots,D$, with $D=2m-3$, by absolute error (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently occupy the first $r$ places in strictly decreasing order of span. A missing span or a tie in a required comparison fails the condition.

Eventually the increments of $K$ are 36 or 38. Encode them as 0 or 1. Starting at a rank, read overlapping words of length $h$. Record how many increments have been read at each discovery of a new word. There are $h+1$ recurring words [7]. Let $S(h)$ count distinct arrival vectors of positive limiting frequency over starting ranks, ignoring word identities. Distinguish lengths and set

$$
 A(0)=0,\qquad A(H)=\sum_{h=1}^{H}S(h),\qquad B(H)=A(H)/H^2.
$$

On $[L,R]$ initialize both records at $B(L)$. An integer $L<H\le R$ is an upper record if $B(H)$ exceeds every earlier value since $L$, and a lower record if it is below every such value. Ties never count. A run is a maximal set of consecutive record positions of one kind, possibly a singleton.

Reference [1] locates the final extrema. Here we ask which earlier positions improved on every value observed up to that point.

**Theorem 1.** For consecutive convergent denominators $q,Q$ of the slope in §2, the upper records in $[q,Q-1]$ form at most two runs. The lower records also form at most two. Both bounds are attained simultaneously for $[L,R]=[1487,2710]$.

## 2. The count law and a decreasing tail

The slope is $\alpha=(\lambda-36)/2=0.1899668618192\ldots$, where $\lambda$ is the unique positive root of

$$
 f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4.
$$

Let $p,q,Q$ be successive convergent denominators, with $1\le p<q$, $Q=aq+p$, and put $T=A(q-1)$. In the initial block $q=1$ the counts are $5,6,7,5$. Its four normalized values decrease strictly. For $q>1$ we recall the exact count law [2, Theorem 1]. The last count is $S(Q-1)=Q$. On $q\le h\le Q-2$ we have $S(h)=Q+q-2$ if $a=1$. If $a\ge2$, then

$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2 .
 \end{cases}
$$

Ignore empty ranges. In particular $2A(H)\ge H(H+3)$ since $S(h)\ge h+1$. For $q\le H<Q$ write $j=\min(H,Q-2)$ and $e=Q\mathbf1_{\{H=Q-1\}}$. If $a=1$, summation gives $A(H)=T+(j-q+1)(Q+q-2)+e$. Otherwise start with $Q+h-1$, subtract the initial unit deficits and exceptional residues, then subtract successive positive integers on the plateau. This yields [1, §2]

$$
\begin{aligned}
 D_j&=\min(j-q+1,p-1)+(q-1)\min\left(a-1,\left\lfloor\frac{j+1-p}{q}\right\rfloor\right),\\
 t_j&=\max(0,j-Q+q+1),\\
 A(H)&=T+\frac{(j-q+1)(2Q+q+j-2)}2-D_j-\frac{t_j(t_j+1)}2+e.
\end{aligned}\tag{1}
$$

**Tail lemma [1].** If $a\ge2$, then $B(H+1)<B(H)$ for $2q-1\le H\le Q-2$.

**Proof.** Here $D_H\le p-1+(q-1)\lfloor(H+1-p)/q\rfloor\le H$. Set $t=t_H$ and $u=\max(0,H-Q+q+2)$. Even at the final step, $S(H+1)\le Q+H-u$. In (1) use $2T\ge(q-1)(q+2)$ to get

$$
 2A(H)-H S(H+1)\ge (H-2q+2)Q-3H+4q-4+Hu-t(t+1).
$$

The last two terms sum to $Hu$ if $t=0$ and to $(H-t)(t+1)$ otherwise. Both are nonnegative. The remaining expression increases from $Q-2q-1\ge0$. Thus $(2H+1)A(H)-H^2S(H+1)\ge A(H)>0$, as required. For $a=1$ the step from $H=Q-2$ to $Q-1$ also decreases strictly, since $S(H+1)=H+2$ and $2A(H)\ge H(H+3)$. This includes $Q-1=q$.

## 2.1. Why two runs suffice

**Proof of Theorem 1.** If $S(H)=sH+d$ for $l<H\le r$, set $v=s+2d$ and $w=2A(l)-sl^2-vl$. On each piece below $v>0$, and the real extension satisfies

$$
 2A(H)=sH^2+vH+w,\qquad B'(H)=-\frac{vH+2w}{2H^3}.
$$

Thus the values rise and then fall, allowing an empty side and two equal adjacent values only at the peak. Clipping preserves this shape. When $a=1$, use the piece $[q-1,Q-2]$ and append the decreasing final step. Starting at $q-1$ or at $L$ inside the block gives at most one run of each kind. The initial block was dealt with in §2.

For $a\ge2$ let $t=q+p-1$. The first piece $[q-1,t-1]$ has $(s,d)=(1,Q-2)$. The second starts at $t$, absorbing the exceptional count into $A(t)$. Through $2q-1$ use $(0,2Q-q-2)$ if $a=2$, and $(1,Q-1)$ if $a\ge3$. The next exception is no earlier than $2q$. Append the strictly decreasing tail to this second piece.

**Upper records.** Include the observed predecessor $q-1$ or the initial point $L$ as the first comparison value, without counting it again. Only a suffix of the rise can break the incoming high. If $t$ sets a high, the rise continues that run. Otherwise a single run can start later on the rise. Hence there is at most one run per piece. At a tied peak only the earlier index can set a high.

**Lower records.** A low on the first piece forces all later points of that piece through $t-1$ to be lows, since it occurs on the strict descent. The second piece may contribute a low at $t$ and a suffix of its descent. If a first-piece low exists, a low at $t$ joins it. If none exists, the second piece alone supplies at most two runs. Starting inside either piece or ending early preserves the argument. When $p=1$ the first piece is just the predecessor.

**Simultaneous sharpness.** Take $(p,q,Q)=(279,1216,2711)$ and $T=1886775$. Starting at 1,487 keeps the following four runs inside one denominator block.

| Record | First run | Second run | Positions |
|---|---|---|---:|
| Upper | 1,488–1,493 | 1,501–1,552 | 58 |
| Lower | 1,494 | 1,614–2,710 | 1,098 |

The drop at $t=1494$ interrupts the first rise and sets a new low. The rebound passes the earlier high at 1,501. After the peak at 1,552 the ratio falls below the low at 1,614. Section 2.2 gives the integer comparisons.

## 2.2. Checking all four runs

For $1216\le h\le1493$ the increment is $h+2709$. The exceptional value is $S(1494)=2989$. Every count from 1,495 to 2,709 is 4,204, followed by $S(2710)=2711$. Summing from $T$ gives the following witnesses.

| $H$ | $A(H)$ | $H$ | $A(H)$ |
|---:|---:|---:|---:|
| 1,487 | 2,991,231 | 1,501 | 3,048,845 |
| 1,493 | 3,016,428 | 1,552 | 3,263,249 |
| 1,494 | 3,019,417 | 1,613 | 3,519,693 |
| 1,500 | 3,044,641 | 1,614 | 3,523,897 |

Compare $A(i)j^2$ with $A(j)i^2$. The first piece is rising through 1,493, as the last step there is positive. The next piece attains its unique peak at 1,552 by comparing that point with both neighbors. The separating inequalities are

$$
\begin{aligned}
 B(1494)&<B(1487),\\
 B(1500)&<B(1493)<B(1501),\\
 B(1613)&>B(1494)>B(1614).
\end{aligned}
$$

The graph appears in the English PDF.

**Figure 1.** The vertical scale is $10^4[B(H)-B(1487)]$. Teal points mark upper records and orange points mark lower records. The plot ends at 1,620 to show the two crossings. The second lower run continues through 2,710. The file `scripts/witness.py` checks all 1,223 decisions by direct addition.

**Why the initial point matters.** The claim of sharpness concerns records relative to a specified observation range. Starting earlier may raise the incoming high or lower the incoming low. For example, from $L=1000$ the same block has no new high and only one lower run, from 2,036 through 2,710. The bound is uniform in the starting position.

## 3. Finding the first strict crossing

**Theorem 2.** Given the continued-fraction prefix through the first denominator exceeding $R$, the endpoints of all runs and the two record counts on $[L,R]$ take $O(\log R)$ arithmetic operations for $R\ge2$. We count arithmetic, comparisons, floor division and integer square root as unit operations. The output contains $O(\log R)$ integers.

**Proof.** Maintain the running high and low as pairs $(A(h),h^2)$, with no reduction required. Evaluate the first point of each clipped piece against these levels. On an affine-increment piece, clip the floor and ceiling of $-2w/v$ to the piece and compare their values. Use the first maximizing integer for the end of a high run and the last for the start of the subsequent descent. For a level $n/m$ with $m>0$, the high test is

$$
 (ms-2n)H^2+mvH+mw>0.
$$

Reverse the sign for a low. On the appropriate monotone side the test changes at most once, from false to true. Test the endpoints first. In the remaining case $g(h)=u h^2+v h+w$ crosses zero. If $u\ne0$, replace $\sqrt{v^2-4uw}$ in both root formulas by its integer floor. Each root moves by less than $1/(2|u|)$. For each approximate floor $k$, check $k,k+1,k+2$ in range for $g(h-1)\le0<g(h)$. This includes integral roots and negative leading coefficients. For $u=0$ use $\lfloor-w/v\rfloor$ and its successor. A constant test was settled at the endpoints.

**Skipping the residue exceptions.** For $2q\le H\le Q-q-1$ put $k=\lfloor(H+1-p)/q\rfloor$ and $C=2T+(1-q)(2Q+q-2)-2(p-1)$. Equation (1) gives

$$
 2A(H)=H^2+(2Q-1)H+C-2(q-1)k .
$$

Only a low can occur here. Its test is $G(H,k)>0$, where

$$
 G(H,k)=(2n-m)H^2-m(2Q-1)H-mC+2m(q-1)k.
$$

The cell of index $k$ runs from $kq+p-1$ to $kq+c$, with $c=q+p-2$. The right-end test $G(kq+c,k)>0$ is quadratic in $k$ and monotone in truth value by the tail lemma. Find the first successful right endpoint in the clipped range. If none succeeds but the query end does, select the final partial cell. Within the selected cell, fix $k$ and solve once more for $H$. The plateau and terminal point are handled separately.

This costs a bounded number of operations per block regardless of $a$. Carry (1) forward, merge adjacent runs of the same kind, and sum their inclusive lengths. Denominators at least double every two steps. The bound excludes generating the prefix, bit costs and listing every record separately. The Python implementation additionally reduces fractions.

## 3.1. All records through $10^{100}$

Start at $L=1000$, excluding the initial observation. At each upper limit the counts below refer to maximal runs after merging across block boundaries. The last two columns give the number of decimal digits in the counts of individual record positions.

| Upper limit | High runs | Low runs | High digits | Low digits |
|---|---:|---:|---:|---:|
| 10,154,449 | 5 | 4 | 6 | 4 |
| $10^{12}$ | 5 | 4 | 6 | 4 |
| $10^{20}$ | 7 | 4 | 16 | 4 |
| $10^{30}$ | 8 | 5 | 28 | 18 |
| $10^{50}$ | 8 | 9 | 28 | 34 |
| $10^{100}$ | 9 | 9 | 93 | 34 |

**A run of 13,861,807,633,460 highs.** Through $10^{12}$ there are 562,894 highs and 2,043 lows. The high at $H_0=1{,}125{,}630$ has $A(H_0)=6{,}348{,}599{,}859{,}901$. Its first strict improvement [1] and the last point of the same run are

$$
 R_*=18{,}702{,}832{,}007{,}848,\qquad H_*=32{,}564{,}639{,}641{,}307.
$$

They are in the block with $(p,q,Q)=(5920574308515,16561934176274,651836007183201)$. The crossing precedes the exceptional position $t=q+p-1=22{,}482{,}508{,}484{,}788$. Since $B(t-1)<B(t)<B(t+1)$, the two rises join. The run ends at the unique maximum of the second piece. Its length is $H_*-R_*+1$.

**Exact counts.** The nine high runs and nine low runs through $10^{100}$ contain the following numbers of positions. Concatenate both lines of the upper count.

Upper  
`197218255855273078535111873018670722327871663288`  
`501215745800050386194416805427345717309070489`

Lower  
`5377692694693018426206021200101249`

The file `data/runs.tsv` gives all 18 intervals with their enclosing blocks. The merged intervals and their counts at all six limits are in `data/records.json`. These finite results place no bound on the number of future records.

**Slope certificate.** With $D_0=10^{256}$, integer bisection brackets $\alpha$ between $z/D_0$ and $(z+1)/D_0$ by opposite signs of $D_0^6 f(36+2t/D_0)$ at the two integers. The polynomial has one positive root by its single sign change and the bracket. Both bounds have the same continued-fraction prefix through the first denominator above $10^{100}$. Such a prefix specifies an interval, certifying all 223 blocks, of which 217 meet the query. The bracket and prefix appear in `baseline106/data/ranges.json`.


### Endpoints of all 18 runs from 1,000 through $10^{100}$

Each row is a maximal run of the indicated kind. Both endpoints are included.

| Record | First | Last |
|---|---:|---:|
| Upper | `7679` | `10563` |
| Upper | `10565` | `11778` |
| Upper | `134712` | `172307` |
| Upper | `172309` | `189988` |
| Upper | `622112` | `1125630` |
| Upper | `18702832007848` | `32564639641307` |
| Upper | `87512142889967945` | `91635850039581296` |
| Upper | `2036414867864434158891867026` | `3576359856058270330107999733` |
| Upper | `333173247176185128801507315524582937183965030708834945486011154979783672025160130066616583266` | `530391503031458207336619188543253659511836693997336161231811205364438143842389502043751711340` |
| Lower | `1001` | `1215` |
| Lower | `2036` | `2710` |
| Lower | `3285` | `3926` |
| Lower | `6127` | `6637` |
| Lower | `317116071080832484296` | `318074504000894442046` |
| Lower | `83469979725424174478331729809730267` | `85502696547951994893435301231119439` |
| Lower | `137776534734460517455939974039118972` | `139455137163392060011194483940745752` |
| Lower | `223930862430844634761048742929849405` | `224957833711344054904629785171865192` |
| Lower | `363773568712001880561990291539501233` | `364412970874736114915824269112610945` |

## 4. The exact threshold at rank 57

**Theorem 3.** $K(57)=2057$, an increase of 36 arms from $K(56)=2021$ [1, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{56}|-|E_{D-2}|$.

| Arms | Spans tested | $D-56$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,051 | 2,047 | 1,991 | 58 | 57 | 56 |
| 2,053 | 2,049 | 1,993 | 58 | 57 | 56 |
| 2,055 | 2,051 | 1,995 | 58 | 57 | 56 |
| **2,057** | **2,053** | **1,997** | **57** | **58** | **57** |
| 2,059 | 2,055 | 1,999 | 57 | 58 | 57 |
| 2,061 | 2,057 | 2,001 | 57 | 58 | 57 |

Failure at 2,055 gives the lower bound. The scan proves success at 2,057. The certificate begins at 2,059, overlapping the last two rows.

## 5. A certificate from 2,059 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=56$ and $m\ge1029$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$

Thus $P_q$ is recovered exactly from 65 consecutive integer arguments beginning at 1029. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<56$, a common denominator for $E_p-E_{p+1}$ is

$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1029+y$. In every one of the 56 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=124$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$(Aj+C)c_j+Ajc_{j-1}.$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting

$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$

The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=378$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le378$. These $\binom{380}{2}=72{,}010$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 51,678 | 20,332 | 0 |
| $(0,600)$ | $-$ | 51,357 | 20,653 | 0 |
| $(1200,-124)$ | $+$ | 68,904 | 3,106 | 0 |
| $(1200,-124)$ | $-$ | 68,847 | 3,163 | 0 |

At the first base the first positive horizontal orders are 56 for plus and 57 for minus. Take the least $a$ of the parity of $s$ at or above each order. For even $s$ use 56 and 58 respectively, and for odd $s$ use 57 for both. Plus requires $2m-s\ge56$ and minus is needed only for $2m-s\ge57$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1029,\lceil(s+56)/2\rceil)$. Of 4,788 signed rows, 3,821 are already nonnegative. For the other 967, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 198 minus rows vanish at the base, all at $s=2m_0-56$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

## 7. Shortest chains for every 149-arm pool

Number the leaves modulo 149. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{21903}$ pools the distance is 75 moves. Put $C=148!/2^{74}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod149,(v-b)\bmod149\big).$$

**Proof.** Each of the 149 rim arcs must be deleted, requiring at least 75 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 150 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $149\cdot147=21{,}903$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le75$, giving $\binom{75}{2}=2775$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=148$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 294 | 147 | 10,952 | 804,898 |
| Forward | 10,731 | 146 | 29,767,794 | 10,731 |
| Interior backward | 10,585 | 145 | 28,590,085 | 783,290 |
| One boundary contact | 292 | 146 | 286,306 | 523,994 |
| Both boundary contacts | 1 | 1 | 74 | 2,701 |
| **Total** | **21,903** | **585** | **58,655,211** | **2,125,614** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/10878$. Allowing all optional arcs gives the reduced ratio

$$\frac{N_b(S_{\rm full})}{C}=\frac{888942344657594032353952563035969934343274602706102059603838810897}{61628533144323319805041019214872667122623244842250953166565600}.$$

## 8. Reproduction and scope of the checks

Run `python scripts/verify.py` from the extracted archive with 64-bit Python 3.10 or later and Node.js 18 or later. The launcher checks the manifest and runs the calculations sequentially. It applies a 27,500,000,000-byte job limit on Windows. The recorded runs used Linux.

**Small ranges.** For $2\le q\le12$, $1\le p<q$, $\gcd(p,q)=1$ and $1\le a\le6$ we used the synthetic input

$$
 T=(q-1)(q+2)/2+((pq+37a)\bmod(q^2+1)).
$$

For every nonempty subinterval $[l,r]\subseteq[q,Q-1]$, initialize both levels at $B(l-1)$. All 127,427 comparisons of full run lists and final levels agreed with successive addition. Sixteen endpoint tests involved an equality with a running level. For the GST slope, summation from 1 through 10,154,449 gave $A=148{,}779{,}427{,}848{,}164$. The 10,153,449 decisions after 1,000 gave the same runs.

**Large ranges.** A second method splits at every exceptional residue and isolates the terminal step. It uses another prefix sum, bisects on the adjacent change for a peak, and bisects again for crossings. The six searches used 68, 147, 373, 675, 965 and 2,069 pieces. All endpoints agreed. The last records matched the earlier extrema [1]. We also checked 2,656 tail cases with exact ties, clipped cells and synthetic partial quotients up to $10^{100}+1$. These artificial digits make no prediction about this slope.

**Rank and pool checks.** The direct and moment sums agree on 12,312 spans. The certificate checks 56 adjacent comparisons, 288,040 mixed differences and 4,788 signed rows. For 149 arms the interior weight check covers 145 spans and 10,585 labelled arcs. Five-arm state enumeration checks 45 bins. The 147-arm arc and timing tables agree byte for byte with [1].

**Checking the translation.** In each signed row the program adds a power of two $c>\max_j |c_j|$ to every coefficient before packing. Convolution with the reversed binomial row of order $m_0$ then has entries below $2c\,2^{m_0}$. A radix larger than this bound prevents carries. Subtracting the known offset from each digit recovers the signed Vandermonde coefficients exactly.

**Two reconstructions.** Each profile stores its first row, its diagonal $j=i+1$ for $i\ge2$, and two difference arrays. For fixed $j$ the change from $j$ to $j+1$ is affine in $i\ge2$. A common divisor and signed base-36 differences encode the arrays. The Python decoder agrees with the Node.js formula on all 1,623,375 integers. Both streams give 60,780,825 rows plus a header, totaling 14,468,571,267 bytes. Their common SHA-256 is

`d9b910e34556b2780ee41b4dc813918a360b83c621ddab73ba56bc554c3a4b7b`

These comparisons share the cited mathematical inputs. The degree bounds and coefficient signs in §§5–6 extend the finite rank computation to all larger odd sizes.

## Relation to earlier work

Reference [7] describes the recurrent words in the increments of $K(r)$. Reference [2] counts their first-arrival vectors, and [3] proves that the cumulative count has growth exponent two while the normalized ratio oscillates. Reference [1] locates all extrema on a subinterval with at most four candidates per direction.

A final maximum alone does not give the earlier record positions. Theorem 1 controls the entire sequence of record changes. Its lower-record argument depends on the adjacency of $t-1$ and $t$. Theorem 2 uses a second quadratic in the cell index to skip arbitrarily many exceptional residues.

The computations for rank 57 and the 149-arm pools specialize [4–6]. Neither is a premise of the record theorems.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.106 — Exact Extrema and Record Values of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 147-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784807

[2] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[3] Okino, K. (2026). Generative Structural Theory v2.105 — The Growth Exponent of Cumulative Counts of Full Collection Processes, Oscillation after Quadratic Normalization, and Shortest-Chain Counts for Every 145-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784789

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[7] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

© 2026 Koji Okino · CC BY 4.0
