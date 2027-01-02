# GST v2.97

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24717287

## Reproduce the results

Extract this ZIP into a fresh folder. Use 64-bit Python 3.10 or later with assertions enabled and Node.js 18 or later on PATH. From the extracted folder run

    python scripts/verify.py

The verifier checks SHA256SUMS.txt and runs all calculations in sequence. Only standard Python and built-in Node.js modules are needed. The Windows entry point sets a process-tree memory budget of 27,500,000,000 bytes. The rank certificate can take several minutes without printing progress. The two canonical timing streams are hashed in blocks. The default command does not save the expanded file.

GST_v2.97_EN.pdf is the English paper. PROOF_en.md and PROOF_ja.md contain the English and Japanese proofs. ZENODO.txt gives the deposit metadata. REPLAY.txt contains the author-side numerical run log, including the comparison with v2.96. SHA256SUMS.txt covers all other archive files. Text uses UTF-8 or ASCII with LF line endings. For deposit, use the PDF extracted from this ZIP and compare its SHA-256 with the manifest. The separately delivered viewing copy may acquire provenance metadata in transit.

## Classification and counts

data/lengths.tsv lists 90 qualifying lengths through one trillion and the first larger one. The columns are the one-based index, length h, neighbours a/b and c/d before the update, mediant p/q and the exact signed integer q^6 f(36 + 2p/q). Negative replaces the lower endpoint. Positive replaces the upper endpoint. The next length exceeds the present one by the denominator of the retained fraction.

data/counts.tsv gives each bound, the count, the last qualifying length within the bound and the next one. The verifier checks the one-step walk against a binary search over consecutive updates with the same retained endpoint. To compute A(H) and both bounding lengths for another positive integer H run, for example,

    python scripts/lengths.py --limit 1000000000000

data/frequencies.tsv records the Farey neighbours at every order 1 through 1,000 and the multiplicities of u, v and u+v, followed by the number of distinct limiting frequencies. Here u = bα − a and v = c − dα. The direct test sorts all negative rotation cuts and takes the exact multiset of gaps at each order. Each gap is an integer pair representing A + Bα. A separate denominator scan supplies the neighbours. The first 64 rows with header reproduce the v2.96 table.

## Rank 47

scripts/rank47.py uses the moments in scripts/exact_rows.py to produce data/rank_windows.tsv. At 1,691, 1,693 and 1,695 arms it records the candidate and span-two ranks, the strictly ordered prefix and the signed difference of their absolute errors in reduced form. scripts/direct_rows.py compares all 5,067 signed values with a direct sum of the binomial rows in Section 4.

scripts/ray47.mjs reconstructs the endpoint for q = 46 at m ≥ 847. It checks 46 adjacent differences, 4,788 signed rows and four triangular tables of 51,040 mixed differences each. The verifier compares its report with data/ray47.json. The field degreeBound is the multiplier bound ν = 104. The normalized degree bound is 3ν + 6 = 318. The entries in each signs array refer to plus and minus in that order. The zero base values at equality of spans are checked separately from strict inequalities.

## Count a fixed pool

Label leaves 0 through 128. Prepare a tab-separated file with the header tail and head separated by a tab and one directed arc per row. Exclude loops and arcs u to u+1 modulo 129. Duplicate arcs count once. A header alone gives the empty pool. To use pool.tsv at starting leaf 4 run

    python scripts/verify_timing.py --pool pool.tsv --start 4

The last line gives the count as an integer. With C = 128!/2^64 the empty pool gives 3C. The singleton arc 4 to 6 gives 3C + C/8128 at start 4. data/arcs.tsv lists the 16,383 weights at start zero. The evaluator subtracts the chosen start modulo 129. data/pools.json gives C, empty and full counts, the reduced full-pool ratio and sums by family. data/families.tsv counts arcs, profiles and labelled timing bins by family.

## Timing data

At start zero, classify arcs incident with zero first, using span v for 0 to v and 129 − u for u to 0. For the other arcs use the absolute difference of labels. Forward means u < v. For backward arcs the two contacts are u = 128 and v = 1. Zero, one and two contacts give the interior, single and double families.

data/timing_profiles.tsv contains 505 profiles. The gcd is a positive scale. Each packed field gives signed base-36 first differences from zero in scaled coordinates. A dash denotes an all-zero field. The four fields give the first row, the diagonal beginning at introduction time 2, the changes in removal time at introduction 2, and their slopes in introduction time. For decoded counts T(i,j) with 2 ≤ i < j < 65, the increment T(i,j+1) − T(i,j) equals the stored change at j plus (i−2) times the stored slope at j.

The Python decoder compares all 2,080 integers per profile with the uncompressed Node.js formulas. It checks the full-pool ratio both by cross multiplication against the exact integers in Section 7 and by comparison with data/pools.json. The 1,050,400 integer comparisons cover the stored profiles. Weighting by arc multiplicity gives 32,705,151 positive and 1,371,489 zero bins. data/timing_checks.json records 125 interior weight checks and 45 five-arm bins from direct graph-state enumeration. To run the decoder and expanded digest check separately use

    python scripts/verify_timing.py --digest

The canonical TSV uses columns tail, head, introduced, removed, count. Rows are sorted by the first four fields numerically. Each line including the header ends in LF. data/expanded.json records 34,076,640 data rows and 6,755,704,569 bytes including the header. The SHA-256 digest is

    0cf2ab32358d1323554b24136865c4fbe212f133ad7c7cf30d4410f3a2f65952

To save the expanded file, add --timing NEW_LOCAL_FILE.tsv to the decoder command. Use a new path on the PC's local disk outside synchronized folders. Keep this file on the PC only. The expanded file is unnecessary for verification.

## Previous release

The main command regenerates both 127-arm tables and checks their archived SHA-256 digests. To compare the bytes as well, supply the data folder from the v2.96 distribution.

    python scripts/verify.py --previous-data PATH_TO_V2.96_DATA

The regenerated tables matched both originals byte for byte. The original arcs.tsv is 3,359,141 bytes and timing_profiles.tsv is 795,704 bytes.

## License

© 2026 Koji Okino. The paper, data and code are licensed under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The binomial-row, rank-certificate and single-arc routines are adapted from earlier GST distributions, most directly v2.96. See the references in the proofs and ZENODO.txt.
