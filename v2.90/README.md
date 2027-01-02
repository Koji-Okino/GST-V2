# GST v2.90 · Final

Koji Okino · SD Lab LLC · 2 December 2026 · DOI 10.5281/zenodo.24707408

Extract the archive into a new directory. From that directory, using 64-bit Python 3.10+ and Node.js 18+, run

~~~sh
python scripts/verify.py
~~~

This sequential replay compares member hashes, the two general Newton runs, the forty-rank certificate, the complete least-threshold table, the 115-arm data and the expanded timing hash. No external Python or Node modules are required. The Python entry points apply a 27,500,000,000-byte job memory limit on Windows. Verification reads the packed timing tables and hashes the canonical TSV without writing a multi-gigabyte file.

To request a threshold, run for example

~~~sh
python scripts/mkprop290.py --rank 38
~~~

The default uses the finite Newton construction for ranks 1, 2 and ranks above 40. For ranks 3–40 it first replays the common-ray certificate at 1,501 arms. The optional --generic switch uses Newton comparisons at any rank. Runtime of the general method grows with rank. The alternative --replay38 assumes the published v2.88 theorem above 1,401 arms. The default benchmark and verifier use the new common-ray certificate. The TSV lists the rank, the last failing half-size m, and the least odd arm count.

To evaluate a pool, supply a tab-delimited file with columns tail and head, integers from 0 through 114, in the original labelling. An empty table with the header evaluates the empty pool.

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 0
~~~

The optional --timing option of verify_timing.py writes an expanded file at a new local path. The file occupies 3,681,706,132 bytes. Keep this expansion on the PC. The default verifier streams the same bytes and checks the SHA-256 in data/expanded.json. To repeat the byte comparison against an extracted v2.89 release, run node scripts/pools.mjs --previous-data followed by its data directory.

The editable proofs are PROOF_en.md and PROOF_ja.md. ZENODO.txt contains the deposit metadata. Source and data are licensed under CC BY 4.0. The quadrant and generating-function code adapts GST v2.88 and v2.89, and the timing generator and decoder adapt GST v2.89. Full source citations appear in the paper.

The distribution copy of scripts/mkprop290.py computes rank thresholds. The same filename in the earlier v290a proposal record refers to a separate proposal-preparation program.
