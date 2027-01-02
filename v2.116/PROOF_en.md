# Generative Structural Theory v2.116 — Mixed Observations with Errors and Erasures, a Parity Law for Optimal Fixed Query Counts at Every Distance, and Shortest-Chain Counts for Every 167-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 2026-12-06  
DOI 10.5281/zenodo.24850351

**Abstract.** A known indexed increment tail leaves 70 continued-fraction histories in 42 distinguishable classes. Each query reads an increment, a count or an interval. If no type and index pair can be used twice, one can recover the class against at most $e$ substitutions and $u$ marked erasures exactly when $2e+u\le3$. The optimal adaptive worst-case cost is then $5+3e+u$. With one substitution, adaptivity reduces the minimum from 49 to eight readings. Adding one erasure changes the minima to 68 and nine.

With repetition allowed, the minimum mixed fixed cost is $16k+(k\bmod 2)$ at every required distance $k\ge1$. We give matching constructions and lower bounds for all seven choices of observation types. We also certify $K(66)=2385$ and count shortest chains for every fixed pool on 167 arms.

## 1. How many readings are necessary?

Two histories in this experiment have different answers at just four coordinates, even if we inspect every positive index. This pair sets an absolute limit on error correction without repetition. The table gives all feasible budgets and the minimum worst-case costs in that model.

| **Substitutions $e$** | **Erasures $u$** | **Distance $k$** | **Fixed** | **Adaptive** |
|---|---|---|---|---|
| 0 | 0 | 1 | 17 | 5 |
| 0 | 1 | 2 | 32 | 6 |
| 0 | 2 | 3 | 49 | 7 |
| 0 | 3 | 4 | 68 | 8 |
| 1 | 0 | 3 | **49** | **8** |
| 1 | 1 | 4 | **68** | **9** |

**Reading the table.** A fixed schedule is chosen before seeing any answers. An adaptive strategy chooses its next coordinate after each answer. Both costs count every reading, including an erasure. Equal values of $k=2e+u+1$ give equal fixed costs. One error at an unknown location requires one more adaptive step than two marked erasures.

**Why mix types?** At distance four, a count and an interval at the same index can separate the same pair of classes. They provide two distinct readings. Keeping these readings distinct is essential. None of the three two-type systems reaches distance four without repetition.

## 1.1. The histories and their observations

**Origin of the sequence.** On a star with $2m+1$ unit arms, order the interior backward spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§6). Let $K(j)$ be the least odd arm count from which the $j$ longest spans permanently occupy the first $j$ places in strict order, longest first. Its eventual increments take values 36 and 38 [1, §1].

Read overlapping length-$h$ patterns of these increments. Record how many increments have been read each time a previously unseen pattern appears. Write $S(h)$ for the number of distinct arrival vectors of positive limiting frequency over starting ranks. Set $A(H)=\sum_{h=1}^H S(h)$ and $R(H)=A(H)/H^2$. A window qualifies when the strict upper records and strict lower records of $R$ each form exactly two maximal consecutive runs. Compare each position with all earlier positions in the window. Exclude its first position and ties.

**The experiment.** Use the block law [1, §1.1] to define $S$ for any prefix $[0;5,\ldots]$, retaining any specified final one. This extension requires no graph realization. Given consecutive denominators $s<r$, append $c,1,v$ to the same prefix for each trial. Thus

$$
 p=cr+s,\qquad q=p+r,\qquad Q=vq+p.
$$

The first four counts are $5,6,7,5$. In each block $[q,Q-1]$ with preceding denominator $p$, set $S(Q-1)=Q$. For $q\le h\le Q-2$ set $S(h)=Q+q-2$ if $v=1$. For $v\ge2$ use

$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf{1}_{q\mid h+1-p} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2.
 \end{cases}
$$

Apply the law successively, including the blocks leading up to $q$. The admissible interval $I_c$ consists of those positive integers $v$ for which $[q,Q-1]$ contains a qualifying window. The endpoint tests in [1, §1.1] evaluate it by integer comparisons.

