# Generative Structural Theory v2.113 — Recovering the Denominator from Admissible-Count Increments, Sharp Bounds and the Distribution of Least Eventual Periods, and Shortest-Chain Counts for Every 161-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 5 December 2026
DOI 10.5281/zenodo.24833170

## Reading the release

GST_v2.113_EN.pdf is the 15-page preprint. PROOF_en.md and PROOF_ja.md give the English and Japanese proofs. The Japanese text uses its own section numbering and the same six theorem numbers. ZENODO.txt gives the deposit metadata. Compile source/paper.tex twice in a separate directory with XeLaTeX, P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. The manifest covers the issued PDF.

The central inverse is on page 4. Page 5 gives two histories that cannot be distinguished even by observing the entire sequence of admissible sets. The counterexample uses the fixed-prefix experiment only. The density on pages 7–8 counts integer denominators once each. The distribution along the actual GST convergents remains open.

## Try a prefix or recover its denominator

    python -B periods113.py --prefix 5 200000
    python -B periods113.py --r 1003944
    python -B inverse113.py 2824006257 7993142

The last command returns 1000001. The first two arguments to the inverse are the primitive period and its number of zero increments. The forward map uses the same prefix before every trial. A zero is an unchanged count. The default prefix uses the generic sufficient bound from cutoff112.py. The tighter bound for this example comes from v2.112, Section 3.1. In phases113.tsv the numerator a counts zeros, phase denotes P0 in the proof, upper_const denotes J, and P = P0 - B*J. The field short_gaps includes all gaps when there is only one size.

## Replay

Extract the complete ZIP. Use 64-bit Python 3.10+ with assertions enabled and Node.js 18+ on PATH. No third-party libraries are required. Run one launcher at a time. On Windows the launcher applies a 27,500,000,000-byte job limit. Streams are hashed without saving the expanded files.

    python -B verify.py --documents-only
    python -B verify.py --quick
    python -B verify.py

The documents-only command additionally requires pdfinfo and pdftotext (Poppler). Other modes use these if available. All modes check the release manifest and the inspected PDF digest. Quick mode verifies checksums, arithmetic, exact phases, inverse examples, the full integer-denominator census including inverse and equality tests, the two-history counterexample and the earlier sharp cutoff, the finite rank scan, the stored ray summary and all decoded timing entries. Full mode also regenerates the infinite-range certificate, timing profiles and both labelled streams. For a direct comparison with the previous tables, use node pool161.mjs --old PATH with PATH pointing to the data directory of the previous distribution. The default replay checks those two prior hashes. For a user pool run python -B weights.py --pool pool.tsv --start 7 with tab-separated tail and head columns and labels from 0 to 160, excluding loops and directed rim arcs.

## Scope of the data

- census113.tsv and gcd113.tsv count each integer denominator in the indicated range once. They do not count actual convergents of the fixed GST slope. G is the factor cancelled from Y(2r-Y). The full column counts G=1. central counts r=2u(u+1).
- sharp113.tsv lists 1,005 examples approaching the sharp lower constant outside the exceptional family. inverse113.json contains actual prefixes and positions for the earlier cutoff. audit113.json records counts and an integer enclosure for the limiting density.
- rank63.json and ray63.json cover the boundary and infinite range. The replay computes the signed differences without storing each large integer.
- arcs.tsv contains the labelled weights for start zero. timing161_profiles.tsv stores signed base-36 scaled differences as in v2.112. The ASCII stream has columns tail, head, introduced, removed, count with tabs and LF.
- Older helper files in baseline107 and the root modules phase.py, rectangles.py, two_digits.py, digits.py, count_code.py and cutoff112.py are unchanged from v2.112. Older standalone entry points may require their own release data. The rank and pool routines adapt the earlier programs.


## Details of the new checks

    python -B collision113.py
    python -B sharp112.py

The first command regenerates both histories. For each integer c from 1 through 4095, it checks the endpoint formula in Section 2.2 against the interval procedure. A separate window rectangle calculation tests both endpoints and the two neighbouring outside digits at each history, including both endpoint roles for a singleton. The rows of data/collision113.tsv give the endpoints in the order of the paper. In data/collision113.json the eight rows per prefix are the two neighbour cross products, then the upper margin, lower margin and positive scaled remainder for the lower boundary, followed by the same three for the upper boundary. Each row lists forward differences of orders 0 through 5 at c = 4096. The second command regenerates the last-failure certificate from v2.112 for the original prefix. For a particular c below the generic cutoff, use python -B count_code.py --prefix 5 200000 --c 22765084407 to query the exact interval.

data/spans63.json records 15,883 direct comparisons. Each of its seven digest pairs hashes increasing spans starting at one. A row contains span, signed numerator and positive denominator in decimal separated by tabs, followed by LF, with no header. The arrays of exact fractions are compared before hashing. For the infinite range, ray63.mjs recomputes all signs and the Python suite compares the result with data/ray63.json. The full run is required to regenerate the mixed differences and the labelled streams.

For each timing profile divide by the gcd after forming the first row, the diagonal and the two difference vectors of Section 9.1. Store successive differences of each vector in signed base 36, starting at zero. A lone hyphen denotes an all-zero vector. In the expanded ASCII stream the header is included in the digest and byte count. Data are ordered by tail, head, introduction and removal, increasing in each position. Streaming avoids allocating a 21,758,131,922-byte file.

REPLAY.txt records the two full runs, the earlier-table comparison and a quick numerical run. PROVENANCE.txt records the input digests and exact matches to GST v2.112. The numerical launcher calculations.py is called by verify.py. Run the launcher through verify.py to include document and manifest checks. The checks share mathematical inputs and represent author-side reproducibility work.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).
