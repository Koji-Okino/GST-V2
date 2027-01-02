# Generative Structural Theory v2.112 — Admissible Counts after Partial Quotient One, Optimal Three-Digit Coding of Arbitrary Nonnegative Integer Sequences, and Shortest-Chain Counts for Every 159-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 5 December 2026  
DOI 10.5281/zenodo.24833138

## Contents

GST_v2.112_EN.pdf is the 16-page preprint. PROOF_en.md and PROOF_ja.md contain the English and Japanese proofs. ZENODO.txt contains the deposit metadata. Compile source/paper.tex twice with XeLaTeX and P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. Use a separate working directory for a new PDF. The manifest covers the original binary.

The code varies the continued fraction. The census fixes the GST slope. The zero symbol uses the current history. Positive symbols use fixed triples in the default code. The shortest-length assertion concerns a common prefix and one count read at each fixed spacing.

## Try the code

    python -B count_code.py --word 1 3 5 2 0 10 1000000
    python -B count_code.py --word 10 1 1000000 5 --unit-only
    python -B count_code.py --prefix 5 200000 --c 10

The default prefix comprises the digits 5 and 200000 after the initial zero. At the end of each triple read the number of admissible next partial quotients. A null interval means no choices. The positive-symbol codewords are fixed. The digit coding zero depends on the current history. For the positive-only variant ending every triple in 1 the symbol 1 uses a history-dependent codeword. Very long histories involving these adaptive choices can generate huge integers. The third query compares the interval with the one-test method where applicable and reports rational bounds and the limiting slope. It keeps the history fixed and appends c,1. The first query instead updates the history at every symbol.

## Translation certificates

    python -B cutoff112.py --prefix 5 200000
    python -B sharp112.py

The first command gives a sufficient cutoff by doubling, 34,359,738,368 for this prefix. The second checks the exact first permanent index 22,765,084,407. Each list in data/sharp112.json contains orders 0 through 5. At the last failure the first six lists are the two scaled remainders, upper rounding margin, lower margin for the second gap, and two neighbour cross products in that order. The seventh list checks the closest gap at the next occurrence of its residue class. The witnesses list c, low, high and count. data/cutoff112.json gives four sufficient cutoffs and their coefficients.

## Replay

Extract the whole archive. Use 64-bit Python 3.10+ and Node.js 18+ on PATH with assertions enabled. The numerical replay needs only the standard libraries. Run only one command at a time. The launcher limits the Windows process tree to 27,500,000,000 bytes. No expanded stream file is written.

    python -B verify.py --documents-only
    python -B verify.py --quick
    python -B verify.py

Quick mode checks the manifest and selected summaries, then repeats the width, coding, translation, finite rank and decoded timing checks. Full mode also regenerates the census, direct audit, integer certificate, profiles and two streams. REPLAY.txt records the complete numerical runs and comparison with the earlier release. All modes check the supplied PDF digest and the archive manifest. The documents-only mode requires pdfinfo and pdftotext from Poppler. Quick and full runs also use them if installed. The optional command python -B identity112.py needs SymPy (tested with 1.14.0). It checks nine identities and reconstructs all seven sign polynomials from the original inequalities in the shifted monomial basis. These tests share mathematical inputs.

## Data and provenance

- data/census112.tsv uses the left denominator q up to 10^4000. Test each candidate on the whole block. The first block is a fixed failure. Empty intervals have zero endpoints. c and b lead to p and q, with zero padding when unavailable. The eligible column means r >= 10^6. The excess is the count minus c only for eligible rows with b=1. The first 3,900 rows are compared with baseline111_census.tsv. Read all integers exactly. In census112.json b3 means b >= 3. The bracket file stores consecutive rational bounds with denominator 10^8064. The census program sets a local decimal digit limit of 20,000 for these trusted integers.
- data/audit112.json records the actual-digit rectangle tests and four endpoint tests per eligible unit-digit block. data/tests112.json covers generated histories and the 11-symbol tree. The latter shares identical prefixes. data/period112.json covers sample translations at large c. data/examples112.tsv contains rational slopes and 40 interval examples.
- data/rank62.json gives the finite scan and reduced rational margins. data/ray62.json summarizes the regenerated infinite-range certificate. Use the full replay to recompute the signs.
- data/arcs.tsv gives all 24,963 labelled arc weights at start zero. data/timing159_profiles.tsv uses the signed base-36 encoding of v2.111. The direct and decoded ASCII streams are hashed one arc at a time. Their five tab-separated columns are tail, head, introduced, removed and count with LF line endings. Both 157-arm hashes are checked by pool159.mjs. A direct byte comparison is available with node pool159.mjs --old PATH, pointing to the v2.111 data directory.

    python -B weights.py --pool pool.tsv --start 7

Use a UTF-8 TSV with tail and head columns and labels 0 through 158. Exclude loops and directed rim arcs. Repeated rows select one arc. A header alone selects the empty pool.

The paper format and the last four mathematical sections adapt v2.111 (DOI 10.5281/zenodo.24833092). The baseline107 directory, phase.py, two_digits.py, digits.py, rectangles.py and baseline111_census.tsv (formerly data/census111.tsv) are unchanged extracts of GST v2.111. Other programs adapt its formulas and checks. Use the entry points above. Older entry points may need files from their original releases.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).
