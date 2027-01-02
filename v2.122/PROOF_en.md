# Generative Structural Theory v2.122

## Optimal First Queries in 81,788,928 Interval Repertoires, Necessary and Sufficient Additional Types at Three Errors, and Shortest-Chain Counts for Every 179-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
7 December 2026 · DOI 10.5281/zenodo.24860251

### Abstract

For an interval experiment with 42 observational classes, one additional query type changes the cost of starting at index 5177 from 16 to 15 at three substitutions. The necessary and sufficient type is represented by index 20177. At four or more substitutions even the full mixed family cannot recover the extra call. We give the exact cost of each prescribed start in all 81,788,928 interval repertoires containing a minimum one. With all 41 interval types available the numbers of optimal starts are 30, 4, 39, 38 and 36 at budgets 0, 1, 2, 3 and at least 4. These lists persist if all mixed queries are permitted after the initial interval. We also obtain K(72)=2603 and a formula for every pool on 179 arms.

## 1. Experiment and scope

We use the experiment, representative reduction and numbering of [1–3]. The trusted indexed increment tail (354,1,0) fixes denominator 1,003,944. Its acquisition is outside the cost. The 70 compatible continued-fraction histories beginning with 5 form 42 observational classes in the order of data/design115.json. A trial appends c,1 to the same prefix. The next digits allowing two runs each of strict upper and lower records of A(H)/H² in one convergent-denominator block form the interval I_c. Here A(H) sums counts of positive-frequency first-arrival vectors of increment patterns of K through length H. Both endpoints are read as one symbol. A type represents an equality partition within a modality. The 41 interval types are I={81,…,121}. The mixed family also has 37 increment and 44 count types.

An adversary can substitute up to e ordinary replies and mark up to u other calls as erased. The nonnegative integer budgets are known. Repetition is permitted. The first query is the first physical call. An unregistered ordinary symbol can be mapped to any registered symbol without increasing any mismatch count.

We consider P contained in I and containing at least one of the 14 minimum separating sets of 17 interval types. Their union U has 21 types. In [1], the 78 possible intersections P ∩ U consist of
\[
 F=\{86,89,90,91,92,94,97,106,108,110,113,117,120\}
\]
together with a nonempty selection from each of (85,93), (99,100), (101,102), (103,104), meeting {100,102,104}. The other 20 types are free. The unique intersection and the independently chosen complement give
\[
 3(3^3-1)\,2^{20}=81,788,928 .
\]
We make no classification claim for repertoires lacking a minimum subrepertoire.

## 2. Exact rule

**Theorem 1.** Write D₀=5, D₁=8 and D_e=3e+6 for e≥2. For each q in P the exact prescribed cost is
\[
 T_{P,q}(e,u)=D_e+u+\mathbf1_{\{q\notin S_e(P)\}} .
\]

| e | How to obtain the optimal starts S_e(P) |
|---|---|
| 0 | Remove 82,83,84,85,87,88,96,99,101,103,105 from P. |
| 1 | Keep 91,107,116 when present. Also keep 90 exactly when P contains 102 or 104. |
| 2 | Remove 82 and 83. Also remove 96 if 104 is absent. |
| 3 | Remove 82,83,96. Also remove 87 if 107 is absent, and 99 if 116 is absent. |
| ≥4 | Remove 82,83,87,96,99. |

There are 2,320,498,688 pairs (P,q). The numbers of optimal pairs in the five rows are 1,819,279,360, 239,075,328, 2,226,126,848, 2,150,629,376 and 2,103,443,456. To reproduce these totals, enumerate the 78 intersections and the eight choices of {87,107,116}. Among the remaining 17 outside types, each is present in half of the 2^17 completions and none controls eligibility of another type. Sum the rule by linearity.

**Corollary 2.** With P=I the five counts are 30,4,39,38,36. They and the actual lists are unchanged if after the prescribed interval all 122 mixed types become available. This statement keeps the first query in I. It does not classify arbitrary mixed starts or mixed continuations for restricted P.

In particular the following three dependencies are necessary and sufficient in the interval model whenever the indicated first type belongs to P.

| First type | Representative | e | Required type | Representative | Cost with / without, u=0 |
|---|---:|---:|---|---:|---|
| 96 | 4519 | 2 | 104 | 6017 | 12 / 13 |
| 87 | 1414 | 3 | 107 | 7079 | 15 / 16 |
| 99 | 5177 | 3 | 116 | 20177 | 15 / 16 |

A required type may be used repeatedly. These statements count available types, without a restriction on the number of ternary nodes.

## 3. The reductions

