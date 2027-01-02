# Generative Structural Theory v2.101

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751088

## Deposit copy

The archive contains the English paper GST_v2.101_EN.pdf, the English and Japanese proofs PROOF_en.md and PROOF_ja.md, and the reproduction files. ZENODO.txt gives the deposit metadata and references. REPLAY.txt records the author-side calculation. SHA256SUMS.txt covers every other member, using the original bytes and LF text line endings.

For the Zenodo deposit, use the PDF extracted from the verified ZIP. It has 123,744 bytes and SHA-256

    7ffefd931f940ebfb2b9740854937e732c2f169ff5008f55a6d6aeb25b7b40a2

A separately delivered viewing copy can have additional provenance metadata. Verify the archived copy against SHA256SUMS.txt. The PDF keyword field matches all twelve keywords in ZENODO.txt. The license statement on page 11 links to Creative Commons Attribution 4.0 International.

## Release checks

Compared with precheck 01, the only changed members are the PDF, this README and the manifest. All 11 PDF page content streams, extracted text and page images rendered at 75 and 150 dpi agree. All original link targets and the outline are preserved. The two proof texts, the script and data files, the original replay log and the deposit metadata are byte-identical to their precheck versions.

A second author-side run from the extracted precheck archive with the v2.100 data directory completed successfully and reproduced the recorded console output byte for byte. An additional forward scan classified each length-h block by its cut interval and maintained two sliding windows for the h-th and (h+1)-st discoveries. It reproduced all 6,431 positive wait masses, all 660,668 positive joint masses for 1,000 lengths, and all 2,804 archived example rows. For an additional comparison at final time t > 2h, the previous distribution (v2.99, data/coverage.tsv) supplies the mass for length h−1 completing at t−1. Assign that mass to (t−1,t) and the remainder of the length-h completion mass at t to (2h−1,t). At t = 2h assign the entire mass to (2h−1,2h). The resulting table agreed exactly with the forward scan. All 7,601 cells with waits above one reached the penultimate discovery at 2h − 1. These checks do not constitute external review.

## Pointers to the external results

