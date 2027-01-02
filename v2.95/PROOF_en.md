# Generative Structural Theory v2.95 — Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24715546

**Abstract.** Among sufficiently late blocks of $h$ consecutive increments of the least stabilization threshold, exactly $h+1$ patterns recur, for each fixed $h$. Their limiting frequencies are the lengths of intervals cut out by an irrational rotation. The six-increment case has seven patterns, whose frequencies we give exactly. We also certify the least threshold at rank 45 and count shortest chains for every fixed pool of optional arcs on 125 arms.

## 1. From counts in a window to ordered patterns

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ has $2\le v<u\le 2m-1$, span $d=u-v$, and offset $p=D-d$ from the longest span $D=2m-3$. Rank each distinct span once by decreasing absolute discrepancy $|E_p|$ for the corrected approximation (§3). Let $K(r)$ be the least odd size from which the $r$ longest spans occupy the first $r$ places in strict order of decreasing span at every odd size. A missing span or a tie in a required comparison fails the condition.

Write $\Delta_r=K(r+1)-K(r)$. Eventually $\Delta_r\in\{36,38\}$ [2]. Encode 36 by 0 and 38 by 1. The density of 1 is $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive root of
$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$
It lies strictly between 36.3799337236384 and 36.3799337236385. A rational root of this monic polynomial would be an integer, so $\alpha$ is irrational.

**Theorem 1 (finite patterns).** Fix $h\ge1$. Partition $[0,1)$ at $\{-j\alpha\}$ for $0\le j\le h$, taking each interval closed on the left and open on the right. The intervals label distinct words of length $h$. With $\theta$ in an interval, the letter at position $j$ is
$$w_j(\theta)=\lfloor\theta+j\alpha\rfloor-\lfloor\theta+(j-1)\alpha\rfloor,\qquad 1\le j\le h.$$
Every sufficiently late GST block is one of these $h+1$ words. Each occurs with natural frequency equal to its interval length among all starting ranks. The starting rank after which the restriction holds may depend on $h$.

<!-- page -->
## 2. Proof and the seven six-increment patterns

**All sufficiently late blocks.** Let $S_j$ count the ones in the first $j$ positions of an actual block, with $S_0=0$. Apply the window theorem [1, Theorem 1] simultaneously to lengths $1,\ldots,h$. For $0\le i<j\le h$, the integer $S_j-S_i$ is a floor or ceiling of $(j-i)\alpha$. Hence, with $z_j=S_j-j\alpha$, one has $|z_j-z_i|<1$. Set $\theta=\max_j z_j$. Since $z_0=0$, the oscillation bound gives $0\le\theta<1$ and $z_j\le\theta<z_j+1$ for every $j$. Thus $S_j=\lfloor\theta+j\alpha\rfloor$ simultaneously.

As $\theta$ increases from 0 to 1, each nonconstant prefix floor jumps at its single cut $\{-j\alpha\}$ for $1\le j\le h$. The cuts are distinct. Prefix floors never decrease, so two distinct intervals have different prefix vectors and therefore different words. This gives the restriction even at exceptional starting ranks sufficiently far along the sequence.

**Frequencies.** Put $c=\liminf_r(K(r)-\lambda r)$, $y_r=(\lambda r+c-1)/2$ and $o_r=3+2\lfloor y_r\rfloor$. By [2, Theorem 2 and its proof], $\{y_r\}$ is uniformly distributed, and $A=\{r:K(r)\ne o_r\}$ has natural density zero. The union of shifts $\bigcup_{j=0}^h(A-j)$ still has density zero. Outside this union all $h+1$ endpoints agree with $o_{r+j}$. Since $y_{r+j}=y_r+18j+j\alpha$, the actual prefix counts there are $\lfloor\{y_r\}+j\alpha\rfloor$. Uniform distribution gives each interval its length as its limiting frequency. Each length is positive, proving recurrence arbitrarily far out. This identifies, for each fixed length, the GST words and frequencies with those of the Sturmian rotation coding [4, §2.3].

**Six increments.** The cuts in increasing order are $0,1-5\alpha,1-4\alpha,1-3\alpha,1-2\alpha,1-\alpha,2-6\alpha$, followed by 1. Positions are numbered from the start of the block.

| Positions of 38 | Words | Frequency per word | Percentage per word |
|:---|---:|:---|---:|
| 1 only or 6 only | 2 | $1-5\alpha$ | 5.0166% |
| 2, 3, 4 or 5 only | 4 | $\alpha$ | 18.9967% |
| Both 1 and 6 | 1 | $6\alpha-1$ | 13.9801% |

