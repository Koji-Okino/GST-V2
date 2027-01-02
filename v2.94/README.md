# GST v2.94 · Final

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24715528

## Reproduce the paper

Extract this archive to a new directory. Install 64-bit Python 3.10 or later and Node.js 18 or later on PATH. From the extracted directory run

~~~sh
python scripts/verify.py
~~~

Use Python with assertions enabled. The entry point checks SHA256SUMS.txt, then runs the calculation stages sequentially. On Windows it applies a process-tree memory ceiling of 27,500,000,000 bytes. Python uses the standard library and Node.js uses its built-in modules. The default run hashes the expanded table in blocks.

GST_v2.94_EN.pdf is the standalone English paper. The English and Japanese proofs are in PROOF_en.md and PROOF_ja.md. ZENODO.txt gives the title, description, keywords, references and deposit metadata.

## Rank calculations

- scripts/spacing.py brackets the positive root using exact rational endpoints and verifies the printed inequalities, gap mean and rounded percentages. The proof for arbitrary fixed window length and the inversion of the event density are in §2.
- scripts/rank44.py and scripts/exact_rows.py scan all interior spans at 1,583 and 1,585 arms. In data/rank_windows.tsv the last two columns form the reduced fraction for the candidate's absolute error minus the absolute error for span two.
- scripts/ray44.mjs computes the endpoint polynomial and both binomial-row comparisons for offset 43 and all half-sizes from 793. It checks mixed differences up to total order 300 at each quadrant base, the low-span rows and the 43 adjacent fixed-offset differences. Its calculated summary must equal data/ray44.json.

## Count a prescribed pool

The optional directed leaf arcs have tail and head in 0 through 122, excluding loops and directed rim arcs. Put the labels in a tab-separated text file with columns named tail and head. A header alone specifies the empty pool. Repeated arcs count once. To use start 4, run

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 4
~~~

For a single arc with tail 4 and head 6, the result is 3C + C/7381, where C = 122!/2^61. The output is the exact integer count. The decoder rotates both endpoints into the starting-leaf-zero coordinates used in data/arcs.tsv.

## Timing data and checks

data/arcs.tsv lists all 14,883 labelled arc weights. data/pools.json gives C, the empty and full counts, the reduced full-pool ratio and family weight sums. data/families.tsv gives the number of arcs, profiles and positive and zero labelled bins in each family.

data/timing_profiles.tsv packs the 481 profiles. After removing the positive gcd scale, each field stores signed first differences in base 36. A dash denotes an all-zero field. The fields encode the first row, the diagonal entries, successive removal-time changes for introduction at move 2, and their slopes in the introduction time. The independent decoder reconstructs all entries and compares each arc weight and family total. A five-arm direct enumeration verifies 45 bins, and the separate interior weight formula verifies all 119 spans on 123 arms.

Two implementations generate the same ASCII stream, with a single header and LF endings. The stream has 28,143,753 data rows and 5,262,975,694 bytes. Its SHA-256 is 4aa676134a6552266a30374fe7a0de99e0283fd35a27a60ad70286d80c19e0c8. To replay just the packed table and its digest, run

~~~sh
python scripts/verify_timing.py --digest
~~~

For an expanded file, pass --timing NEW_LOCAL_FILE.tsv and choose a new path on the PC's local disk. Keep this file on the PC, outside Google Drive. The compact ZIP and English PDF are each under 400 MB.

The default run regenerates the 121-arm arc and packed timing tables and checks both v2.93 digests. To compare their actual bytes with an extracted copy of v2.93, run

~~~sh
python scripts/verify.py --previous-data PATH_TO_V2.93_DATA
~~~

## Final distribution verification

The standalone GST_v2.94_EN.pdf and the member with the same name have SHA-256 84524613f157b34e205faf6525876a8caebea58603d03f9a11fbb425f57048e6. Compare both files with this digest. The complete reference output for the full verifier with the v2.93 data directory supplied is reproduced below.

~~~text
Verified root bracket, five- and six-window bounds, mean gap and frequencies.
All-span scan verified. Last failure at 1583 arms, success at 1585.
Rank 44 verified at every odd size from 1587 onwards.
121 arms: arcs.tsv | 2872672 bytes | e69a58144ba0396fa92c85fd1f9313adc57c6c3cab5fc63705ed83dc57f61b5b | BYTE_EQUAL
121 arms: timing_profiles.tsv | 694461 bytes | 5015145bc106dad79d701bb9da745dcc78a3ecf8ede22903461762b9bbf6632e | BYTE_EQUAL
123-arm formula replay complete. All 121-arm weights and timing profiles reproduce the preceding release.
{
  lines_excluding_header: 28143753,
  size_bytes: 5262975694,
  sha256: '4aa676134a6552266a30374fe7a0de99e0283fd35a27a60ad70286d80c19e0c8'
}
Verified member hashes, 481 timing profiles, 14,883 arc weights and 28,143,753 bins.
Expanded TSV: 5262975694 bytes, SHA-256 4aa676134a6552266a30374fe7a0de99e0283fd35a27a60ad70286d80c19e0c8
PASS: numerical enclosures, K(44) = 1585, and 123-arm enumeration.
~~~

## License

© 2026 Koji Okino. Paper, code and data are licensed under Creative Commons Attribution 4.0 International. The all-span, fixed-offset and timing routines adapt earlier GST distributions, most directly v2.93. References appear in both proofs and in ZENODO.txt.
