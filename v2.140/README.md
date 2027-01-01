# Generative Structural Theory v2.140

## Counting Shortest Restarts of Optimal Coverage Lotteries, 260 Minimizing Allocations per Stable Block, Widening Gaps, Sharp Bounds at Every Degree, and Shortest-Chain Counts for Every 215-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 9, 2026 · DOI 10.5281/zenodo.24975418 · CC BY 4.0

The English paper is GST_v2.140_EN.pdf and its source text is PROOF_en.md. The Japanese proof is PROOF_ja.md. RANK90.md and TIMING215.md give the two continuing calculations. The inherited English proofs are earlier papers. ZENODO.txt contains the deposit metadata. These are author-side checks. Independent external verification remains open.

## A comparison at a fixed ticket count

All four examples below have 333 tickets. All take 333 removals to reach zero. Among the 231 movable allocations at this size they have the four smallest path counts, each attained once. Counts in the rightmost column are divided by the common minimum 2^61.

| ABCD | ACBD | ACDB | ADCB | CABD | CADB | CBAD | Quotient |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 91 | 0 | 0 | 20 | 90 | 91 | 41 | 1 |
| 91 | 1 | 0 | 19 | 88 | 92 | 42 | 20 |
| 91 | 0 | 1 | 19 | 89 | 91 | 42 | 40 |
| 91 | 2 | 0 | 18 | 86 | 93 | 43 | 180 |

All other orders have multiplicity zero. At exactly 33m+3 tickets with m at least 6 the four quotients are 1, 2m, 4m and 2m(m−1).

## What changes when sizes are pooled

The unrestricted shortest paths change one ticket per step while preserving optimality at every size. Identical copies of an order are indistinguishable. Write F for their count and B(N) for its minimum among movable starts of size N. By v2.139, B(N) is two raised to the number of positive integers up to N with residues 2, 8, 14, 17, 26 or 32 modulo 33. We compare Q = F/B(N) across a block of sizes 33m+1 through 33m+33. The value of B depends on the starting size.

There are 400 starts with Q = 1 in block zero and 260 in every subsequent block. For m at least 3 the five smallest distinct quotients across the block are 1, 2, 3, 4 and 2m with multiplicities 260, 37, 1, 2 and 227. The first three cutoffs for strict separation of successive groups are m = 3, 10 and 27. Any fixed number of these widening gaps occur simultaneously in sufficiently large blocks.

Stop each shortest path at the first boundary of the block, either 33m or 33m+33. A start on the upper boundary stops immediately. Take the largest combined ACBD and ACDB multiplicity at these stops, then truncate it at m to obtain J. For m positive the sharp bound is Q ≥ 2^J C(m,J). Here C denotes a binomial coefficient. Equality occurs 260 times at J = 0, 227 times at each intermediate J and 460 times at J = m. At fixed J < m, every family gives an exact polynomial of degree J with nonnegative integer coefficients in the binomial basis. The top class is a truncation and carries a separate bound.

The continuing results give K(90) = 3,259 and a formula for every pool of optional arcs on 215 arms. The stream of 99,663,002,160 bytes was hashed by two procedures using bounded buffers. Only the compressed profiles, weights, summaries and digests are distributed.

## Reproduction

Use a clean extraction, Python 3.10 or later with assertions enabled, and Node.js 20 or later on PATH. Only standard libraries are used. Choose one of the following commands from the archive root.

    python -B -X utf8 verify140.py --manifest-only
    python -B -X utf8 verify140.py --quick
    python -B -X utf8 verify140.py

The first compares the full file inventory and hashes. The second repeats ten numerical stages, compares neighborhoods in blocks 11 and 10, reconstructs high-degree prefix counts, tests the rank edges and audits the evidence. The third also regenerates the full rank certificate and hashes both complete streams. Keep generated logs outside the extraction. Use the sequential driver for the 27,500,000,000-byte calculation budget. See CHECKS.txt for observed runs and limits. Do not use -O. The --write switches and capture140.py are for generating evidence in a separate working copy.

