# Generative Structural Theory v2.114 — Recovering Continued-Fraction Histories from Indexed Increments, a Square-Root Law for Indistinguishable Histories, and Shortest-Chain Counts for Every 163-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 5 December 2026

DOI 10.5281/zenodo.24850287

## Reading this edition

GST_v2.114_EN.pdf is the 16-page preprint. The English proof is also in PROOF_en.md. PROOF_ja.md is the Japanese proof. The seven theorem numbers agree. The English proof develops the rank certificate in Sections 6–8 and the timing formulas in Section 9. ZENODO.txt contains the deposit text. To typeset the source, compile source/paper.tex twice in a separate directory with XeLaTeX, P052, Open Sans, DejaVu Sans Mono and Latin Modern Math.

Pages 3–4 derive the indexed inverse. Page 5 proves density one over integers. Page 6 exhausts the earlier example. Pages 7–10 give the unbounded family and square-root law. Pages 11–13 certify the rank threshold and pages 14–15 give the weights. The previous release is GST v2.113, DOI 10.5281/zenodo.24833170. It supplies the interval and period results cited in this edition. PROVENANCE.txt lists the input checksums. REPLAY.txt records the computational run.

## Recovering the input

    python -B recover114.py 2824006257 7993142 --sum 1409999681
    python -B recover114.py 354 1 --phase 0
    python -B class114.py

Supply the least eventual period B, the zero count a and either the sum of the actual c indices of the zero increments in one complete tail period (or its residue modulo B), or the lower phase modulo B. Indices must remain aligned with the trial digit c. The first example returns the sole history (5, 1000001, 1499994700008). The second returns all 70 histories with the specified eventual increments. The third checks the smaller classes having identical widths and intervals. If an input is not known to come from the model, matching these statistics alone does not validate its entire word. The uniform uniqueness test is sufficient. A negative test leaves the case undecided.

## Reproduction

Extract everything and run one command at a time. Use 64-bit Python 3.10 or later with assertions enabled, SymPy (tested with 1.14.0) and Node.js 18 or later. Python 3.12.16 and Node.js 24.22.3 were used on Linux. The launcher applies a 27,500,000,000-byte Windows process-tree limit. Full streams are hashed incrementally and never saved as expanded files.

    python -B supplement114.py --documents-only
    python -B supplement114.py
    python -B verify.py --quick
    python -B verify.py

The supplement checks the document metadata and numerical results. It also checks 16 PDF pages if Poppler pdftotext is available. Without --documents-only it runs cross114.py and endpoints114.py. Run the supplement and the main launcher for the complete set of tests.

Quick mode checks the manifest, phase identities, complete sufficient-condition census, polynomial certificates, previous counterexample, exact 70-candidate classification, finite rank comparisons, stored infinite-range summary and all decoded timing entries. Full mode also regenerates the 30,212 example histories and sample comparisons, all infinite-range signs, timing profiles, old-table digests and two labelled stream digests. For byte comparison with extracted v2.113 tables run node pool163.mjs --old PATH, where PATH is the earlier data directory. Use the Python launcher on Windows to enforce the budget. These are author-side checks with shared mathematical inputs. Set GST_OLD_DATA to the absolute path of the v2.113 data directory to add direct byte comparisons in full mode. The ordinary full run needs no external tables. The expanded 23,232,195,510-byte stream is transient and is never written to disk.

## Evidence map

- audit114.py regenerates data/audit114.json. The modular covering test uses every nonzero multiplier modulo 601. The sign checks reconstruct both affine quotients from the original boundaries. The count in the census is a certified lower bound for unique recovery, not an exact count of all injective cases.
- cone114.py uses the SymPy integer polynomial ring in x, z, t. The 292 records in data/cone114.json include 115 separate right-endpoint checks. Coefficient digests use nonzero terms sorted by the exponent triple, each serialized as i,j,k:value followed by LF. Constant terms are strictly positive. These certificates cover the unbounded family. The finite examples are illustrative.
- data/coeff114.tsv gives the actual sparse coefficient lists, sorted by monomial within each named test. coeff114.py checks all signs, constants and digests without SymPy. cross114.py evaluates the unscaled rational tests at eight points per polynomial. Those sample comparisons supplement the symbolic proof.
- endpoints114.py checks all four survivors, using the window criterion at 65,520 endpoint roles. data/endpoints114.json contains the four forward-difference certificates.
- data/class114.json includes all 70 candidates. A null mismatch field may indicate that the asymptotic test already ruled out equality. Use the explicit Boolean fields for classification. data/collision113.tsv and data/collision113.json reproduce the reference intervals and tail proofs.
- data/families114.tsv lists the five groups by B, r, s, V and prefix. Read integer columns as exact decimal strings. Large r and V can lose precision in spreadsheet software. The members listed exhaust the certified range of s for each selected B. They need not exhaust the full equivalence class. family114.py implements the common interval as common(b,c).
- data/rank64.json gives exact comparison margins. data/spans64.json gives the seven signed row digests in v2.113 format. data/ray64.json records the sign counts. The full run recomputes the underlying coefficients.
- data/arcs.tsv gives all weights at start zero. data/timing163_profiles.tsv stores 641 scaled difference profiles in the v2.113 encoding. Both stream reports include the ASCII header in the length and digest. The five columns are tail, head, introduced, removed, count, separated by tabs with LF endings. For a user pool run python -B weights.py --pool pool.tsv --start 7 with integer tail and head columns and labels from 0 through 162. Omit loops and directed rim arcs.
- The baseline107 tree, phase.py, rectangles.py, digits.py, two_digits.py, count_code.py, cutoff112.py, periods113.py, inverse113.py and collision113.py are unchanged v2.113 support files. Older standalone entry points may require their own release data. The rank and pool routines adapt the earlier code.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).
