# Generative Structural Theory v2.100

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751070

## PDF for deposit and verification

Use GST_v2.100_EN.pdf extracted from this verified archive for the Zenodo deposit. The PDF is 102,832 bytes and its SHA-256 is

    1fc9958266371c05335b3dae740c9f4e9af97b4a198ec0c2d1a62abbd8033481

A separately delivered viewing copy may contain an embedded provenance record. Its byte count and digest can differ even when all nine pages look identical. Verify the extracted file against SHA256SUMS.txt before depositing it.

## Reproduce the results

Extract into a fresh directory. From that directory run the following command with 64-bit Python 3.10 or later, assertions enabled, and 64-bit Node.js 18 or later on PATH. Both use only standard libraries.

    python scripts/verify.py

The verifier checks the file manifest and then runs the word comparisons, the rank calculation, the infinite-domain certificate, the pool enumeration and two expanded-stream hashes in sequence. The certificate can be quiet for several minutes. On Windows the entry point sets a 27,500,000,000-byte job memory limit for the process tree. Use one command at a time. No expanded TSV is written by default.

GST_v2.100_EN.pdf is the paper. PROOF_en.md and PROOF_ja.md give the proofs. ZENODO.txt contains the deposit metadata and references. REPLAY.txt records the computation. SHA256SUMS.txt covers each other member. The TSV files use tab separators and LF line endings.

## Missing counts and partial collection

    python scripts/missing.py
    python scripts/missing.py --distribution 100 277
    python scripts/missing.py --quantile 100 1 19/20

The first command runs the word and regression checks. The second gives the nonzero probabilities for h = 100, W = 277. The third gives the least W reaching the requested proportion when at most one pattern may be missing. Its answer is 277. These queries support 1 ≤ h ≤ 1000, integer W ≥ 0, 0 ≤ k ≤ h and rational 0 < P ≤ 1 (fractions or decimals). The formulas in the paper apply to every fixed positive h. Probability is the natural density of starting ranks. A guarantee concerns all sufficiently late starts, with no effective starting rank claimed.

* data/missing.tsv lists all 114,243 strictly positive masses for h = 1 through 100 and W = h through R(h). Each mass is exactly A + Bα, where α = (λ − 36)/2 as in Section 2. The last column is a percentage rounded to four decimal places. Within this range unlisted masses are zero. For W < h all h + 1 patterns are absent. For W > R(h) none are absent.
* data/targets.tsv gives the 5,150 targets. The floor is 2h − k. The median, p90, p95 and guarantee are first observation lengths, measured in increments. All four are checked against the words and the corresponding v2.99 statistics after the floor is applied.
* data/word_checks.tsv gives per-length audit counts. Each cell at R(h) contributes once for every prefix W from h through R(h), including repeated prefixes from different cells. For h = 100 this gives 479 × 379 = 181,541 observations. Each (h,W) has h + 1 CDF comparisons.
* data/jumps.tsv covers h = 1 through 1000. The last column marks convergent denominators, including the separately treated h = 1.
* data/missing_v298.tsv and data/statistics_v299.tsv are unmodified reference tables from GST v2.98 and v2.99. Their SHA-256 digests are checked. The first uses deficit R(h) − W. The second supplies complete-collection quantiles. The verifier also regenerates the 656,730 rows of v2.99 coverage.tsv and checks the original digest. The full coverage file need not be supplied.

## Rank 50

scripts/rank50.py records the four exact all-span scans in data/rank_windows.tsv using scripts/exact_rows.py. The last two columns encode the reduced difference between candidate and span-two absolute errors. scripts/direct_rows.py separately sums the binomial rows for 7,192 signed errors. scripts/ray50.mjs recomputes data/ray50.json at offset q = 49 and base m = 902. The multiplier bound is 110 and the normalized degree bound is 336. For each quadrant the entries list plus then minus. All 227,812 mixed differences are nonnegative. All 49 adjacent pairs pass. Among 4,788 signed rows, 845 require translation and 322 have zero base value with positive first difference.

## Evaluate any fixed pool

Prepare a tab-separated pool.tsv with header fields tail and head. Use one optional directed arc per row, with leaf labels 0 through 134. Loops and directed rim arcs u to u+1 modulo 135 are excluded. The decoder deduplicates repeated arcs and rotates both endpoints by the negative of the starting label.

    python scripts/verify_timing.py --pool pool.tsv --start 4

The last line gives the exact integer count. A header alone gives 3C with C = 134!/2^67. The single arc from 4 to 6 gives 3C + C/8911 for this start. data/arcs.tsv contains all 17,955 weights for start zero. data/pools.json contains C, the empty and full counts, the reduced ratio and family sums. data/families.tsv gives the breakdown by family.

## Timing profiles

Separate arcs incident with zero, with span v for 0 to v and 135 − u for u to 0. Otherwise the span is the absolute difference. A forward arc has u < v. For a backward arc count the true conditions u = 134 and v = 1 to obtain the interior, single or double family for zero, one or two contacts.

data/timing_profiles.tsv stores 529 profiles. Each gcd scales four lists packed as signed base-36 first differences from zero. A dash denotes an all-zero list. The lists give the first row, the diagonal starting at introduction 2, changes at introduction 2 and their slopes in introduction time. For 2 ≤ i < j < 68, T(i,j+1) − T(i,j) equals the change at j plus (i−2) times its slope. The decoder checks 2,278 entries per profile against the direct Node.js formulas. data/timing_checks.json records the 131 interior weight checks and 45 five-arm bins from direct graph-state enumeration.

    python scripts/verify_timing.py --digest

The canonical TSV is ordered by numeric tail, head, introduction and removal time, followed by count. data/expanded.json records 40,901,490 data rows and 8,594,733,099 bytes including the header. Both streams give SHA-256

    3d5d61ce858e9237e46c73733da6ff09d98d43fd009e846e883c3c8dce7bbc36

To save the optional expanded TSV use --timing NEW_LOCAL_FILE.tsv with the decoder and a new path outside synchronized folders. This file exceeds 400 MB. Keep it on the PC only.

## Previous release and license

The main command regenerates the v2.99 arc and timing tables and checks both archived digests. For direct byte comparisons as well, point to the extracted prior data directory.

    python scripts/verify.py --previous-data PATH_TO_V2.99_DATA

© 2026 Koji Okino. The paper, data and code are available under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The rank, timing and coverage routines and associated proof sections adapt previous GST distributions, most directly v2.99. This release changes the rank, arm count and numerical certificates and adds the partial-collection proofs, binary-word comparison and missing-count tables. Original references are in both proofs and ZENODO.txt.
