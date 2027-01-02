# GST v2.92 · Final

Koji Okino · SD Lab LLC · 2 December 2026 · DOI 10.5281/zenodo.24715488

## Reproduce the results

Extract the ZIP in a new directory. With 64-bit Python 3.10 or later, SymPy and Node.js 18 or later on PATH, run from that directory

~~~sh
python scripts/verify.py
~~~

The entry point checks SHA256SUMS.txt, then runs each calculation in sequence. Windows uses a 27,500,000,000-byte process-tree job limit. The normal replay hashes the full timing table in memory blocks. It writes no expanded table. Python assertions must be enabled.

## Final source-side checks

The arith292 pre-run gate log and standard output matched the saved proposal records byte for byte. Eight checks passed and standard error was empty. SHA-256 for the gate log is 0c451b4c04cfe74d82790ba949b11457544e2169f086613443f7a3db414fcc37. SHA-256 for the arithmetic output is 837482f857fc6525d99148d7810bd1fca54bf48070436708e3a13b00dbb8ec42.

The canonical standalone English PDF is the exact PDF inside this ZIP (254,346 bytes). The two reproducible paths for the expanded timing stream are documented below.

## Threshold and finite certificate

- PROOF_en.md and PROOF_ja.md contain the proofs. GST_v2.92_EN.pdf is the English paper. ZENODO.txt contains the deposit metadata.
- scripts/profile_algebra.py verifies the full-moment functions, the two profile coefficients, the exceptional small-span rows and the rational enclosures for the slope constant and threshold shift. The uniform remainder, the comparison over all later odd sizes and the irrational-rotation argument are proved in §§2–4 of the paper.
- data/rank_windows.tsv gives the full-span comparison for each odd size 1,509–1,549. The last two columns give the reduced signed difference between the absolute errors of the rank-42 candidate and span two. The strict prefix counts consecutive longest spans that dominate all following competitors.
- scripts/ray42.mjs recomputes the Newton differences for the two unbounded quadrants, the small-span rows and the adjacent fixed-offset polynomials for all m ≥ 775. The reference counts are in data/ray42.json.

## Timing data and arbitrary pools

- data/arcs.tsv supplies the integer weight of every labelled optional arc relative to start zero. data/pools.json gives empty and full counts, the reduced full-to-C ratio and family totals.
- data/timing_profiles.tsv gives 465 family/span profiles. Each packs the first introduction row, diagonal, changes in removal time at introduction 2 and their slopes in introduction time. Entries within each field are signed base-36 first differences after gcd scaling. A dash denotes an all-zero field. scripts/verify_timing.py decodes every entry, checks nonnegativity, sums the weights and counts the positive bins.
- data/expanded.json gives the number of rows, byte length and digest for a canonical tab-separated stream (ASCII, LF). scripts/expanded.mjs constructs it from the direct formulas. The Python decoder constructs it from the packed table. Both verify the same digest. data/timing_checks.json also records the five-arm graph enumeration and the comparison with the separate interior-weight expression.

For an individual pool, supply a tab-separated file with header **tail** and **head** and one optional arc per row, labelled from 0 through 118. For example

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 4
~~~

The header alone denotes an empty pool. Repeated copies of one arc count once. The chosen start acts by rotation. For start 4 the singleton arc (4,6) gives 3C+C/6903, with C=118!/2^59.

To check the expanded stream alone, run `python scripts/verify_timing.py --digest`. The optional `--timing NEW_LOCAL_FILE.tsv` writes the 4,415,738,299-byte TSV to a new path on the PC. Keep this file on the PC. The ZIP and standalone PDF are each below 400 MB.

For a byte comparison with the preceding release, run `node scripts/pools.mjs --previous-data PATH_TO_V2.91_DATA`. This compares both regenerated 117-arm tables to the actual files. The default replay also checks their known digests.

© 2026 Koji Okino. Paper, code and data are licensed under Creative Commons Attribution 4.0 International. The fixed-rank certificate, exact rows and timing formulas adapt the GST v2.88–v2.91 distributions cited in the paper. This is the final distribution.