| **Type** | **Answer at $c\ge1$** | **Unit of observation** |
|---|---|---|
| $D$ | $\Delta_c=w_{c+1}-w_c$ | One increment |
| $w$ | $w_c=\vert I_c\vert $ | One count |
| $I$ | $(\min I_c,\max I_c)$ | One ordered pair |

A coordinate is a pair $(T,c)$. Different types may share an index. Without repetition a coordinate may occur only once along any path, even if erased. A substitution changes one answer arbitrarily. An erasure returns the special symbol “?”. Budgets are separate nonnegative integers. Corruption of an underlying value may affect several readings and must be charged accordingly.

## 1.2. A finite list for infinitely many indices

**Fixed side information.** We know the least eventual period $B=354$, its number $a=1$ of zero increments and the lower phase $j=0$ modulo $B$. Indices retain their original alignment. In particular the eventual zeros occur at $c\equiv353\pmod{354}$. The inverse in [1, §§1.2 and 4] gives $r=1{,}003{,}944$ and 70 possible predecessors $s$. The cost of obtaining this reliable tail is excluded.

At $Y=1416$ the scaled intercept [1, §1.2] is $\theta=-1511149059517/1422588648$ and $709/r=1/1416$. Solve

$$
 354z\le\theta+709s/r<354z+1,\qquad 1\le s<r
$$

for integer $z,s$. Keep pairs $(s,r)$ reducing to $(1,5)$ by reverse Euclidean division. This recovers each prefix.

| $z$ | **First possible $s$** | **Last possible $s$** | **Retained histories** |
|---|---|---|---|
| $-3$ | 359 | 1,774 | 23 |
| $-2$ | 501,623 | 503,038 | 31 |
| $-1$ | 1,002,887 | 1,003,943 | 16 |

Equality of entire sequences for any one of $D,w,I$ gives the same 42 classes [1, Theorem 4]. Their sizes $1,2,3,4,5,7$ have multiplicities $28,7,4,1,1,1$. The target is the class. Even unlimited exact queries cannot separate its members.

**Exact reduction.** Relative to a common reference interval, the two endpoint offsets are eventually constant for each predecessor. Indeed from its certified cutoff the endpoints are $2c+\lfloor c/354\rfloor+P(s)/354+1$ and $3c+J(s)$, where $P(s)=354z$ and $J(s)$ is constant [1, §§4–4.1]. The cutoffs range from 4,096 to 524,288. The replay checks all 1,331,200 intervals through the cutoffs, including the boundary inequalities, and uses the certified tail thereafter. In [1, §4.1] the cutoff follows by testing forward differences through order five for the polynomial sign conditions on the minimizing integer and the rounding margins.

Subtract the same reference answer from every class at a given coordinate. Equality of answers is unchanged. The count offset is the upper offset minus the lower. Its successive differences give the increment offsets. For counts and intervals, split at the union of all changes, including index 1. For increments only the preceding indices of changes can matter. The last nonconstant increment occurs at 477,191.

| **Nonconstant partitions** | $D$ | $w$ | $I$ |
|---|---|---|---|
| Distinct within each type | 37 | 44 | 41 |
| Maximal under refinement within each type | 36 | 40 | 27 |

The 122 type-labelled partitions give 117 distinct partitions when type labels are ignored. Of these, 36 are maximal under refinement. No partition has more than seven blocks. A constant query can be simulated for free by returning its true value, even in an adversarial model.

## 2. Distance, multiplicity and eventual periodicity

**Theorem 1.** A fixed schedule tolerates $e$ substitutions and $u$ erasures exactly when its minimum pairwise Hamming distance is at least $k=2e+u+1$. For any finite identifiable family with repeated queries allowed, let $F(k)$ be the minimum fixed cost at distance at least $k$. There are an integer $P\ge1$ and a rational $\rho$ such that, for all sufficiently large $k$,

$$
 \boxed{F(k+P)=F(k)+P\rho.}
$$

**Proof.** If the distance condition holds, removing at most $u$ positions leaves distances at least $2e+1$. No received word can lie within $e$ substitutions of two words. Conversely, for two words at distance at most $2e+u$, erase up to $u$ disagreements and split the rest into two sets of size at most $e$. Taking each word's symbols on one of the sets gives a common response within both budgets.