By [2], a minimum repertoire and the full mixed family both have unrestricted cost D_e without erasures. Inclusion gives this value for P. Ignoring a single prescribed call and using the common start 91 gives the upper bound D_e+1. As in [1, §3], repeating erased calls gives the upper bound with u erasures. Simulating u erasures immediately after the first ordinary call gives the lower bound with the same prescribed start. A branch ending during the simulation takes only one ordinary call and the unrestricted lower bound leaves at least one. Thus we need only decide success at D_e without erasures.

Use G₀=[0,12], G₁=[13,35], G₂=[36,41]. Every interval type except 81 names one range on each reply. All internal cuts are implementable in each range by a type of the minimum subrepertoire, merging answers without creating errors. Each of the 14 times 39 witnesses is checked. A middle cut k places k labels to the left in local order 0,…,22.

For clarity we use a version of the common-start argument for **unequal initial residual credits** b_i≤e. For depth d≥2e+1, suppose that all three local strategies start at one common range-separating query and all subsequent queries are range-separating. Pad to d. After any prefix of length at least d−2z, at most one label i can have local mismatches at most b_i−z. Otherwise answer the last at most 2z calls by alternating charges when two truths differ, preserving both labels. Ask the common first question. Advance only the named range. Thereafter ask the next query of the last named range and advance it only if the range repeats. Count every ordinary reply globally. For a feasible label, z foreign answers cost z credits and at most z additional advances on returns. Its local prefix meets the preceding criterion. The feasible range is unique by strict majority. This proves sufficiency, also when some b_i are negative. Necessity by restriction needs no range-separation assumption.

For e≥2 and a range-separating first query, both outer ranges may ignore the first answer locally and use the 13-label strategy of [2] in 3e+5 calls, padding the six-label range. All interval first types except 82,83,87,96,99 refine a cut from 3 through 20 on G₁. Lemma 3 of [1] handles these cuts for all e≥2. Type 81 requires the separate assembly in §5. Types 82 and 83 are constant on G₁. Their truthful branch leaves the original middle problem, which itself needs D_e even for mixed queries [2, §7].

## 4. Finite tests for the small and exceptional cases

For a local state let X_i be the mask of labels with i substitutions left. The transition on a reply block R is
\[
 X'_i=(X_i\cap R)\cup(X_{i+1}\setminus R),
 \qquad X_{e+1}=\varnothing .
\]
At most one live label gives success. With several labels, depth zero gives failure. At positive depth some query must have every child successful one level down. Constants contract on the truthful branch. Replies with no live truth can be mapped to a live symbol. A finer partition simulates a coarser one, so maximal partitions suffice. On any subset with at most two truths per query, the binary volume bound, pair bound and triple bound of §6 prune losing states. These are exact tests with strictly decreasing depths.

The fourteen distinct central ternary partitions of the intervals have representatives
\[
 97,98,100,102,104,106,107,108,110,113,116,117,118,120.
\]
Types 109 and 111 duplicate 110 there, and 114 duplicates 113. The seven types H={97,106,108,110,113,117,120} belong to every P. All other central interval actions are cuts or constants. The program classify122.py carries out these tests.

* At e=0,1 force each interval root and permit the largest mixed continuation on G₁. The successful starts are exactly the full-set lists in Theorem 1. Using just ordered cuts and H gives the same positive entries except 90 at e=1. In that case either 102 or 104 suffices in addition. With both missing, even all remaining interval partitions fail. The two outer ranges are checked separately by exact ordered recursion after each positive range-separating first query.
* At e=2, type 87 works with cuts and 108, and 99 works with cuts and 117. Type 96 works with cuts and H plus 104. Without 104 it fails even with every other interval partition.
* At e=3, type 87 works with cuts and 107 alone as its ternary option. Type 99 works with cuts and 116 alone. Removing the respective ternary type leaves a losing large-answer state even with all other interval partitions. For 87 the difficult answer agrees with the first 21 labels, for 99 with the last 21. Each positive construction is walked through all child states. The supplied search visits 3,026 and 3,048 distinct nonterminal state/deadline pairs, respectively. These are implementation diagnostics: a different order of equally valid choices can produce different successful trees and counts. They are not invariants asserted by the theorem.

The failed tests without a specified helper use only interval continuations. Sections 3 and 6 supply the mixed exclusions needed for Corollary 2.

## 5. Type 81 and its ambiguous answer

