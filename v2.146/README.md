# Generative Structural Theory v2.146 — v2146b review draft

**All-Orders Return-Root Expansions, Opposite Error Signs, and Shortest-Chain Counts for Every 227-Arm Pool**

Koji Okino / SD Lab LLC / ORCID 0009-0003-9273-9813.
Date: 2026-12-10. DOI 10.5281/zenodo.25003469. Licence: CC BY 4.0.

## Revision v2146b

This is an editorial revision of v2146a. Seven inline Greek-symbol
occurrences in PROOF_en.md are typeset as mathematical symbols, and the
named-reviewer sentence is removed from REVIEW146.md. See REVISION146b.md
for the precise changes and verification scope. Numerical programs, data,
inherited proofs, PROOF_ja.md and ZENODO.md are byte-identical to v2146a.
The ten generation-stage receipts and staged quick run are retained from
v2146a; no new numerical or full-driver run is claimed for v2146b.

## Results and scope

For each fixed integer c≥3 and j=3x−c, the real return root has an
asymptotic expansion to every finite order in 1/j. A finite coefficient
recipe and root recursion determine its rational coefficients. The first
term after the v2.145 quadratic Q_c(j) is E_c/j. Here E_3=243/32 is positive,
while E_c is negative for every integer c≥4. The quadratic eventually lies
below the real return at c=3 and above it at each fixed c≥4.

The analytic proof uses the local smooth-convergence lemma of v2.145.
Finite checks do not prove that lemma or the all-orders passage. There is
no claim of convergence of the infinite formal series, a uniform estimate
in c, or an explicit sufficient rounding onset. In particular, the
candidate onset n=42 at c=3 remains unproved.

All 531 previous pairs are retained and their complete polynomial
certificates regenerated. Adding E_c/j before rounding reduces the ten
c=3 discrepancies to two, at n=10 and n=41. All seven larger c=3 cases
agree; twelve of twenty c=4..8 cases still disagree. Exact rational
intervals enclose 29 selected real roots. An original-definition evaluator
agrees on 2,182 signed values; 462 small-degree points also verify the exact
scale relation between the two evaluators.

K(96)=3,477. The 24,311 span comparisons agree, and the four full Newton
tables contain 752,764 entries: 628,524 positive, 124,240 zero, no negative.
Every pool on 227 arms has shortest length 114. There are 51,075 optional
arcs and 897 profiles. Formula and decoder streams agree on
132,515,080,511 bytes in full and in 26 parts. Those large streams are
not stored as files.

## Contents and provenance

PROOF_en.md and GST_v2.146_EN.pdf contain the English paper. PROOF_ja.md
is the Japanese proof; no Japanese PDF is included. ZENODO.md contains
registration metadata. REVIEW146.md supplies the mathematical review
priorities. RANK96.md and TIMING227.md give continuation details.

SOURCE146.json records inherited and adapted files against the finalized
v2145c archive. The old catalogue, endpoint formulas and baseline
certificates remain explicitly labelled under data/. Earlier English
proofs and the reduced-polynomial implementation are under inherited/.
They are mathematical or computational inputs, not new results.

The exact fourth-order endpoint formulas, algebra checks, all finite
certificates, root intervals and continuation outputs are in data/.
Generation receipts and complete stdout logs are in checks/. The staged
quick-run record is separate from the final package additions; see
PACKAGING146.txt and CHECKS.txt.

## Reproduction

Use Python 3.10 or later and Node.js with BigInt support. Generation used
Python 3.12.16 and Node.js v24.22.3. The computation checks need only the
Python standard library. Do not disable assertions with Python -O.

```text
python -B -X utf8 verify146.py --quick
python -B -X utf8 verify146.py
python -B -X utf8 verify146.py --manifest-only
```

The read-only driver runs stages sequentially. Quick mode regenerates the
five endpoint identities, small-degree interpolation audits, seven rank
windows, parity edges, timing profiles, weights and rotations. It also
audits saved large-run evidence. Full mode additionally regenerates all
531 reduced-polynomial certificates, rational root intervals, original
definition values, the four complete rank tables and both streams.

The computation limit is 27,500,000,000 bytes. Node uses a 4096 MiB
old-space limit. Streams use bounded buffers. No supplied file exceeds
400 MB. Generation programs accept --write, except ray96.mjs, whose
complete report is printed to stdout. Modifying generated outputs
requires renewed receipts and a new manifest.

In v2146a, ten generation stages passed individually, and its extracted
staged archive passed quick mode. The full driver has not been rerun end to end.
All calculations and checks here are author-side; external independent
verification is not claimed.

## PDF and handoff

build_pdf.py uses Pandoc, pdfLaTeX and standard TeX packages. The English
PDF is visually checked on all pages, with embedded fonts. The saved
standalone PDF is read back and its text, rendered pixels and links are
compared with the typeset PDF. The exact saved bytes are put in the ZIP.

Place the two draft files in V2\v2.146\work\02\. After final designation,
copy the ZIP and English PDF to L:\…\V2\v2.146\ and
G:\マイドライブ\AI\V2\v2.146\, then read back size, SHA-256 and MD5.
The author performs the Zenodo upload.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0):
https://creativecommons.org/licenses/by/4.0/
