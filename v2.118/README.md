# GST v2.118 confirmed distribution

Optimal adaptive identification using only admissible intervals, exact costs through eight errors, and shortest-chain counts for every 171-arm pool.

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 6 December 2026

DOI: 10.5281/zenodo.24860206. Predecessor: Okino, K. (2026). Generative Structural Theory v2.117. Zenodo. DOI 10.5281/zenodo.24850361. The predecessor distribution SHA-256 is 00598743594018585db8f83e6a3302a69cc6bc0578922b1931b13fbd76e366d9.

GST_v2.118_EN.pdf is the English publication manuscript; its LaTeX source is included. PROOF_ja.md gives the Japanese statements and proofs. ZENODO.txt contains publication metadata. REVIEW118.md responds to the supplied proposal matching record and distinguishes computation from mathematical review. This is an author-side confirmed distribution, not independent validation. Zenodo upload is performed by the user.

## Results

The trusted indexed increment tail (354,1,0), at denominator 1,003,944, leaves 70 histories in 42 observational classes. Each interval's two endpoints count as one response symbol. Repeated readings are allowed. A substitution corrupts one reading, and an erasure is marked explicitly.

Interval-only adaptive readings attain the mixed optimum for every substitution budget from zero through eight: 5, 8, 12, 15, 18, 21, 24, 27, 30. Add the erasure budget. The graphs contain 26,043,858 internal nodes and 101,537,389 edges, with 37,271,293,201 input-history/registered-response-path pairs counted by dynamic addition. These are not separately enumerated executions.

The existing lower bound applies to all mixed queries and every budget. Combined with the new interval-only upper certificates, it proves the finite exact values. For e >= 9 the exact values remain open. The existing bounds 3e+6+u through 3e+9+u still apply to both mixed and interval-only adaptive strategies. The interval-only fixed cost is 17(2e+u+1), inherited from v2.116; its fixed-to-adaptive ratio at u=0 tends to 34/3.

K(68)=2,457, an increase of 36. The new integer ray certificate starts at 2,459 arms; direct comparisons cover the boundary. All 2^28899 optional pools at 171 arms have shortest length 86. The 28,899 arc weights are in data/arcs.tsv. Rotate both endpoints by subtracting the specified starting leaf modulo 171, sum the selected weights, and add 3 times 170!/2^85.

## Run the decoder

    python -B query118.py --witness
    python -B query118.py --witness --erasures 1
    python -B query118.py --simulate 501869 --errors 8 --bad 1 2 3 4 5 6 7 8
    python -B query118.py --errors 8
    python -B query118.py --test

The stored witness uses s=502537 and substitutions at ordinary positions 4, 6, 8, 10, 17, 27, 28, 29. It terminates after exactly 30 readings at the singleton [502537]. With one initial erasure it takes 31. The witness records the actual false replies, not just their positions.

Without --simulate, enter two decimal integers separated by a comma for an interval, or ? for an erasure. An ordinary value absent from the active options follows the first active option. This normalization does not increase the number of substitutions relative to a feasible true class. Supplied budgets must hold. Fault positions beyond termination have no effect. For e >= 9 the decoder uses the inherited uniform interval strategy; --uniform forces it at smaller budgets too.

## Verify

Use 64-bit Python 3.10 or later, assertions enabled, and Node.js 18 or later for full mode. Python uses only the standard library and included modules. Run sequentially. The verification launcher applies the 27,500,000,000-byte calculation limit, including children on Windows.

    python -B verify.py --quick
    python -B verify.py

Quick mode checks the manifest, release metadata and printed tables, truth labels, lower certificates, uniform inequalities, graphs e=0,1,2, all 2,940 seeded simulations, both stored witness executions, rank boundary rows, all 171-arm profile values and weights, and agreement of the saved stream reports. It does not reverify the full larger graphs or rehash the expanded timing stream.

Full mode verifies all nine graphs and additionally recomputes the infinite-ray certificate, the Node timing profiles, and both expanded-stream digests. The portable graph checker stores budgets and path counts in contiguous integer arrays. It never loads an entire JSON graph.

