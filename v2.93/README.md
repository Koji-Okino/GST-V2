# GST v2.93 · Final

Koji Okino · SD Lab LLC · 2 December 2026 · DOI 10.5281/zenodo.24715504

## Reproduce the results

Extract this archive in a new directory. With 64-bit Python 3.10 or later and Node.js 18 or later on PATH, run from the extracted directory

~~~sh
python scripts/verify.py
~~~

Use Python with assertions enabled. On Windows the entry point applies the 27,500,000,000-byte limit to the calculation process tree. It checks the manifest before launching the calculations sequentially. The default run streams the expanded timing data in blocks and saves no expanded TSV. The Python code uses the standard library.

## Paper and rank data

- GST_v2.93_EN.pdf is the English paper and is identical to the standalone PDF. PROOF_en.md and PROOF_ja.md give the English and Japanese proofs. ZENODO.txt contains the deposit metadata.
- The v2.92 crossing enclosure, Weyl's criterion and an estimate on ranks near odd integers give the limiting distribution. The frequencies also follow directly by telescoping. The onset rank of the 36-or-38 rule is unspecified.
- scripts/distribution.py uses rational intervals to check the numerical values attached to the theorems. scripts/rank43.py compares every span at 1,547 and 1,549 arms and reproduces data/rank_windows.tsv. The last two columns give the candidate's absolute error minus that of span two as a reduced fraction.
- scripts/ray43.mjs gives the binomial-row certificate for all m ≥ 775, including both quadrants, both signs, all low-span rows and all 42 adjacent differences. Its output matches data/ray43.json.

## Arbitrary pools and timing data

data/arcs.tsv gives the weight of each labelled optional arc relative to start zero. data/pools.json gives the empty and full counts, their normalization and the five arc-family totals. The direct formulas produce each timing profile on the triangular introduction/removal grid. data/timing_profiles.tsv packs the first row, diagonal, changes in removal time at introduction 2 and their slopes in the introduction time. Each field contains signed first differences in base 36 after gcd scaling. A dash denotes an all-zero field. scripts/verify_timing.py decodes the profiles and compares every weight. The direct formula and the decoder also reproduce the same expanded-stream digest.

For a fixed pool, provide a TSV headed by the two tab-separated column names tail and head. Each subsequent row is a directed optional arc, using labels 0 through 120. An empty data section selects the empty pool. Duplicate arcs count once. For example, with a single row containing 4 and 6, run

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 4
~~~

The result is 3C + C/7140, where C = 120!/2^60. The start must be an integer from 0 to 120. This command includes the Windows calculation limit.

The canonical expanded TSV contains 26,350,170 data rows plus its header. The file would be 4,825,159,285 bytes. To verify it without writing the file, run

~~~sh
python scripts/verify_timing.py --digest
~~~

The optional argument --timing NEW_LOCAL_FILE.tsv writes the entire TSV to a new local PC path. Keep the expanded file on the PC. The compact ZIP and standalone English PDF are each below 400 MB.

To compare the regenerated 119-arm tables with the actual v2.92 files, run

~~~sh
python scripts/verify.py --previous-data PATH_TO_V2.92_DATA
~~~

The default run also verifies both earlier table digests. Additional checks cover the 117 distinct interior weights by another expression and the 45 five-arm single-arc timing bins by direct graph enumeration.

## License

© 2026 Koji Okino. Paper, code and data are licensed under Creative Commons Attribution 4.0 International. The fixed-offset, all-span and timing routines adapt earlier GST distributions cited in the paper, in particular v2.92. This is the final distribution for DOI 10.5281/zenodo.24715504.