Even an infinite query set induces only finitely many partitions of a finite family. Index the rows of a matrix $M$ by unordered pairs of classes and the columns by partitions. Put $M_{ij,q}=1$ if $q$ separates $i,j$, and zero otherwise. A column used $x_q$ times contributes $x_q$ to each distance it separates. Hence

$$
 F(k)=\min\left\{\sum_q x_q : Mx\ge k\mathbf{1},\ x\in\mathbb{Z}_{\ge0}^{\,n}\right\},
$$

where $n$ is the number of columns. One may truncate any $x_q$ at $k$. Let $\rho$ be the minimum at demand one over real nonnegative variables. The truncated rational polytope has a rational optimal vertex. Clearing its denominators by $P$ gives $F(P)=P\rho$, since the scaled relaxation is a lower bound.

Concatenating schedules gives $F(k+P)\le F(k)+P\rho$. The gaps $F(k)-k\rho$ are therefore nonincreasing on each residue class modulo $P$. They are nonnegative multiples of $1/P$, so each sequence becomes constant. This proves the claim.

**Relation to earlier work.** Pair separation is the test cover problem [3]. Requiring several separations gives a multicover, as in redundant test sets [4]. Here one query can have several answers. Shen's theorem [6] gives eventual quasi-polynomiality for the bounded parametric integer program above, maximizing $-\sum x_q$. Rounding up a scaled fractional optimum gives $0\le F(k)-k\rho<n$ for $n>0$, so the residue polynomials have common slope $\rho$. We include the direct argument to exhibit a period. The exact law from $k=1$ in §3 needs additional information about these partitions.

## 3. Exact fixed costs with repeated readings

**Theorem 2.** Write $k=2h+\epsilon$ with $\epsilon\in\{0,1\}$. In each row a query may use any one of the indicated types. The formula holds for every positive integer $k$.

| **Types** | **Minimum fixed cost** | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
|---|---|---|---|---|---|
| $D$ | $41h+24\epsilon$ | 24 | 41 | 65 | 82 |
| $w$ | $18k$ | 18 | 36 | 54 | 72 |
| $I$ | $17k$ | 17 | 34 | 51 | 68 |
| $Dw$ | $17k+\epsilon$ | 18 | 34 | 52 | 68 |
| $DI$ | $16k+\epsilon$ | 17 | 32 | 49 | 64 |
| $wI$ | $17k$ | 17 | 34 | 51 | 68 |
| $DwI$ | $16k+\epsilon$ | **17** | **32** | **49** | **64** |

**Upper bounds.** Test the distance-one and distance-two schedules in `witness116.json` on all $\binom{42}{2}=861$ pairs. Concatenate $h$ copies of the second and $\epsilon$ copies of the first. Pairwise distances add. With all types and $u=0$, the formula becomes $F(2e+1)=32e+17$. Each additional correctable substitution costs 32 readings.

The following schedules attain the mixed bounds. The lists give indices. A superscript star means that the corresponding index is used twice in that row.

| **Distance** | **Type** | **Indices** |
|---|---|---|
| 1 | $D$ | 5859 |
|  | $I$ | 1060, 2123, 2477, 2831, 3185, 3539, 3893, 4601, 5309, 6017, |
|  |  | 6725, 7433, 8849, 13451, 23009, 63011 |
| 2 | $D$ | 5412, 5859, $7432^*$ |
|  | $I$ | $705^*,1060^*,2123^*,2477^*,2831^*,3185^*,3893^*,4601^*$, |
|  |  | 5309, 6017, $6725^*,8849^*,13451^*,23009^*,63011^*$ |

**Lower-bound method.** A finer partition separates every pair that the original separates. With repetitions, replace each column by a maximal refinement. For each pair of classes its separating columns form a set whose total multiplicity must be at least $k$. Call such a set a constraint. Disjoint constraints have disjoint costs. Column numbers below are zero-based indices in the ordered list of 122 entries reconstructed by `mix116.py`.

