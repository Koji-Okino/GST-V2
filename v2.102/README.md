# Generative Structural Theory v2.102

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751115

## Deposit copy

The distribution contains one English PDF, PROOF_en.md, PROOF_ja.md, exact data and reproduction scripts. There is no Japanese PDF. ZENODO.txt gives the title, description, keywords and references. REPLAY.txt is the public copy of the correction replay for precheck 02, with normalized command paths. REPLAY_precheck01.txt preserves the preceding full replay. These are author-side calculations, not external validation. SHA256SUMS.txt covers every other archive member using original bytes and LF text line endings.

For deposit, use the English PDF extracted from the verified ZIP. A separately delivered viewing copy may acquire additional provenance metadata. The archived PDF is the canonical byte sequence covered by the manifest. The PDF title, date, DOI and all twelve keywords agree with ZENODO.txt.

## Publication preparation

The deposited ZIP changes only this README, REPLAY.txt and SHA256SUMS.txt
from precheck 02. All other 33 members are byte-identical, including both
proof texts, the English PDF, all calculation scripts and data, the typesetting
source, ZENODO.txt and the retained precheck-01 replay.

The four RUN lines in REPLAY.txt now use archive-relative script paths,
"python" for the interpreter and PATH_TO_V2.101_DATA for the previous-data
directory. The log identifies this normalization explicitly; every original
program-output line is preserved. The unnormalized correction log is excluded
from the deposit. No numerical calculation was rerun for this publication-only
change. Final checks cover the member differences, preserved outputs, omission
of environment-specific paths, the manifest and the separately delivered PDF's
identity with the archived PDF before any delivery provenance is added.

## Correction from precheck 01

The interior-weight check in precheck 01 still used 137 arms. Its timing_checks.json recorded 133 interior spans and 8911 arcs, although Section 8 and this README said 135 spans. The 139-arm tables and their expanded digests had been generated at the correct size; the missing step was the separate cross-check between interior weights and the rank-error formula at 139 arms.

Precheck 02 regenerates that cross-check at 139 arms. timingChecks now requires an explicit odd arm count, and pools.mjs passes the arm count from its current pool summary. Before accepting the report, it requires checkedArms=139, distinctInteriorWeights139=135, interiorArcs139=9180, physicalFiveArmBins=45 and emptyFive="18". The Python decoder separately checks these fields against its release size and the actual interior spans and labelled arcs in the stored tables.

scripts/check_timing_scope.py accepts the corrected report and rejects six cases without consulting the manifest: the original 137-arm report, old counts under current keys, a wrong explicit arm count, a missing arm count, a missing longest interior profile and a missing interior arc. The full verify.py entry point now runs these regression checks. Regenerating the manifest cannot make an old-scope report pass them.

    python scripts/check_timing_scope.py

The correction replay reruns pool generation and comparison, the scope regression checks, the direct expanded-stream digest and the Python decoder with all direct entries and its expanded digest. The pattern and rank files are byte-identical to precheck 01 and were not rerun for this timing-only correction. The two proof texts, English PDF, typesetting source and Zenodo metadata are also byte-identical. The corrected data now support the existing claim of 135 interior span checks. The preceding full replay is retained with its original scope limitation explicitly described here.

## Full replay

Extract to a fresh folder. With 64-bit Python 3.10 or later and 64-bit Node.js 18 or later on PATH, run:

    python scripts/verify.py

No third-party Python packages are needed. Run with assertions enabled, without -O, and run one replay at a time. The entry point applies a Windows job memory limit of 27,500,000,000 bytes to the calculation process tree. The integer certificate can run for several minutes without console output. The direct arrival scan reports progress every 100 lengths. The expanded timing table is hashed without being written.

The default run checks member hashes, the previous last-wait formulas, every discovery gap for lengths 1 through 1000, the joint law, six exact rank windows, the infinite-ray certificate, arc weights, decoded profiles and expanded digests. It also regenerates v2.99 coverage.tsv, v2.100 jumps.tsv and both v2.101 timing tables and checks their original digests. To add byte comparisons of the two preceding timing tables, use the extracted v2.101 data folder:

    python scripts/verify.py --previous-data PATH_TO_V2.101_DATA

## Full collection process

    python scripts/process.py --distribution 100

The query prints every positive atom of (J,E). J is the number of distinct patterns collected just before the sole stall; E is the number of repeated-pattern occurrences in it. A stall has E >= 1 and J <= h. No stall is encoded only by J = h+1, E = 0. The gap to the next new pattern is E+1. All arrival times are F(h,j) = h+j-1 + E*[j>J]. The whole collection ends at 2h+E increments. The query range is 1 <= h <= 1000; the theorems hold separately for every fixed positive h.