The unrounded total is $2(1-5\alpha)+4\alpha+(6\alpha-1)=1$. Rounding each percentage separately gives 100.0001% when weighted by the number of words.

<!-- page -->
## 3. The exact threshold at rank 45

**Theorem 2.** $K(45)=1621$. Its increase from $K(44)=1585$ [1, Theorem 3] is 36 arms.

For the finite comparison set $n=2m$, $s=d+3$, $t=s/n$ and $p=n-s$. Write $R$ for the interior chord weight divided by $n!/2^m$. The signed discrepancy is
$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R),$$
$$E_p=\frac{t^2}{(2-t)^2}-\frac{1}{m}\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf1_{s=4}}{2}\right)-Z.$$
Evaluate the all-span binomial moments and five special rows $4\le s\le8$ [1, §3] in exact rational arithmetic. The strict prefix is the number of longest spans already occupying their required places. The archive gives the signed rational margins $|E_{44}|-|E_{D-2}|$.

| Arms | Spans compared | Candidate $D-44$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,619 | 1,615 | 1,571 | 46 | 45 | 44 |
| 1,621 | 1,617 | 1,573 | 45 | 46 | 45 |

**Certificate from 1,623 arms onward.** Fix $q=44$ and $m\ge811$. Write $(x)_j$ for a falling factorial and set
$$w=4m-s,\quad B=s(s-1)(s-2)\binom{2m}{s},\quad L=(2m+q)^4(2m)_{q+3}.$$
At $s=2m-q$ one has $(2m)_{q+3}=q!B$. The fixed-offset formula [3, §2] therefore gives the exact polynomial $P(m)=4mLE_q$ of degree at most $q+8$. For $4\le s\le2m-q$ expand the signed comparisons as
$$4mLw^4B(2m-s)_q\bigl(E_q\pm E_{2m-s}\bigr)=\sum_j b_j^\pm(s)\binom mj.$$
The multiplier is positive everywhere in this domain. To build the rows, multiplication by $um+v$ sends coefficient $b_j$ to $(uj+v)b_j+ujb_{j-1}$. For the longest-span order, translate the cleared rational differences $E_p-E_{p+1}$ to $m=811+y$ for $0\le p<44$. All 44 numerators and denominators have positive constant terms and nonnegative other coefficients. It remains to compare the last of these spans with all shorter spans in absolute value.

<!-- page -->
## 4. Positivity for all larger odd sizes

**Large spans.** Write $\nu=2q+12=100$, $a=2j-s$, $b=s-j$. On the support, $a\ge0$ and $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On each resulting quadrant the row normalization [3, §4] gives a polynomial
$$H^\pm(a,b)=b_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}$$
of total degree at most $3\nu+6=306$. The factor is positive. In the binomial-row basis a shift by $\ell\le\nu$ supplies $(b+\nu)_{\nu-\ell}(a)_{2\ell}$. The factor $(j-1)_{\nu+3}$ clears the residual linear denominators, giving the degree bound by the normalization identity. Thus $\binom{308}{2}=47{,}278$ mixed forward differences determine each signed polynomial at each base.

| Base $(a,b)$ | Positive, plus | Positive, minus | Negative, either sign |
|:---|---:|---:|---:|
| $(0,600)$ | 34,188 | 33,927 | 0 |
| $(1200,-100)$ | 45,066 | 45,021 | 0 |

All remaining differences vanish. In the Newton expansion at either base, the coefficients multiply products of nonnegative binomial coefficients at integer points of the quadrant. For strictness, the first positive orders on the horizontal edge at $(0,600)$ are 44 for plus and 45 for minus. Choose the smallest $a$ of the parity of $s$ at least the respective order. For plus $s\le2m-44$, and for minus take $s<2m-44$. Then $a\le2m-s$, $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The corresponding positive row contributes to the comparison.

**Small spans.** For $4\le s\le2397$ take $m_0=\max(811,\lceil(s+44)/2\rceil)$. Among 4,788 signed rows, 759 require translation to the basis $\binom{m-m_0}{j}$ by Vandermonde’s identity. All coefficients after the required translations are nonnegative. Exactly 410 minus rows vanish at their base, each with $s=2m_0-44$ and positive first difference there. Every other base value is positive.

The endpoint plus comparison gives $E_{44}>0$. At every shorter span both signs are strict, so $|E_{2m-s}|<E_{44}$. Together with the adjacent comparisons this proves the required order for all $m\ge811$. Success at 1,621 and failure at 1,619 give the stated least threshold.