For $w$ and $I$ the certificate supplies 18 and 17 disjoint constraints, respectively. Since the count is a function of the interval, $wI$ has the same optimum as $I$, and $DwI$ the same as $DI$. These replacements use repetition. Availability of distinct coordinates matters in §4.

## 3.1. Why an odd distance costs more

**Two mixed families.** For $Dw$ and $DI$ there are respectively 15 and 14 disjoint constraints. Outside their union lie five mutually disjoint blocks of columns. Write $a,b,c,d,z$ for the numbers of readings in these blocks, counted with multiplicity.

| **Types** | $a$ | $b$ | $c$ | $d$ | $z$ |
|---|---|---|---|---|---|
| $Dw$ | $\{20,57,58\}$ | $\{22\}$ | $\{24,61,62\}$ | $\{23\}$ | $\{59,60\}$ |
| $DI$ | $\{20,100\}$ | $\{22\}$ | $\{24,104\}$ | $\{23\}$ | $\{102\}$ |

Six further constraints say that each of the following expressions is at least $k$.

$$
 a+b,\qquad c+d,\qquad b+d+z,\qquad a+c+z,\qquad a+d+z,\qquad b+c+z.
$$

The first two give a total of at least $2k$. At equality $z=0$. Every pair among the other four then sums to at least $k$. Complementary pairs sum to $2k$ together, so every pair sums to exactly $k$. This forces $a=b=c=d=k/2$. Integrality rules out equality for odd $k$, yielding the extra $\epsilon$ in both rows.

**Increments alone.** Sixteen disjoint constraints consist of the singleton columns

$$
 7,10,11,12,13,15,18,25,27,29,30,35
$$

and the sets $\{0,1\},\{6,14\},\{8,34\},\{4,5,19,21\}$. Outside these constraints put

$$
 A=\{17,20,22,23,24,26\},\qquad B=\{31,33,36\}.
$$

Each two-element subset within either set is a constraint, as is $\{i,9,j\}$ for every $i\in A$, $j\in B$.

For $m\ge3$ nonnegative integer entries with every pair sum at least $k$, the total is at least $mh+(m-1)\epsilon$. If the minimum $x$ is at most $h$, the total is at least $x+(m-1)(k-x)$, minimized at $x=h$. Otherwise every entry is at least $h+1$. At odd distance equality requires one $h$ and all other entries $h+1$.

Thus $A,B$ together cost at least $9h+7\epsilon$. For odd $k$, either this bound has slack or the two minima force column 9 to occur at least once. The resulting lower bound is $16k+9h+8\epsilon=41h+24\epsilon$. This proves Theorem 2.

**Period and slope.** In the full system, the 14 disjoint constraints and the two disjoint sums $a+b,c+d$ give a fractional lower bound of 16 at unit demand. Halving the 32-reading plan attains it. Thus $\rho=16$, and $F(k)-16k$ alternates between one and zero starting at $k=1$. Its least period is two.

The verifier reconstructs the exact separating sets of the witness pairs in `witness116.json` before checking disjointness.

## 4. Fixed schedules without repetition

**Theorem 3.** The following are the optimal fixed costs without repetition. A dash means that identification is impossible even adaptively. All entries for $k\ge5$ are impossible.

| **Types** | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
|---|---|---|---|---|
| $D$ | 24 | 41 | — | — |
| $w$ | 18 | — | — | — |
| $I$ | 17 | — | — | — |
| $Dw$ | 18 | 34 | 55 | — |
| $DI$ | 17 | 33 | 52 | — |
| $wI$ | 17 | 34 | — | — |
| $DwI$ | 17 | 32 | 49 | 68 |

**The limiting pair.** The complete offset records for $s=485,719$ agree except at the four coordinates below. The two rows represent distinct classes.

| $s$ | $\Delta_{2122}$ | $\Delta_{2123}$ | $w_{2123}$ | $I_{2123}$ |
|---|---|---|---|---|
| 485 | 1 | 0 | 2118 | $[4249,6366]$ |
| 719 | 0 | 1 | 2117 | $[4250,6366]$ |