* [3] The original journal contents confirm the authors, title, volume and pages (https://www.jstor.org/stable/i340749). The recurrence formula used in Section 3 is given explicitly in [10], equation (1.1) of https://arxiv.org/pdf/1610.01479, with q(k−1) ≤ n < q(k). This supplies the attribution to Morse and Hedlund. The 1940 full text was not directly consulted for this check.
* [9] The definition of initial non-repetitive complexity in https://arxiv.org/pdf/1507.08206, page 2, gives the count before the first repeated block. Section 2 of this paper proves its relation to the last wait.
* [10] The abstract of https://doi.org/10.1137/1.9781611974775.10 specifies the random slope. The starting-rank distribution in this paper fixes the slope.
* [11] Definition 1.2.1 and the following discussion in https://arxiv.org/pdf/2504.13636 give the graph convention and unique right-special vertex for positive vertex length. The empty vertex at h = 1 is handled explicitly in Section 2.

## Full replay

Extract into a new directory. From there, with 64-bit Python 3.10 or later and 64-bit Node.js 18 or later on PATH, run

    python scripts/verify.py

Use Python assertions and run one replay at a time. No third-party packages are required. The entry point applies a Windows job memory limit of 27,500,000,000 bytes to the calculation process tree. The integer certificate can take several minutes without console output. Both expanded timing streams are hashed without writing the full table.

The default run checks the manifest, direct binary words, two formulas for the wait, the joint law, rank windows, ray certificate, arc weights, timing profiles and digests. It regenerates v2.99 coverage.tsv, v2.100 jumps.tsv and both v2.100 arc and timing tables and checks their original SHA-256 digests. To add byte comparisons of the two 135-arm tables, use the previous distribution's extracted data folder.

    python scripts/verify.py --previous-data PATH_TO_V2.100_DATA

## Same-start waiting times

    python scripts/waiting.py --distribution 100
    python scripts/waiting.py --tail 100 202

The first query prints all positive masses. The second gives the probability of a wait of at least 202 increments, namely −4134 + 21762α or 5.8847%. The query range is 1 ≤ h ≤ 1000. Theorems 1 and 2 apply separately to every fixed positive h, for sufficiently late starts. No effective threshold on starting ranks is claimed.

* data/waits.tsv gives the 6,431 positive masses and inclusive tails at their indices. Each pair of columns ending in _A and _B represents the exact number A + Bα. Percentages are rounded to four decimal places. Unlisted positive integers have zero mass. For the tail at an unlisted integer g use the next listed wait at least g, or zero if none remains.
* data/statistics.tsv gives denominators, guarantees R and R1, their difference, maximum, mean, quantiles, probabilities and audit counts for 1,000 lengths. The exact mean uses the same pair convention. one_pct, over_gap_pct and max_pct refer to L = 1, L > R − R1 and L = maximum. support counts distinct positive-mass waits. cells_over_one counts phase intervals without weighting them. joint_support counts positive pairs of arrival times.
* data/joint_examples.tsv lists all positive joint masses at h = 1, 5, 10, 16, 21, 79, 99, 100, 101, 279 and 1000. Each row gives the penultimate and final prefix lengths and their difference. The verifier checks all 660,668 positive joint masses across all 1,000 lengths.
* scripts/waiting.py uses order of first occurrence of actual binary strings, with no hash-only string comparisons. Its word pass uses a separate root bracket. Exact cell lengths are accumulated before comparison with the formulas. The polynomial signs certify both endpoints of the finer 10^−32 bracket for α. The uncovered digits do not affect any reported rounding.

## Rank 51

data/rank_windows.tsv gives five all-span comparisons at 1,835 through 1,843 odd arms. The last two fields encode the reduced rational difference of absolute errors for the candidate and span two. scripts/exact_rows.py uses binomial moments and scripts/direct_rows.py uses direct sums. Both give the same 9,175 signed errors. The certificate starts at 1,841 arms, overlapping the final two windows.

scripts/ray51.mjs recomputes data/ray51.json with offset q = 50 and base m = 920. The multiplier and normalized degree bounds are 112 and 342. The two signs in each quadrant are plus then minus. All 50 adjacent pairs pass and all 235,984 mixed differences are nonnegative. Of the 4,788 signed rows, 862 need translation. The 304 zero base values occur precisely at equality for the minus sign and have positive first differences.

## Evaluate a fixed pool

Create a tab-separated pool.tsv with header fields tail and head and one optional arc per row. Labels run from 0 through 136. Exclude loops and directed rim arcs u to u+1 modulo 137. The decoder eliminates duplicates and rotates by the negative of the starting label.

    python scripts/verify_timing.py --pool pool.tsv --start 4

The last line is the exact count. A header alone gives 3C with C = 136!/2^68. A single arc from 4 to 6 gives 3C + C/9180 at this start. data/arcs.tsv lists all weights at start zero. data/pools.json reports C, the empty and full counts, their normalization and the family sums. data/families.tsv gives the five families and their labelled bin counts.

## Timing profiles and expanded digest

For arcs incident with zero use span v for 0 to v and 137 − u for u to 0. For the rest use the absolute difference. A forward arc has u < v. For a backward arc count the true conditions u = 136 and v = 1 to distinguish interior, single and double contacts.

data/timing_profiles.tsv stores 537 profiles. Divide by the stored gcd before encoding four lists by signed base-36 first differences from zero. A dash means an all-zero list. The lists encode the first row, diagonal starting at introduction 2, changes at introduction 2 and slopes in introduction time. For 2 ≤ i < j < 69, T(i,j+1) − T(i,j) is the change at j plus (i−2) times its slope. The decoder compares 2,346 integers per profile with the direct formulas. data/timing_checks.json records 133 interior span checks and 45 five-arm bins from graph-state enumeration.

    python scripts/verify_timing.py --digest

The canonical expanded TSV is ordered by numeric tail, head, introduction and removal time, followed by count. data/expanded.json records 43,389,270 data rows and 9,290,331,352 bytes including the header. Both expanded streams give SHA-256

    f70fd66335b21a53c68a40a0af91236c0ec0346b0379dc32bd95b3a02aa52fb2

The optional --timing NEW_LOCAL_FILE.tsv writes the expansion to a new file. Keep this file only on a local PC outside synchronized folders. It exceeds 400 MB.

## Attribution and license

© 2026 Koji Okino. The paper, data and code are available under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The complete-collection formula, rank and timing routines and related proof sections adapt earlier GST distributions, most directly v2.100. This version adds the same-start and joint laws, the explicit point probabilities, the word scan and its tables. It changes the rank, the number of arms and their certificates. See ZENODO.txt for references.