The first query I₁ has blocks [0,21], [22,35] and [36,41]. Only the first crosses a range boundary. For either pure answer use the branch of a hypothetical first query that splits the crossing block at 13 and keeps the other two blocks unchanged. This refined root is constant on each outer range and cut 9 on G₁. Its pure branches leave exactly the actual residual credits. The root is used only for this argument. If a range is revisited before its local root has advanced, implement that pending root with type 120 (index 63011) on the middle range, merging its last two local symbols to obtain cut 9. On either outer range use type 94 and merge all local symbols to the single root symbol. Both types belong to every minimum repertoire and separate the ranges. A returning reply itself does not advance the local strategy; the pending query is used on the next call. The later continuations use available cuts and H. At zero errors, 13 outer and 6 outer labels each fit four further binary calls, and the middle root works by §4. At e≥2 use [1, Lemma 3] and the outer strategy. At e=1 the middle lower test already excludes 81.

After the crossing reply at e=0, type 97 splits the 13 outer labels into 7 and 6 and the first nine middle labels into 1 and 8, distinguishing the ranges. Three binary calls finish. At e≥2 the residual depth is 3e+5 and the new common first question is type 94. On G₀ it makes cut 6, the opening comparison of the 13-label pivot strategy (code 24). On G₂ all credits are e−1, so one may ignore 94 and use the 13-label strategy for e−1, with slack. On G₁ the first nine labels still have credit e and the other fourteen have e−1. Type 94 makes cut 15. For either reply R, after it the deadline is d=3e+4. The two normalized entries have least deadline 10 and
\[
 c_i=3b_i-d=-4-3\mathbf1_{\{i\ge9\}}-3\mathbf1_{\{i\notin R\}},
 \quad i=0,\ldots,22 .
\]

The new table data/after81.tsv proves both entries at all d=10+3h. It uses exactly the induction of [1, §§4–5]. Each row (ℓ,action,c) stands for all d=ℓ+3h with signed budgets (d+c_i)/3. A match adds 1 to c and a mismatch subtracts 2. Reflect to the smaller orientation and raise components below −18 to the smallest allowed congruent value. At zero time at most one component is nonnegative. An ordinary cut has two one-step edges. A pivot action 23+2j+s starts on side s of label j, with ℓ≤2 and all nonpivot components ≤−2. The two explicit paths are an outward reply and an inward followed by an outward reply. The interruption, restart and odd-transfer reductions of [1] apply unchanged. Each explicit edge enters another row at a smaller actual deadline or meets the strict weighted test \(\sum_i(151/200)^{-c_i}<7/4\). Thus induction applies even with cyclic row references.

The checker verifies 15,313 reachable rows and 30,626 explicit branches: 1,408 cuts, 13,905 pivots, 17,637 edges to rows and 12,989 weighted exits. It also checks the inherited 218 rows on 13 labels. The unequal-credit argument of §3 now applies to the suffix starting at 94. The original first answer was already charged once when forming those credits.

## 6. Lower bounds with arbitrary mixed continuations

The 122 labelled types induce 59 different partitions on G₁, 28 maximal under refinement. The six maximal contiguous ranges binary for every partition are [0,15], [1,16], [4,17], [6,19], [8,21] and [9,22] in local numbering. They are reconstructed from the actual reply masks by verify_lower.py. On a binary subset two labels with credits a,b need exactly a+b+1 calls by alternating possible charges and repeating a separator. For a triple the majority answer charges at most one per call. Adding the elapsed charges through the first elimination to the pair bound gives a+b+c+2. Also, failure is forced when
\[
 \sum_i |X_i|\sum_{j=0}^i\binom dj>2^d
\]
on the subset. After padding each error-position set gives a distinct binary reply word and different targets require disjoint words.

A binary failure on at least three live labels at depth d lifts to failure at d+3h on adding h to each live budget. For h>0 induct on d. At zero use the triple bound. Otherwise for each query take a losing child. At least three survivors permit induction. With exactly two, a+b+1>d−1. A just-eliminated zero-credit label returns with h−1, so the raised triple requires at least a+b+1+3h>(d−1)+3h. Additional survivors may be discarded. This is the lift in [1, §8].

The certificates use local masks in increasing credit order. For every nonconstant maximal action a reply leads to a binary triple or volume obstruction with at least three labels, or a previously proved row. A constant action contracts on the truthful branch of a shortest solution. Every referenced child has one fewer call. The checks below count all 28 maximal actions per row.

| First and base e | Rows | Actions | Constant | Triple | Volume | Earlier |
|---|---:|---:|---:|---:|---:|---:|
| 96 at 3 | 1,850 | 51,800 | 1,113 | 39,239 | 8,075 | 3,373 |
| 87 and 99 at 4 | 10,157 | 284,396 | 9,824 | 239,367 | 15,247 | 19,958 |