Restrict the table to the permitted types. If at most $2e+u$ differences remain, use the common response construction of Theorem 1 on all coordinates in advance. Both inputs follow the same path under any strategy. No coordinate is used twice, so neither budget is exceeded. This proves every impossibility. Under the stronger rule of one reading per index across all types, at most two disagreements can be seen, precluding even one substitution.

**Attainment and optimality.** The file `witness116.json` supplies 16 distinct-coordinate schedules checked on all pairs. At $k=1$ use Theorem 2 for the lower bound. For larger $k$, cap each typed column by $m_q$, the smaller of $k$ and its number of available coordinates. For rational pair weights $y\ge0$, put $\ell=M^\top y$. From $Mx\ge k\mathbf{1}$ and $0\le x_q\le m_q$ we get

$$
 \sum_q x_q\ge k\sum_{i<j} y_{ij}-\sum_q m_q\max(0,\ell_q-1).
$$

To see the inequality, sum the weighted distance constraints and bound $(\ell_q-1)x_q$ by its positive part at capacity. The two terms evaluated from `fixed116.json` give the matching bounds.

| **Types** | $k=2$ | $k=3$ | $k=4$ |
|---|---|---|---|
| $D$ | $46-5$ |  |  |
| $Dw$ | $36-2$ | $63-8$ |  |
| $DI$ | $36-3$ | $60-8$ |  |
| $wI$ | $34-0$ |  |  |
| $DwI$ | $33-1$ | $51-2$ | $76-8$ |

## 5. The optimal adaptive depth

**Theorem 4.** With all three types and no repetition, a strategy exists exactly when $2e+u\le3$. Throughout this range its minimum worst-case depth is

$$
 \boxed{5+3e+u.}
$$

With repetition, the same formula holds for $e=0,1$ and every $u\ge0$.

**Lower bound without erasures.** Allow repetition, which can only help the questioner. In the search game with erroneous answers [5], the available questions here are restricted to the partitions of §1.2. It suffices to disprove success using the 36 maximal refinements. A refined answer maps to a coarser one by containment. A true answer stays true and a wrong one can become correct. Map any unknown ordinary symbol to an arbitrary ordinary answer. Thus a successful coarse strategy would work after refinement.

Let $S$ contain classes still able to spend one substitution and $T$ those with no substitution left. These sets are disjoint. For the block $B$ of classes giving a received answer, update

$$
 (S,T)\longmapsto\big(S\cap B,\ (T\cap B)\cup(S\setminus B)\big).
$$

The initial state is $(\varnothing,G)$ for zero errors or $(G,\varnothing)$ for one, where $G$ contains all 42 classes. A state is losing at depth $d$ if no strategy can guarantee identification within $d$ further queries.

**Terminal tests.** At most one surviving class needs no further query. With at least two survivors, depth zero fails. More than $7^d$ survivors cannot fit in the truthful leaves at depth $d$. At depth one, if $S$ is nonempty a member can imitate another survivor. At depth two, if two members of $S$ remain, return the first member's truth, then the second member's truth on the resulting branch. Either member can explain both answers using at most one substitution.

**Finite induction.** For each listed state and each maximal partition the checker finds a block whose successor at depth $d-1$ fails a terminal test or is already certified losing. It is enough for the adversary to use ordinary answers occurring somewhere in the partition. In increasing depth, 22,087 states give $22{,}087\cdot36=795{,}132$ checks. The roots at depths four and seven both lose. This argument uses no search heuristic.

| **Remaining depth** | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Listed states | 200 | 480 | 17,224 | 3,670 | 484 | 28 | 1 |

**Erasures.** Erase the first $u$ queries. There is no information yet and no substitution has been spent. Stopping earlier cannot distinguish the classes. Even granting all coordinates again leaves the preceding lower bound, giving $5+u$ or $8+u$. The limiting pair of §4 excludes the remaining budgets without repetition.

## 5.1. Attaining the bounds and decoding a reply

