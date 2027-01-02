# Generative Structural Theory v2.87 — Final distribution

Koji Okino · SD Lab LLC · 1 December 2026  
DOI 10.5281/zenodo.24702835

The English paper is `GST_v2.87_EN.pdf`. The English and Japanese proofs are in `PROOF_en.md` and `PROOF_ja.md`. The deposit metadata are in `ZENODO.txt`. This file is `README.md`. The archive contains 29 files. The 28 entries in `SHA256SUMS.txt` cover every other member, including this guide.

## Reproduce the results

Extract the ZIP into one directory. From that directory run the following command with Python 3.8 or later (assertions enabled) and Node.js 18 or later on PATH. Only standard libraries are needed.

~~~
python scripts/verify.py
~~~

Verification is sequential and runs offline. It checks the SHA-256 manifest, decodes the profiles and streams the entire expanded timing table into a digest. It then sorts the spans, checks the rank certificate, gap polynomials and higher differences, recomputes the timing weights, and cross-checks four full-span rankings by direct binomial sums. The default replay writes no expanded table. All numerical assertions are exact. The decimals in Section 4 of the paper are for display.

## Verification scripts

| File | Role |
|---|---|
| `scripts/verify.py` | Run the offline checks in the order shown by the program. |
| `scripts/verify_timing.py` | Check the member hashes, decode the timing profiles, and evaluate a specified pool. Its digest option streams the expanded TSV. |
| `scripts/rankings.py` | Use the generating function to sort all spans, compare the overlap with v2.86 and check the translated gap fraction. |
| `scripts/rank_certificate.mjs` | Verify the endpoint, both quadrants and all finite sign rows for rank 37. |
| `scripts/gaps.mjs` | Verify the final gap, translated coefficients, higher differences and recorded forecasts. |
| `scripts/pools.mjs` | Recompute the 109-arm weights and timing profiles, then check them against the stored counts and reference cases. |
| `scripts/check_boundaries.mjs` | Compare four rankings from direct binomial sums with the first 38 entries in each stored row. |
| `scripts/exact.mjs` | Supply the exact rational, polynomial, finite-difference and timing routines used by the JavaScript verifiers. |

## Tables and certificates

| File | Contents |
|---|---|
| `data/rankings.tsv` | The first 38 ranks at the 372 odd sizes from 1,329 through 2,071. Each sort uses all spans. |
| `data/endpoint.json` | Ascending coefficients of the endpoint numerator and [constant, slope] pairs for the factors of L. |
| `data/quad1.json`, `data/quad2.json`, `data/small.json` | Mixed Newton coefficient counts for the two quadrants, and the original and translated small-span checks. Each quadrant lists plus then minus. |
| `data/gap_certificate.json`, `data/last_gap.tsv` | The 46 numerator and 50 denominator coefficients in ascending powers of y = m − 1035, four probe fractions, and reduced fractions for all 372 integers from m = 665 through 1036. |
| `data/higher.json` | The 35 comparisons in increasing gap index, the last gap, then 34 signed right-edge differences in increasing order. Each entry gives the first positive base in the regime, the number of Newton terms, and the highest coefficient. |
| `data/forecast_check.tsv` | The 24 gap thresholds and the three recorded forecasts at each gap count. This historical comparison includes the interval used to fit the rules. |
| `data/arcs.tsv` | Each eligible ordered pair at start zero, its family, span and total weight. |
| `data/timing_profiles.tsv` | All 425 profiles, each representing 1,485 introduction–removal time pairs. |
| `data/pools.json`, `data/timing_checks.json` | The normalization, empty/full counts, family totals, five-arm direct enumeration and interior-weight checks. |
| `data/expanded.json` | Byte count and SHA-256 of the canonical expanded TSV, including its header and final LF. |
| `data/summary.json` | Scope, thresholds, archive provenance and principal counts. |

The preceding distribution GST_v2.86_distribution.zip has SHA-256 bf4254c6d52d1d28e3f7c009211389f1228c3b9bef9a8c4b8aa5282167e40d98. Its data/rankings.tsv has SHA-256 f834aff2214828b03f0157dc46269b9e7c59c7f69be6ac56bdaeacaaa3ad4bb9. On all 342 common sizes, the first 37 ranks agree, including the boundary at 1,329 arms. The verifier checks the digest of the common rows in the original tab-separated format.

## Count a particular pool

Label leaves 0 through 108 in the direction of the rim. Supply a tab-separated file containing columns named tail and head, one optional arc per row. The header alone represents the empty pool. The pool is a set, so repeated rows count once. For a designated starting leaf of 7 use

~~~
python scripts/verify_timing.py --pool pool.tsv --start 7
~~~

A pool containing only the arc from 7 to 9 gives 17335 C / 5778 shortest chains from start 7, where C = 108! / 2^54. Each shortest chain has 55 moves.

## Expand the timing table

Profiles are grouped by family and span. The first row, diagonal from row two, increments for row two, and slopes in the row index recover all bins. Each signed base-36 vector is delta-coded after factoring out its positive gcd. A hyphen represents zeros. The Node.js encoder checks its reconstruction against the family timing formulas. The Python decoder computes the total weight of each profile and checks all 11,663 labelled arc weights.

To hash all 17,319,555 expanded records without saving them, run python scripts/verify_timing.py --digest. To write the TSV, run the following with a new local PC output path.

~~~
python scripts/verify_timing.py --timing timing.tsv
~~~

The expanded TSV occupies exactly 2,774,982,141 bytes. Keep it on the PC only. The ZIP contains the compact profiles and the digest. All published counts can be reproduced from the compact data. The 109-arm counts follow from the odd-arm theorem and arc timing formulas. Direct enumeration of the underlying state graph is performed at five arms.

© 2026 Koji Okino. CC BY 4.0.

## Changes since Precheck 02

The membership is the same as Precheck 02. The PDF running header and document subject now identify the release. The theorem text and mathematics are identical. In PROOF_ja.md the date line now identifies the final edition. In data/summary.json only the stage changes to final. In scripts/verify.py only the final status message changes. This README and SHA256SUMS.txt complete the six changed files. All other 23 files, including PROOF_en.md, ZENODO.txt, the numerical tables and the calculation scripts, are byte-identical to Precheck 02.
