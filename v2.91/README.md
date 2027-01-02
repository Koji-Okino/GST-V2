# GST v2.91 · Final

Koji Okino · SD Lab LLC · 2 December 2026 · DOI 10.5281/zenodo.24715440

## Reproduce the paper

Extract to a new directory. Use 64-bit Python 3.10 or later, SymPy and Node.js 18 or later on PATH. Install SymPy with `python -m pip install sympy` if needed. From the extracted directory run

~~~sh
python scripts/verify.py
~~~

The sequential replay checks all member hashes, the exact symbolic identities for the limiting profile, the rational bracket for the positive root, the infinite integer certificate and the finite rank transitions. It then verifies the timing formulas and expanded-byte digest. The Windows entry points apply a 27,500,000,000-byte job memory cap. On the other platforms use the same calculation budget. All paper-specific computations in the replay use exact arithmetic. The proof of the uniform remainder is in the paper.

## Files and examples

- PROOF_en.md and PROOF_ja.md are the English and Japanese proofs. GST_v2.91_EN.pdf is the English paper. ZENODO.txt supplies the proposed deposit metadata.
- data/rank_windows.tsv contains all-span comparisons for the last failure and successor at ranks 39 and 40, and each odd size from 1,473 through 1,499 at rank 41. The last two columns give the exact difference of the absolute errors of the candidate and span two.
- data/ray41.json records the coefficient signs for the two quadrants and the small-span rows. The script regenerates the certificate and tests all adjacent differences.
- data/arcs.tsv contains every labelled optional arc relative to start zero. data/timing_profiles.tsv stores its timing counts by family and span. Each set of packed field entries uses signed base-36 first differences after division by the profile's gcd. A dash designates an all-zero field. The first introduction row, diagonal, and removal-time changes with their slopes in introduction time reconstruct every bin.
- data/pools.json gives the labelled family totals, full and empty pool counts. data/timing_checks.json records small-state enumeration and interior chord checks. data/expanded.json records the canonical expanded TSV row count, bytes and SHA-256.

For an individual pool prepare a tab-separated file with the columns tail and head and one optional arc on each row. The labels run from 0 through 116. Use the original labels and give the chosen start, for example

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 4
~~~

The header alone specifies the empty pool. Duplicate rows specify the same arc once. To recompute the expanded digest without saving the expansion, use `python scripts/verify_timing.py --digest`. The optional `--timing` argument writes the complete TSV to a **new local path**. Its size is 4,033,878,362 bytes. Keep this expansion on the PC. The distributed ZIP and standalone PDF are both below 400 MB.

For byte-for-byte comparison to an extracted v2.90 release run `node scripts/pools.mjs --previous-data PATH_TO_V2.90_DATA`. Without the option, the replay checks the known SHA-256 of both regenerated tables.

© 2026 Koji Okino. Paper, code and data are licensed under CC BY 4.0. The all-span rows, quadrant certificate and timing scripts adapt the v2.88–v2.90 distributions cited in the paper. The generator and decoder use the same published timing formulas. The symbolic proof and the finite-size certificate address different assertions.