<!-- page -->
## 5. Shortest chains for every 125-arm pool

Label the leaves modulo 125. The allowed arcs are the directed rim, both hub spokes at each leaf, and a fixed pool $S$ of optional directed leaf arcs excluding loops and rim arcs. States are spanning inclusion-minimal strongly connected subgraphs. A move changes the state and deletes at most two arcs. The initial state contains the rim and both spokes at a prescribed leaf $b$. The target contains exactly the spokes. Chains are counted as sequences of states.

**Theorem 3.** Every starting leaf and every one of the $2^{15375}$ pools has shortest distance 63. Put $C=124!/2^{62}$. With $w(u,v)$ the number of shortest chains using arc $u\to v$ at start zero, the number for any prescribed pool and start is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod125,(v-b)\bmod125\big).$$

**Proof.** Removing all 125 rim arcs needs at least 63 moves. The odd-star empty-pool construction attains 63 and contributes exactly $3C$ chains at each start [1, §5 and references therein]. A shortest chain has 126 deletion slots. Every optional arc it uses must leave before the target, so at most one is used, once introduced and once removed. Inclusion-minimality depends only on the arcs present in a state. Enlarging the pool therefore preserves the chains using a given optional arc. The disjoint classes add, and rotation of the labels proves the formula.

For start zero, each labelled arc has $\binom{63}{2}=1953$ introduction–removal pairs $1\le i<j\le63$. Profiles are indexed by family and span, and each count column includes the multiplicity of labelled arcs.

| Arc family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 246 | 123 | 7,688 | 472,750 |
| Forward | 7,503 | 122 | 14,645,856 | 7,503 |
| Interior backward | 7,381 | 121 | 13,957,471 | 457,622 |
| One boundary contact | 244 | 122 | 170,190 | 306,342 |
| Both boundary contacts | 1 | 1 | 62 | 1,891 |
| **Total** | **15,375** | **489** | **28,781,267** | **1,246,108** |

The empty pool gives $3C$. The singleton $b\to b+2$ gives $3C+C/7626$. For the full pool the reduced ratio is
$$\frac{N_b(S_{\rm full})}{C}=\frac{32930131160786711045846594543408403213716144704366002631}{3259578258432439046941072640453916006446496482909616}.$$

<!-- page -->
## 6. Reproducing the computations

Extract the ZIP and run **python scripts/verify.py**. Python and Node.js replay the checks using integers and rational numbers. The README gives the command for evaluating a prescribed pool and start.

**Circle partition.** The verifier brackets the positive polynomial root, certifies the order of cuts, and obtains all seven words and exact interval lengths at $h=6$. It checks the percentages by rational bounds. For example $100(1-5\alpha)$ lies strictly between 5.016569090375 and 5.016569090400. The corresponding bounds for $100\alpha$ are 18.996686181920 and 18.996686181925, and for $100(6\alpha-1)$ they are 13.980117091520 and 13.980117091550. The code also checks lengths 1 through 12. The proof in §2 applies to every fixed length.

**Rank 45.** The scan recomputes both all-span rankings and exact margins. The infinite certificate reconstructs the endpoint polynomial, the four triangular Newton tables, the finite span rows and the 44 adjacent comparisons. The counts in §4 are obtained by replaying these integer computations.

**Timing tables.** The direct formulas [3, §5 and references therein] and the decoder use separate implementations. The decoder reconstructs all counts from packed first rows, diagonals and removal-time changes with their introduction-time slopes. It compares each of the 955,017 reconstructed profile entries with its direct integer value. Both streams, ordered by tail, head, introduction and removal, have 30,027,375 data rows and 5,730,513,808 bytes including the header. Their SHA-256 digests coincide. All 121 interior-span weights also agree with the discrepancy formula, and five-arm state enumeration checks 45 timing bins. Replaying the 123-arm arc and packed timing tables gives byte equality with the v2.94 distribution.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.94. Spacing of 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 123-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715528](https://doi.org/10.5281/zenodo.24715528).

[2] Okino, K. (2026). Generative Structural Theory v2.93. Increments and Error Distribution of the Least Stabilization Threshold and Shortest-Chain Counts for Every 121-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715504](https://doi.org/10.5281/zenodo.24715504).

[3] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[4] Alessandri, P., and Berthé, V. (1998). Three distance theorems and combinatorics on words. L’Enseignement Mathématique, 44(1–2), 103–132. [DOI 10.5169/seals-63900](https://doi.org/10.5169/seals-63900).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.
