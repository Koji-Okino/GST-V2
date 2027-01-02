# Generative Structural Theory v2.88 — Final

Koji Okino · SD Lab LLC · 2 December 2026  
DOI 10.5281/zenodo.24707377

The English paper is `GST_v2.88_EN.pdf`. The editable English proof is `PROOF_en.md`, the Japanese proof is `PROOF_ja.md`, and the deposit metadata are in `ZENODO.txt`. The archive contains 30 files. The 29 entries in `SHA256SUMS.txt` cover every other member, including this guide, `README.md`.

## Reproduce the results

Extract all members to one directory. From there, use Python 3.8 or later with assertions enabled, and Node.js 18 or later on PATH. Both programs use only their standard libraries.

~~~sh
python scripts/verify.py
~~~

The checks run sequentially and offline. The timing verifier decodes every profile, checks every arc weight, and streams the canonical expanded TSV into SHA-256. The remaining programs replay the rank, gap and timing certificates, and compare two implementations of the rankings. All tests use integer or rational arithmetic. The bundled data suffice for replay.

## Verification scripts

| File | Role |
|---|---|
| `scripts/verify.py` | Run the complete sequence. |
| `scripts/verify_timing.py` | Verify member hashes, check arc labels, rotate a chosen pool, decode profiles, and stream or write the expanded table. |
| `scripts/exact.mjs` | Provide exact rational, polynomial, finite-difference, binomial and timing routines. |
| `scripts/rank_certificate.mjs` | Rebuild the endpoint, both large-span quadrants, and every finite sign row for rank 38. |
| `scripts/gaps.mjs` | Recompute the reduced last-gap fraction and higher differences. Locate the 25 permanent gap thresholds from exact signs before comparing them with the forecasts. |
| `scripts/pools.mjs` | Regenerate all 111-arm timing profiles and weights, then check the small graphs, the preceding full-pool value and the interior-span identities. |
| `scripts/rankings.py` | Sort all spans by the generating function, check the common ranks with v2.87, and compare every sampled final-gap fraction. |
| `scripts/fixed_offsets.mjs` | Check the fixed-offset expansion through inverse fourth order at the nine interpolation nodes and at offset 37. |
| `scripts/check_boundaries.mjs` | Reproduce all 39 reported ranks at four sizes by direct binomial summation. |

## Data files

| File | Contents |
|---|---|
| `data/rankings.tsv` | First 39 places at all 383 odd sizes from 1,365 through 2,129. |
| `data/endpoint.json` | Integer endpoint numerator in ascending powers of m, and [constant, slope] pairs defining the denominator factors. |
| `data/quad1.json`, `data/quad2.json`, `data/small.json` | Both quadrant certificates (plus then minus) and the finite sign rows. |
| `data/gap_certificate.json` | The 47 numerator and 51 denominator coefficients in ascending powers of y = m − 1064, with four boundary probes. |
| `data/last_gap.tsv` | Reduced gap-difference fractions at all 383 integers from m = 683 through 1065. |
| `data/higher.json` | The 36 comparisons in increasing gap index, the final gap, and the 35 right-edge differences of orders 2–36. Each entry records the first positive base in the rank regime and its Newton data. |
| `data/forecast_check.tsv` | Observed thresholds and the three recorded forecasts at all 25 gap counts from 13 through 37. Scores include the fitting range. |
| `data/arcs.tsv` | All optional ordered leaf pairs for start zero, their timing profile keys, and exact weights. |
| `data/timing_profiles.tsv` | The 433 profiles from which all labelled timing cells can be reconstructed. |
| `data/pools.json`, `data/timing_checks.json` | Normalization, empty/full counts, family totals, the five-arm graph check, and interior-weight checks. |
| `data/expanded.json` | Byte count, number of records, and SHA-256 of the canonical expanded TSV. |
| `data/summary.json` | Version, provenance, main results, and the scope of the fixed-offset expansion. |

The preceding distribution GST_v2.87_distribution.zip has SHA-256 0b381d3e270c73f9df0d80a11fc4487a820ca9a38be214dc21fb3af9b3248572. Its data/rankings.tsv has SHA-256 38debbd8f8c857218d0ff0f97add3ff0eb5917225ba0c085ccc66079d5986d0d. The first 38 entries agree on all 354 common rows, including the 1,365-arm boundary row. The verifier checks the digest of the common rows in the preceding TSV format.

## Count a particular pool

Label the leaves 0 through 110 in the direction of the rim. Supply a TSV with column headers tail and head, followed by one optional arc per row. The header alone denotes the empty pool. Repeated entries represent one arc. To use starting leaf 7, run

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 7
~~~

For a pool consisting only of the arc from 7 to 9, the count is 17986 C / 5995, where C = 110! / 2^55. Every shortest chain has 56 moves.

## Expanded timing table

Each profile encodes the first row, diagonal entries from the second row, second-row increments, and the slopes in the row index. Signed base-36 vectors are delta-coded after removal of their positive gcd. A hyphen denotes an all-zero vector. The Node.js encoder checks reconstruction against the timing formulas. The Python decoder checks all 12,099 labelled weights. The digest uses an ASCII header, decimal counts, tabs, LF and a final LF.

The expanded TSV has 18,632,460 data rows and occupies exactly **3,058,121,322 bytes**. The default verification streams these records without saving a file. For a full expansion, choose a new local PC path and run

~~~sh
python scripts/verify_timing.py --timing timing.tsv
~~~

Keep this optional expansion on the PC. The compact distribution provides everything needed to verify the results.

© 2026 Koji Okino. CC BY 4.0.