**Upper bound.** Each internal node of a stored tree specifies a type, an index and a map from answers to children. An erasure follows its own branch. Every possible true answer of a survivor has an ordinary branch. An unlisted ordinary answer must be wrong for every survivor, so redirecting it to the first ordinary branch cannot increase the number of errors. The program verifies that no coordinate recurs on a path.

| **Types** | $e$ | $u$ | **Maximum depth** | **Checked paths** |
|---|---|---|---|---|
| $DwI$ | 0 | 0 | 5 | 70 |
| $DwI$ | 0 | 1 | 6 | 339 |
| $DwI$ | 0 | 2 | 7 | 1,041 |
| $DwI$ | 0 | 3 | 8 | 2,548 |
| $DwI$ | 1 | 0 | 8 | 1,475 |
| $DwI$ | 1 | 1 | 9 | 10,355 |
| $DI$ | 1 | 0 | 8 | 1,475 |

For each of the 70 inputs the verifier branches on truth, each available wrong answer, one representative unlisted answer and erasure, subject to the budgets. All 17,303 paths return the correct class, counting fallback cases separately. With repetition one can retry each erased query until it receives an ordinary answer. This adds at most $u$ steps to the corresponding tree for $u=0$, proving Theorem 4.

**Two runs with the same initial faults.** For both inputs the first true interval is $[4958,7428]$. Increase its lower endpoint by one and erase the next answer. Each entry below gives the received value and the number of classes still consistent with the transcript.

| **Step** | **Query** | $s=485$ | **Left** | $s=719$ | **Left** |
|---|---|---|---|---|---|
| 1 | $I_{2477}$ | $[4959,7428]$ | 42 | $[4959,7428]$ | 42 |
| 2 | $I_{4601}$ | ? | 42 | ? | 42 |
| 3 | $I_{4955}$ | $[9921,14862]$ | 13 | $[9921,14862]$ | 13 |
| 4 | $\Delta_{704}$ | 1 | 7 | 1 | 7 |
| 5 | $\Delta_{1059}$ | 1 | 5 | 1 | 5 |
| 6 | $\Delta_{1060}$ | 0 | 3 | 0 | 3 |
| 7 | $\Delta_{2476}$ | 1 | 3 | 1 | 3 |
| 8 | $\Delta_{2122}$ | 1 | **1** | 0 | 2 |
| 9 | $\Delta_{2477}$ | — | — | 0 | **1** |

Step eight identifies $\{485,493,517,575\}$ on the left. On the right, $\{719,733\}$ and $\{823\}$ remain. The latter predicts 1 at step nine, leaving $\{719,733\}$. The second run attains the worst case. The lower bound for all strategies comes from the preceding induction.

## 6. The exact threshold at rank 66

**Theorem 5.** $K(66)=2385$, an increase of 36 arms from $K(65)=2349$ [1, Theorem 6].

For the rest of the rank calculation use $n=2m$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. Let $R$ be the weight of an interior backward chord at start zero divided by $n!/2^m$. The weight counts shortest chains using that chord (§9). Put

$$
F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R).
$$

The signed error of the corrected approximation is

$$
E_p=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf{1}_{s=4}}2\right)-Z.
$$

**Exact rows.** Let $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4(E_p+Z)$. Then

$$
E_p=\frac{UB-4mw^4N}{4mw^4B}.
$$

For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [1, §6]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is

$$
2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].
$$

Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [1, §6] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{65}|-|E_{D-2}|$.

| Arms | Spans tested | $D-65$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,377 | 2,373 | 2,308 | 67 | 66 | 65 |
| 2,379 | 2,375 | 2,310 | 67 | 66 | 65 |
| 2,381 | 2,377 | 2,312 | 67 | 66 | 65 |
| 2,383 | 2,379 | 2,314 | 67 | 66 | 65 |
| **2,385** | **2,381** | **2,316** | **66** | **67** | **66** |
| 2,387 | 2,383 | 2,318 | 66 | 67 | 66 |
| 2,389 | 2,385 | 2,320 | 66 | 67 | 66 |