On a little-endian POSIX system with g++ and zlib development headers, the faster complete C++ graph check is available:

    python -B verify.py --cpp

The C++ verifier has no search, heuristic ordering or lower-bound pruning. Its per-process address-space cap is 6,500,000,000 bytes. It checks the question type, active branches, transitions, shared states, depth, leaves, reachability, unused fields and integer overflow. Seven deliberately corrupted small certificates were all rejected; see checks/negative118.json.

## Certificate format

- data/design115.json, changes115.json and full115.json are inherited observation inputs. truth118.py recomputes all 70 histories at all 122 representative queries (8,540 checks). Question IDs are indices in mix116.Q. data/partitions118.txt records the checked partitions and class sizes.
- data/lower117.json and lower117.py are inherited unchanged. The 496-state e=2 certificate gives a lower bound for every e>=2 via the lifting proof in PROOF_ja.md. A finite graph search is not the proof for unbounded budgets.
- data/strategies118.json gives the verified dimensions and path totals. Each strategyI{e}_{part}.bin.gz contains up to one million records. A record is little-endian <HH7i: question ID, active arity, seven signed child references. Active children are ordered by increasing mask of the full truth block intersecting the current candidate set. Unused fields are zero. The last global record is the root, nonnegative children have smaller global IDs, and -1-i identifies class i.
- There are 34 compressed parts. Each part expands to at most 32,000,000 bytes. strategy118.py keeps at most four expanded parts in its interactive cache. Simulation mode temporarily caches one complete budget's graph, then releases it before the next budget.
- rank68.py recomputes 17,157 direct/moment span pairs. ray68.mjs recomputes 396,940 nonnegative mixed differences, 4,788 small-span sign rows and 67 adjacent comparisons.
- weights171.py compares every decoded profile value with separately written Python formulas; pool171.mjs uses the Node formulas. decode171.py and expanded171.mjs stream all labelled timing bins. The 29,883,332,501-byte figure is cumulative. Nineteen ranges of nine starting leaves each have maximum size 1,604,512,596 bytes. No expanded table is written.
- The 169-arm tables are regenerated and compared against recorded predecessor digests by pool171.mjs. To compare actual predecessor files, add --old PATH_TO_V2117_DATA to that command.

## Optional strategy regeneration

The distributed certificates suffice for verification. Search is optional and uses more memory. In a disposable extracted copy on a little-endian POSIX system:

    g++ -std=c++20 -O3 search118.cpp -o search118
    g++ -std=c++20 -O3 pack118.cpp -lz -o pack118
    ./search118 data/search_partitions118.txt 8 30 planI8.json
    ./pack118 planI8.json 8 data

The search input contains the 27 maximal interval partitions and binary subsets used for search pruning. Soundness of the exported strategy is established by the separate full graph checker, regardless of those pruning rules. The intermediate JSON for e=8 exceeds 400 MB; keep it on the PC only and do not copy it to Google Drive. It is absent from this archive. The distributed compressed parts are each much smaller than 400 MB.

## Review and release

CHECKS.txt records component execution and the consolidated release replay. All checks are author-side, not independent validation. The matching record's mathematical OPEN items have not been converted to independent passes. Historical logs name their input snapshots; SHA256SUMS.txt describes the final archive. Use `python -B verify.py --manifest-only` to check the final file set and all digests.

Copy the English PDF and final distribution ZIP to the PC V2/v2.118 directory and G:/My Drive/AI/V2/v2.118. Files over 400 MB remain on the PC only. Japanese text is confined to PROOF_ja.md; no Japanese PDF is included.

© 2026 Koji Okino · CC BY 4.0.

## Rebuild the English PDF

With a working LaTeX distribution, compile GST_v2.118_EN.tex. The released PDF was built with Tectonic:

    tectonic -X compile GST_v2.118_EN.tex

Keep generated build files outside the distribution when running the exact-file-set manifest check.
