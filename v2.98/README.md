# GST v2.98

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24732952

## Reproduce the results

Extract the archive into a fresh directory. From that directory, with 64-bit Python 3.10 or later, assertions enabled and Node.js 18 or later on PATH, run

    python scripts/verify.py

Only the Python standard library and built-in Node.js modules are used. The command checks SHA256SUMS.txt and runs each calculation in sequence. The rank certificate may take several minutes without printing progress. The Windows Python entry point sets a 27,500,000,000-byte job memory limit for the process tree. The full command hashes two expanded streams in blocks without saving a large TSV.

GST_v2.98_EN.pdf is the English paper. PROOF_en.md and PROOF_ja.md give the English and Japanese proofs. ZENODO.txt contains the deposit metadata. REPLAY.txt records the author-side calculation and the comparison with v2.97. SHA256SUMS.txt covers all other files. For deposit use the PDF inside the ZIP after checking the manifest. A separately delivered viewing copy may acquire additional metadata in transit.

## Windows and first returns

Run the rotation calculation separately with

    python scripts/windows.py

All fields labelled A and B in a probability column pair represent A + Bα, with α = (λ − 36)/2 as in Section 1. Fields ending in pct give percentages rounded to four decimal places. The code evaluates the polynomial at rational bounds, checks both continued fractions through the first denominator above 100 and certifies the floors and cut orders at both endpoints. All of these tests use integers or rational arithmetic.

* data/windows.tsv has 3,216 rows for h from 1 through 100. The consecutive convergent denominators are q ≤ h < Q. R is the guaranteed length, deficit is t, and length is R − t. The table includes t = 0 and 1 through q.
* data/missing.tsv has 32,252 rows. Each gives the limiting proportion with exactly the indicated number of distinct missing words. For each h and t the masses sum to one, including the complete case with zero missing.
* data/coverage.tsv has 5,328 rows from length 2h through R for each h. The first pair gives the mass of windows that become complete for the first time at this length. The complete pair gives its cumulative mass. Fewer than 2h increments cannot contain h + 1 distinct words of length h.
* data/returns10.tsv gives the 11 ten-letter words, each frequency and two first-return gaps. Read word as text to preserve leading zeros. A 0 denotes 36 arms, a 1 denotes 38 arms. The joint masses use all starting ranks as the denominator. Divide by the word frequency to obtain conditional shares.

The direct check builds each full word at a rotation cut and counts distinct subwords in its prefixes. It compares the resulting histogram with Theorem 2, including all multiplicities. Another partition of length R + 1 verifies the two return gaps and masses of every least frequent word. For h = 10 the code separately checks the first return of every word. These results concern limiting proportions and sufficiently late windows for each fixed h. They do not locate the first rank beyond which every window is admissible.

## Rank 48

scripts/rank48.py evaluates all spans by binomial moments in scripts/exact_rows.py. data/rank_windows.tsv lists the candidate and span-two ranks, strict prefix and reduced signed difference of their absolute errors at 1,727, 1,729, 1,731 and 1,733 arms. scripts/direct_rows.py recomputes all 6,904 signed values as direct sums.

scripts/ray48.mjs constructs the fixed offset q = 47 at m ≥ 866. Here q is an offset, local to the rank certificate. It checks 47 adjacent comparisons, 4,788 signed rows and four triangular arrays of 52,975 mixed differences. In data/ray48.json, degreeBound is the multiplier bound ν = 106, giving total degree at most 3ν + 6 = 324 after normalization. Each signs array lists plus before minus. The 357 zero base values at equality of spans have positive first differences. The program recomputes the full certificate and compares its summary with the archived JSON.

## Evaluate a fixed pool

Number the leaves from 0 through 130. Use a tab-separated file with the column names tail and head, then one directed arc per row. Loops and rim arcs u to u+1 modulo 131 are excluded. Each distinct arc is counted once. For a file named pool.tsv and starting leaf 4 run

    python scripts/verify_timing.py --pool pool.tsv --start 4

The last line reports the integer count. With C = 130!/2^65, the empty pool (header only) gives 3C. A single arc from 4 to 6 at start 4 gives 3C + C/8385. data/arcs.tsv gives the 16,899 weights at start zero. The program rotates both endpoints by subtracting the specified start modulo 131. data/pools.json gives C, the empty and full counts, the reduced full-pool ratio and sums by family. data/families.tsv lists arcs, profiles and labelled timing bins for each family.

## Timing tables and digest

At start zero, first take incident arcs, using span v for 0 to v and 131 − u for u to 0. Otherwise the span is the absolute difference of labels. Forward arcs have u < v. For backward arcs count the contacts u = 130 and v = 1. Zero, one and two contacts give the interior, single and double families.

data/timing_profiles.tsv stores 513 profiles. Each gcd is a positive scale. The packed fields give signed base-36 first differences from zero in scaled coordinates. A dash denotes an all-zero field. The four fields are the first row, the diagonal beginning at introduction time 2, changes in removal time at introduction 2, and their slopes in introduction time. For 2 ≤ i < j < 66 the difference T(i,j+1) − T(i,j) is the stored change at j plus (i−2) times the stored slope at j.

The Python decoder compares 2,145 integers per profile with the uncompressed Node.js formulas. The 1,100,385 comparisons give 34,811,139 positive and 1,437,216 zero bins after weighting by labelled arc multiplicity. The decoder checks the full-pool ratio by cross multiplication against Section 7 and by comparison with data/pools.json. data/timing_checks.json records 127 interior weight checks and 45 five-arm bins from direct state enumeration. To run the decoder and expanded digest check separately use

    python scripts/verify_timing.py --digest

The canonical TSV uses tail, head, introduced, removed, count in that order and numeric sorting by the first four columns. Every line including the header ends in LF. data/expanded.json records 36,248,355 data rows and 7,328,483,532 bytes including the header. The SHA-256 digest is

    ea49e9adbb0e0f3c2a247597996f90c232b3c6c1a9d6e774865890c37ca11f68

An expanded TSV is unnecessary for verification. To produce one, add --timing NEW_LOCAL_FILE.tsv to the decoder command. Use a new path on the PC's local disk outside synchronized folders. Keep the expanded file on the PC only.

## Comparison with v2.97

The main command regenerates the two 129-arm tables and checks their archived SHA-256 digests. To compare the bytes directly as well, provide the v2.97 data directory.

    python scripts/verify.py --previous-data PATH_TO_V2.97_DATA

Both regenerated tables matched the originals byte for byte. The v2.97 arcs.tsv has 3,532,612 bytes and timing_profiles.tsv has 831,236 bytes.

## License

© 2026 Koji Okino. Paper, data and code are available under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The binomial-row, rank-certificate and single-arc routines are adapted from previous GST distributions, most directly v2.97. References are in both proofs and ZENODO.txt.