Direct sums agree with binomial moments on all 16,653 spans. Failure at 2,383 gives the lower bound. The scan proves success at 2,385. The certificate starts at 2,387 and overlaps the last two rows.

## 7. A certificate from 2,387 arms onward

In Sections 7 and 8, $q$ denotes a span offset. Fix $q=65$ and $m\ge1193$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §6 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [1, §7] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 74 consecutive integer arguments beginning at 1193. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<65$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1193+y$. In every one of the 65 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=142$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$
(Aj+C)c_j+Ajc_{j-1}.
$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §6 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 8. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [1, §8] by setting

$$
H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.
$$

The factor is positive there. A shift by $\ell$ in §7 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$
(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.
$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=432$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le432$. These $\binom{434}{2}=93{,}961$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 67,158 | 26,803 | 0 |
| $(0,600)$ | $-$ | 66,792 | 27,169 | 0 |
| $(1200,-142)$ | $+$ | 90,090 | 3,871 | 0 |
| $(1200,-142)$ | $-$ | 90,024 | 3,937 | 0 |

The 375,844 mixed differences are nonnegative. At the first base the first positive horizontal orders are 65 for plus and 66 for minus. For even $s$ choose $a=66$ for both signs. For odd $s$ choose $a=65$ for plus and $a=67$ for minus. Plus is needed for $2m-s\ge65$ and minus for $2m-s\ge66$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1193,\lceil(s+65)/2\rceil)$. Of 4,788 signed rows, 3,666 have nonnegative coefficients. For the other 1,122, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 39 minus rows vanish at the base, all at $s=2m_0-65$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. This completes the proof of Theorem 5.

## 9. Shortest chains for every 167-arm pool

Number the leaves modulo 167. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 6.** For every starting leaf and every one of the $2^{27555}$ pools the distance is 84 moves. Put $C_0=166!/2^{83}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod167,(v-b)\bmod167\big).
$$

**Proof.** Each of the 167 rim arcs must be deleted, requiring at least 84 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [2, Theorem 1]. A shortest chain has 168 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [2, Theorem 2].

