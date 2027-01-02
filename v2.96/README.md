# GST v2.96

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24715604

## Reproduce the results

Extract this ZIP into a new directory. Use 64-bit Python 3.10 or later with assertions enabled and Node.js 18 or later on PATH. From the extracted directory run

    python scripts/verify.py

The entry point checks SHA256SUMS.txt, then runs the exact partition, boundary comparisons, unbounded certificate, timing formulas and decoder in sequence. Only standard Python and built-in Node.js modules are required. On Windows the Python entry point sets a process-tree memory limit of 27,500,000,000 bytes. The two expanded timing streams are processed in blocks without writing the expanded TSV. The integer certificate can run for several minutes without printing progress.

GST_v2.96_EN.pdf is the English paper. PROOF_en.md and PROOF_ja.md give the English and Japanese proofs. ZENODO.txt supplies the title, description, keywords and references. SHA256SUMS.txt covers every other archive member. Text uses UTF-8 or ASCII with LF line endings. For a deposit, use the PDF extracted from the ZIP and check its hash against SHA256SUMS.txt. A separately delivered viewing copy may acquire provenance metadata in transit.

## Pattern frequencies

data/frequencies.tsv gives the reduced Farey neighbours a/b and c/d, the counts for u = bα − a, v = c − dα and u + v, and the number of distinct frequencies for each h from 1 through 64. The verifier obtains the neighbours from denominator bounds and compares the formula to the multiset of exact lengths computed from the negative rotation cuts. It also checks every positive rotation successor, the upper window count and the two rounded ten-increment percentages.

data/patterns10.tsv contains all eleven ten-increment words, inclusive left endpoints, exclusive right endpoints and lengths. Each pair of integers (A,B) represents A + Bα. Read the word column as text to preserve initial zeros. In a word 0 means 36 and 1 means 38. The frequency denominator is all starting ranks. To print the partition for another positive length, for example 11, run

    python scripts/patterns.py --length 11

Output size and running time grow with the length. The verifier refines the rational root enclosure as needed. The proof in the paper is for every fixed positive length.

## Rank 46

scripts/rank46.py uses the binomial moments in scripts/exact_rows.py. data/rank_windows.tsv records the last failure and first permanent success, including the reduced signed margin between the candidate and span two. scripts/ray46.mjs reconstructs the endpoint for q = 45 at m ≥ 829, checks the 45 adjacent comparisons, and tests the 4,788 finite signed rows and the four Newton tables of total degree at most 312. The report must equal data/ray46.json. The field degreeBound denotes the multiplier bound ν = 102. The normalized degree bound is 3ν + 6.

An optional additional test sums the binomial rows of Section 3 directly and compares all 4,959 signed errors with the moment method at 1,655, 1,657 and 1,659 arms. Run

    python scripts/direct_rows.py

## Count any fixed pool

Label the leaves 0 through 126. Prepare a tab-separated file with a header consisting of tail and head and one directed arc per row. Exclude loops and arcs u to u+1 modulo 127. Duplicates count only once. A header alone gives the empty pool. For a file pool.tsv and starting leaf 4 use

    python scripts/verify_timing.py --pool pool.tsv --start 4

The last line gives the count as an integer. With C = 126!/2^63 the empty pool gives 3C. The pool containing just the arc 4 to 6 gives 3C + C/7875 at start 4. data/arcs.tsv lists the 15,875 weights at start zero. The evaluator subtracts the chosen start modulo 127. data/pools.json gives C, empty and full counts, the reduced full-pool ratio and the sums by family. data/families.tsv counts arcs, profiles and labelled timing bins for each family.

## Timing data

At start zero, classify arcs incident with zero first, using span v for 0 to v and 127 − u for u to 0. Among the remaining arcs, forward means u < v. For backward arcs, the two possible contacts are u = 126 and v = 1. Zero, one and two contacts give the interior, single and double families. For all nonincident arcs use the absolute difference of labels as the span.

data/timing_profiles.tsv contains 497 profiles. The gcd column is a positive scale. Each packed field gives signed base-36 first differences from zero in scaled coordinates. A single dash indicates an all-zero field. The four fields give the first row, the diagonal beginning at introduction time 2, the changes in removal time at introduction 2, and their slopes as introduction time varies. If T(i,j) is a decoded count, then for 2 ≤ i < j < 64 the increment T(i,j+1) − T(i,j) equals the stored change at j plus (i−2) times the stored slope at j.

For each profile the Python decoder compares all 2,016 integers with the uncompressed Node.js formula. It checks the labelled weights and multiplicities and constructs the same stream as the direct program. At start zero there are 30,696,203 positive and 1,307,797 zero bins. data/timing_checks.json records 123 interior weight checks and 45 five-arm bins from direct graph-state enumeration. To run the decoder and expanded digest check separately use

    python scripts/verify_timing.py --digest

The canonical TSV uses the columns tail, head, introduced, removed, count in that order. Rows are ordered by the first four fields numerically. Each line, including the header, ends in LF. data/expanded.json records 32,004,000 data rows and 6,227,714,519 bytes including the header. Its SHA-256 digest is

    47a4c3fe5f079a9f2d0abae41be27df6f0625615f0473d32b37ab3bc9da43324

To create the expanded file, add --timing NEW_LOCAL_FILE.tsv to the decoder command. Use a new path on the PC's local disk outside synchronized folders. Keep this file on the PC only. The expanded file is unnecessary for verification.

## Previous release

The main command regenerates both 125-arm tables and checks their archived SHA-256 digests. To compare the bytes as well, provide the data folder from the v2.95 distribution.

    python scripts/verify.py --previous-data PATH_TO_V2.95_DATA

Both regenerated tables matched the original files byte for byte. The original arcs.tsv is 3,191,419 bytes and timing_profiles.tsv is 760,261 bytes.

## License

© 2026 Koji Okino. The paper, data and code are licensed under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The binomial-row and single-arc routines are adapted from earlier GST distributions, most directly v2.95. See the references in the proofs and ZENODO.txt.
