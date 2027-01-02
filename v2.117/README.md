# GST v2.117

## Repeated readings with multiple errors, sharp adaptive query counts through six errors, uniform bounds with slope three, and shortest-chain counts for every 169-arm pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 6 December 2026

DOI 10.5281/zenodo.24850361. The predecessor is Okino, K. (2026). Generative Structural Theory v2.116. Zenodo. DOI 10.5281/zenodo.24850351. Its distribution archive has SHA-256 aece5bb27deaef998ff83fbfd1b337e5af5ed11e2f2608ad14c32c6cb1388a48. The input manifest covered 65 files. GST_v2.117_EN.pdf is the English manuscript. PROOF_ja.md contains the Japanese proofs. See CHECKS.txt for the release replay and its scope.

## Scope and results

The known indexed increment tail (354,1,0) at denominator 1,003,944 leaves 70 histories in 42 observational classes. Each reading returns an increment D, a count w or an interval I. The pair of interval endpoints counts as one symbol. Readings can be repeated. A substitution changes a single reading. A marked erasure costs one extra call. The worst case covers adversarial replies within both budgets.

With zero through six substitutions the optimal adaptive costs are 5, 8, 12, 15, 18, 21 and 24, plus the erasure budget. For every e >= 2 the minimum without erasures lies between 3e+6 and 3e+9. The exact constant for all larger budgets remains open. The fixed cost is inherited from v2.116. At required distance k it is 16k plus the parity of k.

## Run the decoder

    python -B query117.py --simulate 501869 --errors 2 --bad 5 6
    python -B query117.py --simulate 501869 --errors 2 --erasures 1 --erase 1 --bad 6 7
    python -B query117.py --simulate 485 --errors 2 --bad 1 2
    python -B query117.py --simulate 719 --errors 8 --bad 1 2 3 4 5 6 7 8
    python -B query117.py --errors 2
    python -B query117.py --test

The first two simulations take 12 and 13 readings and each returns [501869]. Without --simulate, enter canonical decimal integers, two comma-separated integers without brackets for I, or ? for an erasure. Fault positions count actual calls starting at one. Indices beyond termination have no effect. The decoder assumes the supplied budgets are valid. An ordinary reply absent from the current options follows the first option. This preserves a feasible true class. Use --uniform to force the interval-only strategy. For e >= 7 that strategy is automatic.

## Verify an extracted copy

Use 64-bit Python 3.10 or later with assertions enabled. Full mode requires Node.js 18 or later. All imports use standard libraries or included files. Run sequentially. The Windows job limit for the verification launcher is 27,500,000,000 bytes including child processes.

    python -B verify.py --quick
    python -B verify.py

Quick mode checks the file manifest, all lower certificates, all seven strategy graphs, local cuts and rational inequalities, simulations, the seven boundary rows, saved infinite-ray and stream reports, and all profile entries and arc weights. Full mode adds the v2.115 input reconstruction, ray67.mjs, pool169.mjs and both expanded SHA-256 computations. Set GST_OLD_DATA to the absolute path of the v2.116 data directory to compare both 167-arm tables byte by byte. Otherwise their known digests are used. The 28,099,822,246-byte figure is cumulative across 13 streamed ranges. The largest range is 2,203,776,273 bytes. Neither implementation writes the expanded table.

### Certificate map

- mix116.py reads the finite change records. The 42 labels use the order in data/design115.json. Question identifiers are zero-based indices in mix116.Q.
- lower117.py verifies data/lower117.json. Each row gives depth followed by disjoint class masks in increasing remaining budget. The e=2 certificate has 496 rows with 17,856 checks. The lifting argument in Section 2 covers arbitrary larger budgets.
- plans117.py checks every reachable state against its incoming history and depth. In data/planE.json.gz each row starts with a query identifier. One child follows per active truth block in increasing mask order. The root is last. A child of -1-i identifies class i. data/plans117.json counts paths dynamically with the original class sizes.
- uniform117.py uses only interval readings. It checks the 27 partitions, all 39 internal cuts and the exact rational inequalities. The proof of termination within the deadline is in Section 4.
- rank67.py and ray67.mjs cover K(67) = 2,421. The ray starts at 2,423 arms. The boundary scan also covers 2,421.
- weights.py, pool169.mjs, expanded169.mjs and decode169.py cover 28,223 optional arcs, 665 timing profiles and 100,756,110 labelled bins. data/arcs.tsv gives weights at start zero. Rotate the two leaf labels by subtracting the starting leaf modulo 169. Add the selected weights to three times 168!/2^84. The shortest length is 85.

### Optional regeneration

Search is separate from certificate verification. Use a disposable extracted copy for any write commands. Regenerating a compressed file can change its digest across runtimes.

    python -B lower117.py --write
    python -B build117.py 2
    python -B plans117.py --write

With no arguments build117.py rebuilds all seven graphs. The solver uses more resources than the verifier. The distributed witnesses are sufficient for verification without rerunning search. The author-side computations used Python 3.12.16 and Node.js 24.22.3. The release replay is documented in CHECKS.txt. These are author-side checks, not independent validation. Publication is performed by the author.

© 2026 Koji Okino · CC BY 4.0.

## Release files

The English PDF and distribution ZIP are the two standalone delivery files. Japanese text is confined to PROOF_ja.md; there is no Japanese PDF. ZENODO.txt contains the title, description, keywords and references. After version confirmation, copy both deliverables to the PC V2/v2.117 directory and the corresponding AI/V2/v2.117 Google Drive directory. Files over 400 MB remain on the PC only.

## Rebuild the English PDF

The source is GST_v2.117_EN.tex. The recorded build used Tectonic; run `tectonic -X compile GST_v2.117_EN.tex`. A standard LaTeX installation with the listed packages is an alternative. PDF building is separate from the standard-library computational verification.