At 96 the 22-label answer gives one label budget 2 and the rest 3 at depth 14. At 87 and 99 the 21-label answers give the two disagreeing labels budget 3 and all others 4 at depth 17, on opposite ends. The lifted rows exclude 14+3h and 17+3h further calls respectively. Together with §§3–5 and the one-call fallback this proves Theorem 1 and Corollary 2.

## 7. Rank 72

**Theorem 3.** K(72)=2603=K(71)+36. As in [1, §§10–11], rank interior backward spans of the (2m+1)-arm star by decreasing absolute signed error. The threshold is the least odd size from which the longest 72 permanently head the list in decreasing length. Direct sums and binomial moments agree on 18,179 spans for m=1297,…,1303. At 2601 arms span 2526 is 73rd and span 2 is 72nd. At 2603 arms span 2528 is 72nd and span 2 is 73rd.

Use the signed error and normalization lemmas of [1,4] with q=71, m≥1301, s=d+3, p=2m−s, w=4m−s. Write \(L_p=(2m+p)^4(2m)_{\underline{p+3}}, P_p=4mL_pE_p\). Degree at most p+8 permits interpolation. The 71 adjacent differences have nonnegative coefficients in the reduced numerators and denominators in m−1301 and positive constants. With \(E_{2m-s}=U_s/(4mw^4)-N/B\), expand
\[
 (2m-s)_{\underline{71}}\,[P_{71}w^4B\pm L_{71}(U_sB-4mw^4N)]
\]
in the binomial basis of m. For \(a=2j-s,\ b=s-j,\ \nu=154\), multiply coefficient j by \(2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\underline{\nu+3}}/(2^a j!)\). The factor is positive on the two quadrants and the degree bound is 468.

| Base and sign | Positive | Zero | Negative |
|---|---:|---:|---:|
| (0,600) + | 78,603 | 31,612 | 0 |
| (0,600) − | 78,207 | 32,008 | 0 |
| (1200,−154) + | 105,789 | 4,426 | 0 |
| (1200,−154) − | 105,717 | 4,498 | 0 |

These 440,860 mixed differences prove nonnegativity by Newton expansion. For s=a+2b≥2398, a≥0 and b≥−154 imply a≥1200 or b≥600. At the first base the least positive horizontal orders are 71 and 72. Take a=72 for even s, and 71 for plus or 73 for minus at odd s. Then b≥600 and j=(s+a)/2≤m by parity for p≥71 in plus and p>71 in minus. This gives strict positivity, including E₇₁>0 from plus at equality. For 4≤s≤2397 all 4,788 signed rows pass, with 1,225 translated by binomial addition to max(1301,ceil((s+71)/2)). Base values are positive and coefficients nonnegative. The failure at 2601 proves minimality.

## 8. Every fixed pool on 179 arms

**Theorem 4.** For any starting leaf b and any of the \(2^{31683}\) pools S, shortest length is 90. With \(C=178!/2^{89}\),
\[
 N_b(S)=3C+\sum_{(u,v)\in S} w((u-b)\bmod179,(v-b)\bmod179).
\]
The base consists of the directed rim and both directions between centre and leaves. A pool is any subset of the other 179·177 directed distinct-leaf arcs. States are inclusion-minimal strongly connected spanning subgraphs. A step deletes at most two arcs and permits simultaneous additions. Go from the rim with both centre arcs at b to the bidirectional star. Removing 179 rim arcs needs 90 steps, attained with the empty pool [5]. The remaining deletion slot permits at most one optional arc introduced once and later removed. Empty-pool chains contribute 3C. Partition the other chains by their unique optional arc and rotate both endpoints. Summing their timing counts as in [1,5] gives the formula. TIMING179.md specifies all terms, including f(175,d) in the interior. As a check w(0,2)=C/15753.

The 705 profiles have 4,005 time pairs each. All 2,823,525 entries agree with the integer formulas. Direct expansion and separate decoding of 126,890,415 labelled bins agree in 20 parts and overall. There are 123,182,051 positive and 3,708,364 zero bins. The cumulative 38,033,595,604 bytes including the header were streamed. The last part covers tails 171 through 178. The SHA-256 is 620994596a4a9acce232d861c89367b7a009749ad05acc06e9accb9771762ebc.

The proof uses previous results as cited. The computations are author-side checks. The full launcher recomputes the boundary witnesses, infinite-ray certificate and both timing streams. It does not constitute independent verification. References [1]–[5] are listed in REFERENCES.txt.