* data/process_statistics.tsv contains 1000 rows. arrival_vectors counts positive-mass vectors, not phase intervals. no_stall_pct, last_stall_pct and earlier_stall_pct refer to J=h+1, J=h and J<h, respectively. mean_E includes zero-stall starts. Each _A,_B pair represents the exact number A+B*alpha. Percentages are rounded to four decimal places. cells_without_stall counts cells without weighting them.
* data/process_examples.tsv contains all atoms for h = 1, 5, 10, 16, 21, 79, 99, 100, 101, 279 and 1000. Unlisted pairs have probability zero at these lengths. It contains every one of the 377 atoms at h=100.
* data/process_checks.json records the counts and SHA-256 of the complete joint table for all 1000 lengths. That table is generated and hashed, not stored in the archive. Its header is recorded in the JSON; rows are sorted by integer h, J and E, with tab-separated integers and four-decimal mass_pct, and LF after every row including the header.
* scripts/process.py scans actual binary strings. Dictionary equality uses the complete strings, not just their hashes. At every phase it inspects all h differences of successive first arrivals and checks the earliest-arrival implication. It then compares exact masses with the last-wait law and checks the complete-collection CDF after aggregation by E. All floors and cut orders are certified at both endpoints of a rational bracket.

The auxiliary waiting.py and data/waits.tsv, data/statistics.tsv and data/joint_examples.tsv concern the final two discoveries, as in v2.101. The full replay regenerates them. Their 6431 wait masses and 660668 joint masses provide a separate check of the explicit last-wait formula used by process.py.

    python scripts/waiting.py --distribution 100
    python scripts/waiting.py --tail 100 202

## Rank 52

data/rank_windows.tsv gives six all-span comparisons at odd sizes 1871 through 1881. The reduced rational candidate-minus-span-two difference is stored in its last two fields. The candidate offset is 51. scripts/exact_rows.py uses binomial moments; direct_rows.py uses direct sums. All 11232 signed errors agree.

Failure at 1873 and success at 1875 are combined with the certificate from 1877 onward to prove K(52)=1875. scripts/ray52.mjs recomputes data/ray52.json at q=51 and m=938. The multiplier degree bound is 114 and the normalized polynomial degree bound is 348. All 51 adjacent comparisons pass. Each of the four signed quadrants has 61075 nonnegative mixed differences, for a total of 244300. Of 4788 finite signed rows, 881 require translation; the 287 zero base values are precisely the minus-sign equality endpoints and have positive first differences.

## Fixed pools on 139 arms

For a pool query, create a tab-separated file with fields tail and head, one optional arc per row. Labels are 0 through 138. Exclude loops and directed rim arcs u to u+1 modulo 139. Duplicate arcs are removed and the labels are rotated by the negative of the chosen starting leaf.

    python scripts/verify_timing.py --pool pool.tsv --start 4

The final line is the exact number of shortest chains. The distance is always 70. A header alone gives 3C, with C=138!/2^69; a single arc from 4 to 6 gives 3C+C/9453. data/arcs.tsv gives all 19043 weights at start zero. data/pools.json gives empty and full counts, the reduced full-pool ratio and family sums. data/families.tsv gives labelled bin counts.

data/timing_profiles.tsv contains 545 profiles. Its gcd-scaled signed base-36 differences encode four lists: the first row, diagonal from introduction time 2, changes at introduction 2 and slopes in introduction time. A dash means a zero list. For 2 <= i < j < 70, T(i,j+1)-T(i,j) is the change at j plus (i-2) times its slope. The verifier compares all 2415 decoded integers per profile with the direct formulas. timing_checks.json records the 135 interior span checks and the 45 five-arm bins obtained from graph-state enumeration.

    python scripts/verify_timing.py --digest

The canonical expanded TSV is ordered by numeric tail, head, introduction and removal time, followed by count. It has 45988845 data rows and 10030140021 bytes including the header. Both streams give SHA-256:

    cccd2ce8004a03c5aa4158ab1199c67b597e804ef567350faa572b92647c356d

The optional --timing NEW_LOCAL_FILE.tsv writes it to a new file. This exceeds 400 MB: keep it on the local PC outside synchronized folders. It is not included in the ZIP.

## External sources consulted

* [14] https://arxiv.org/pdf/1203.1203, Section 2, Propositions 2.8 and 2.9, states the trapezoidal characterizations and their application to finite Sturmian words, with attribution to [13]. The 1999 full text was not directly consulted for this check.
* [11] https://arxiv.org/pdf/2504.13636, Section 1.2, defines the Rauzy graph, its unique right-special vertex and its two-cycle structure. The empty vertex at h=1 is handled separately in the proof.
* [9] https://arxiv.org/pdf/1507.08206 defines initial non-repetitive complexity as the initial distinct blocks before the first repeat. Its identification with J in this paper follows from Theorem 1.
* [10] https://arxiv.org/pdf/1610.01479, equation (1.1), explicitly gives the Morse-Hedlund recurrence formula attributed to [3]. Its probabilistic model varies the slope. The 1940 full text was not directly consulted for this check.

The paper states the dependencies on these classical results. The literature comparison does not establish priority over every equivalent formulation.

## Typesetting source

source/paper.tex is the exact XeLaTeX input used for the English PDF. Typesetting is optional and is not part of the numerical replay. It uses XeLaTeX, P052 from the URW font set, Open Sans, Latin Modern Math, and the packages listed in the source. The P052 path is the Linux installation path and can be adjusted for another system.

## License and attribution

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International: https://creativecommons.org/licenses/by/4.0/ . The rank and timing routines and corresponding proofs adapt earlier GST distributions, most directly v2.101. This version adds the full collection process, its proof, direct discovery scan and joint-law data. The paper and metadata give the full references.