**Timing counts.** There are $167\cdot165=27{,}555$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le84$, giving $\binom{84}{2}=3486$ bins. The timing formulas [1, §9 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod167$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=166$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 330 | 165 | 13,778 | 1,136,602 |
| Forward | 13,530 | 164 | 47,152,050 | 13,530 |
| Interior backward | 13,366 | 163 | 45,484,498 | 1,109,378 |
| One boundary contact | 328 | 164 | 401,554 | 741,854 |
| Both boundary contacts | 1 | 1 | 83 | 3,403 |
| **Total** | **27,555** | **657** | **93,051,963** | **3,004,767** |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/13695$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{26488460751067153849205695284026275766333268062303513837469709579404357073}{1457860701278227531759912861549446633755315706345693752315609766516000}. 
$$

## 9.1. Reconstructing the labelled counts

Here are the timing rules used for the numerical specialization of [1, §9]. Let $x_{ij}$ denote $2^{83}$ times the count at introduction $i$ and removal $j$ for one arc of span $d$. Write $L_t=168-2t$ and $f(n,k)=(n)_k$ for $0\le k\le n$, zero otherwise. Empty sums vanish. For each family $w(u,v)=2^{-83}\sum_{i<j}x_{ij}$.

**Start-incident.** Only $i=1$ contributes. With $k=2(j-2)$,

$$
 x_{1j}=2(164-k)!\,f(d-2,k).
$$

In particular $d=2$ leaves only $j=2$, giving $2\cdot164!/166!=1/13695$ after division by the baseline $C_0$.

**Forward.** For the first row sum over $0\le t\le j-3$ with $2t\le d-2$. For later introductions the count is constant along the row.

$$
 x_{1j}=4\sum_t f(d-2,2t)(163-2t)!,\qquad
 x_{ij}=(16(84-i)-4)\,163!\quad(i>1).
$$

**Two boundary contacts.** Only $i=1$ contributes, with $x_{1j}=4\cdot165!$.

**One boundary contact.** Write $U_j=f(L_j,d-1)$ and $V_t=f(L_t,d)+2(t-2)(d-1)f(L_t-1,d-2)$. Then

$$
 \begin{aligned}
 x_{1j}&=2d(164-d)!\left[(165-d)U_j+2\sum_{t=2}^{j-1}V_t\right],\\
 x_{ij}&=4d(164-d)!\,U_j\qquad(i>1).
 \end{aligned}
$$

**Interior backward.** The first row vanishes. For $i>1$, put $z=L_i-1$, $P=f(163,d)$ and $B_i=4(P-f(z,d))+8z(P-f(z-1,d))$. Then

$$
 \begin{aligned}
 T_{it}&=2f(L_t,d)+(d-1)(4(t-i)-3)f(L_t-1,d-2),\\
 x_{ij}&=(163-d)!\left[B_i+8d(164-d)U_j+8d\sum_{t=i+1}^{j-1}T_{it}\right].
 \end{aligned}
$$

For $i\ge2$ the difference $x_{i,j+1}-x_{ij}$ is affine in $i$ at fixed $j$. The archive stores the first row, diagonal $j=i+1$, differences at $i=2$ and slopes. The decoder recovers each later row by addition. All 2,290,302 decoded integers agree with the formulas.

## 10. Reproduction and scope

Run `python -B verify.py` with assertions enabled, 64-bit Python 3.10 or later and Node.js 18 or later. The Windows launcher sets a 27,500,000,000-byte process-tree memory limit. The recorded run used Linux. Integer programming and a linear relaxation helped find plans and weights. The proof checks use integer and rational arithmetic.

**Observations.** The replay regenerates the histories, offsets and seven trees, checks the lower-bound states and runs 420 fixed simulations. A second script, `audit116.py`, starts from endpoint offsets alone. It rebuilds the capacities through distance four, checks all 30 schedules and propagates the remaining substitution budget of each class through each tree. Both checks use the same mathematical inputs.

**Rank and timing.** For each translated row, add a power of two $C>\max_j|c_j|$, convolve with the reversed binomial row in a radix exceeding $2C\,2^{m_0}$, then remove the offsets. Both 165-arm tables match [1] byte for byte. The direct and decoded 167-arm streams have 96,056,730 data rows and 26,398,803,609 bytes including the header. Their common SHA-256 is

`289dfdd0e111c1f89964950732ccfb25d2d256ff26d8d8e0510311e9eba899eb`

**Limits.** The exact query costs concern this aligned tail. We leave open the optimal adaptive depth for two or more substitutions with repeated readings, the effect of faults in the tail itself and the behaviour at other denominators. These are author-side checks.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.115 — Counting Exceptional Denominators, Moments of Indistinguishable History Counts, Optimal Fixed and Adaptive Observations, and Shortest-Chain Counts for Every 165-Arm Pool. Zenodo. DOI 10.5281/zenodo.24850341

[2] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[3] de Bontridder, K. M. J., Halldórsson, B. V., Halldórsson, M. M., Hurkens, C. A. J., Lenstra, J. K., Ravi, R., and Stougie, L. (2003). Approximation algorithms for the test cover problem. Mathematical Programming, 98, 477–491. [https://doi.org/10.1007/s10107-003-0414-6](https://doi.org/10.1007/s10107-003-0414-6)

[4] Cui, P. (2007). Improved Approximability Result for Test Set with Small Redundancy. arXiv:0705.2503. [https://doi.org/10.48550/arXiv.0705.2503](https://doi.org/10.48550/arXiv.0705.2503)

[5] Pelc, A. (2002). Searching games with errors—fifty years of coping with liars. Theoretical Computer Science, 270(1–2), 71–109. [https://doi.org/10.1016/S0304-3975(01)00303-6](https://doi.org/10.1016/S0304-3975(01)00303-6)

[6] Shen, B. (2018). Parametrizing an Integer Linear Program by an Integer. SIAM Journal on Discrete Mathematics, 32(1), 173–190. [https://doi.org/10.1137/16M1102458](https://doi.org/10.1137/16M1102458)

© 2026 Koji Okino · CC BY 4.0.