The PDF can be rebuilt in a separate working copy with Pandoc 3, pdfLaTeX and the recommended fonts and extra LaTeX packages. Run `python paper/build.py`. This replaces the PDF. The distributed PDF carries Content Credentials. Building locally reproduces the typeset paper and does not add those credentials. Its binary hash will differ.

## Query an exact polynomial family

The positional arguments are r, type, p, ell and m. Here 1 ≤ r ≤ 33, N = 33m+r, type is the zero-based index at r in data/bases138.csv, and p and ell count ACBD and ACDB. The query requires a row in data/templates140.json and J = p+ell+h < m. The first two examples reproduce two rows at 333 tickets. The last addresses 33,000,000,003 tickets without enumerating the graph.

    python -B -X utf8 polynomial140.py 3 0 0 0 10
    python -B -X utf8 polynomial140.py 3 0 2 0 10
    python -B -X utf8 polynomial140.py 3 0 5 0 1000000000

Multiply quotient and each entry of by_exact_spares_divided_by_B by 2^B_exponent for unscaled counts. Missing spare keys mean zero. The output omits the expanded Newton vector above degree 64. The terms still give the exact count. Large degrees can cost substantial time and output space even when m alone is inexpensive.

To count a pool, supply a tab-separated file with a header containing tail and head. Leaf indices run from 0 through 214. Self-loops and forward cycle edges are excluded. Duplicate arcs count once.

    python -B -X utf8 weights215.py --pool pool.tsv --start 0

## Additional checks

- reduce140.py compares every movable interior center of block 11 with its image in block 10. The neighborhood is formed by linking successive layers. The test checks the signed steps, distance drops and the maximum equation under all five reductions.
- shift140.py tests degrees 43, 44, 1000 and one billion at m = j+1. It uses the lower table to select candidates. For every prefix step it tries the orders against the optimality tests and the distance table, without consulting the stored move list. It hashes the sorted equality offsets r,type,p-j,ell as comma-separated ASCII lines ending in LF.
- The finite checks illustrate the translations. The arguments in Sections 4, 6 and 7 establish the assertions at all blocks and degrees.

## Data guide

- SOURCE140.json identifies the v2139a input archive, 22 unchanged members and 11 adaptations, plus the separate sources for the PDF build. Earlier entry points are included for their functions and provenance. Use verify140.py for this study.
- data/initial140.json lists all 891 movable starts in block zero. data/minima140.csv gives the 400 initial and 260 stable seeds. Excess is D−N. Keep the address fixed and increase m from 1 to translate a stable seed.
- data/exits140.json contains the per-block summaries. Each residues row gives r, the total number of minima, then the four J = 0 counts at Q = 1, 2, 3 and 4. The last four fields are unused in block zero.
- data/templates140.json gives the 1,208 rules for lower classes. The two flags test positivity. A missing row or p+ell+h ≥ m puts a movable allocation in the top class. The operation list applies only to lower classes.
- data/families140.json lists all 1,793 families of degrees 0 through 2. A newton array gives coefficients in ascending order of C(m,i). A term [s,a,b,c,n] contributes n times R_(m+s)(a,b) at exactly c spares, with R defined in Section 3 of the proof.
- data/polynomials140.json includes all 21 linear forms as [intercept,slope,multiplicity]. The distinct-form counts through degree 10 are finite results. The proof of the equality counts at every degree uses the offset lists in data/sharp140.json. data/tail140.json keeps the two endpoint recurrences separate.
- data/gaps140.json records the first values for blocks and individual layers. data/local140.json and data/compare140.json summarize the finite equation tests and path counts.
- data/rank90.json, data/spans90.json and data/ray90.json describe the threshold and signed tests. data/arcs.tsv, data/families.tsv and data/timing215_profiles.tsv give the arc and timing data. data/expanded215.json and data/decoded215.json are the two stream reports.
- checks/ contains the generation records and the initial quick run. checks/repeat/ records the distribution reruns. SHA256SUMS.txt covers every other member.
