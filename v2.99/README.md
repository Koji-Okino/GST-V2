# Generative Structural Theory v2.99

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751060

## Reproduce all main calculations

Extract the ZIP into a fresh directory. From that directory use 64-bit Python 3.10 or later with assertions enabled and Node.js 18 or later on PATH. All dependencies are built in.

    python scripts/verify.py

The command verifies SHA256SUMS.txt, recalculates the distributions, rankings, infinite-domain sign certificate and timing tables, then hashes both expanded streams. The sign calculation can be quiet for several minutes. On Windows the Python entry point applies a 27,500,000,000-byte job memory limit to the process tree. Run the commands separately. No expanded TSV is saved by default.

GST_v2.99_EN.pdf is the paper. PROOF_en.md and PROOF_ja.md give the proofs in English and Japanese. ZENODO.txt provides the deposit metadata. REPLAY.txt records the calculation run. SHA256SUMS.txt covers all other members. Use the PDF from the verified ZIP if a separate PDF copy has different metadata.

## Observation lengths

    python scripts/coverage.py
    python scripts/coverage.py --quantile 100 19/20
    python scripts/word_check.py

The first command checks the formula against a sliding count on exact rotation cells. The second prints 412. The quantile interface supports 1 through 1000 and rational probabilities in (0,1], including decimal strings. The theorem holds for every fixed positive h. The third command is an additional check using actual binary substrings for the six examples in Section 3, including all 2,495 full words at h = 1000.

* data/coverage.tsv gives all 656,730 rows from W = 2h through R(h) for h from 1 through 1,000. A pair A, B means A + Bα with α = (λ − 36)/2 as defined in Section 1. The first pair is the mass of first completion at W. The complete pair is its cumulative probability. The complete_pct field gives this last value as a percentage to four decimal places. Before 2h the cumulative probability is zero and at or after R(h) it is one.
* data/statistics.tsv gives q, Q, a, b, the number of distinct frequencies, the completion percentage at 2h, the exact mean pair and rounded mean, and the median, 90th percentile, 95th percentile and guarantee R. The statistics are limiting proportions over starting ranks. No effective starting rank for the eventual guarantee is asserted.
* data/coverage_v298.tsv and data/lengths_v297.tsv are unchanged copies from GST v2.98 and v2.97. Their source hashes are checked before comparison. The v2.98 table matches the header and first 5,328 rows byte for byte. The v2.97 comparison restricts the older list to h at most 1,000.

## Threshold at rank 49

scripts/rank49.py and scripts/exact_rows.py produce data/rank_windows.tsv using binomial moments. The last two columns give the reduced difference between the candidate and span-two absolute errors. scripts/direct_rows.py evaluates all 7,048 signed values by direct sums. scripts/ray49.mjs recomputes the integer certificate summarized in data/ray49.json. There q = 48 is a span offset, base = 884, and degreeBound is the multiplier bound 108. Each quadrant lists plus then minus. All 219,784 differences are nonnegative. The 4,788 small signed rows include 828 translated rows and 339 zero base values with positive first differences.

## Evaluate a fixed pool on 133 arms

Use a tab-separated file named pool.tsv with column names tail and head. Give one optional directed arc per line. Leaf labels are 0 through 132. Loops and directed rim arcs u to u+1 modulo 133 are excluded. Duplicates are counted once. For starting leaf 4 run

    python scripts/verify_timing.py --pool pool.tsv --start 4

The final line gives the integer count. A header alone gives 3C with C = 132!/2^66. For the single arc from 4 to 6 the result is 3C + C/8646. The program subtracts the starting label modulo 133 from both endpoints. data/arcs.tsv gives all 17,423 weights for start zero. data/pools.json includes C, empty and full counts, the reduced full-pool ratio and sums by family. data/families.tsv gives the family totals.

## Timing profiles and stream verification

First separate arcs incident with zero, assigning span v to 0 to v and 133 − u to u to 0. Otherwise use the absolute difference of labels. Forward arcs have u < v. For backward arcs, zero, one or two of the conditions u = 132 and v = 1 hold, giving the interior, single or double family.

data/timing_profiles.tsv stores 521 profiles. The gcd is a positive scale. The packed fields give signed base-36 first differences from zero in scaled coordinates. A dash denotes an all-zero field. The four fields are the first row, the diagonal starting at introduction time 2, changes in removal time at introduction 2 and their slopes in introduction time. For 2 ≤ i < j < 67, the difference T(i,j+1) − T(i,j) is the change at j plus (i−2) times the slope at j.

The Python decoder compares 2,211 integers per profile with the uncompressed Node.js formulas. The 1,151,931 comparisons give 37,017,243 positive and 1,505,010 zero bins after weighting by arc multiplicity. data/timing_checks.json records 129 interior weight checks and 45 five-arm bins from state enumeration. The 131 start-incident profiles belong to a separate family.

    python scripts/verify_timing.py --digest

The canonical TSV is sorted numerically by tail, head, introduced, removed, followed by count. Each line ends in LF. data/expanded.json records 38,522,253 data rows and 7,941,507,840 bytes including the header. The SHA-256 digest is

    a42943b90a4760c8a5a2906f6b1c4be122cfe6ab35a0697ab33baa0b80f71571

If an expanded file is needed, add --timing NEW_LOCAL_FILE.tsv to the decoder command. Choose a new local path outside synchronized folders. Keep this large file on the PC only.

## Previous release

The main command regenerates both 131-arm tables and verifies their archived SHA-256 digests. To compare their bytes directly as well, supply the extracted v2.98 data folder.

    python scripts/verify.py --previous-data PATH_TO_V2.98_DATA

## License

© 2026 Koji Okino. Paper, data and code are available under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The rank and timing routines and the corresponding proof sections are adapted from the previous GST distributions, most directly v2.98. Source references appear in both proofs and ZENODO.txt.
