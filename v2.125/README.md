# Generative Structural Theory v2.125

Koji Okino · SD Lab LLC · 7 December 2026 · Finalized distribution · DOI 10.5281/zenodo.24891397

Start with GST_v2.125_EN.pdf, PROOF_en.md or PROOF_ja.md.
This paper classifies shortest
fixed interval designs for every separating repertoire in the experiment
of v2.124. It gives all-budget length and price scaling, integer
decomposition, explicit counting formulas and the complete polynomial
catalogue. It also advances the stabilization rank to 75 and the fixed
optional-arc pool count to 185 arms. These are author-side checks.
Independent validation has not been performed. Only the English paper
is supplied as a PDF. ZENODO.txt contains the submission metadata.
REVISION125.txt records the changes from the proposal.
FINALIZATION125.txt records DOI finalization and the supplied v2125b report.

## Reproduction

Use 64-bit Python 3.10 or later with assertions enabled and Node.js 18 or
later. No external Python modules or optimization solver are required.
Extract the archive into a fresh directory. Keep any new output logs
outside that directory so that they do not alter its manifest.

~~~text
python -B verify125.py --manifest-only
python -B verify125.py --quick
python -B verify125.py
~~~

Quick mode reconstructs the repertoire constraints, the counting
catalogue, the exact fixed-design dynamic programs and decomposition
checks, all timing weights and horizontal rank witnesses. It also checks
the saved numerical summaries. Full mode additionally recomputes the
seven boundary rows, all timing profiles, the infinite rank comparison,
and both complete labelled streams. The normal launcher is sequential.
The ceiling is 27,500,000,000 bytes. Windows uses the inherited Job
Object limiter; Linux uses a per-process address-space bound.

Each labelled stream has 45,185,097,910 cumulative bytes. It is hashed
incrementally and is not written to disk. All 21 part hashes are included.
The final part covers tails 180 through 184.

## Fixed-design interface

~~~text
python -B fixed125.py --types 85 86 89 90 91 92 94 97 100 102 104 106 108 110 113 117 120 --errors 1 --erasures 0
~~~

The output gives the distance requirement, minimum core size, minimum
length and count of distinct shortest multiplicity vectors. Omitting
some mandatory type or failing another separation condition is rejected.
At the module level, minimum_size, design_count, unit_covers and
decompose provide the corresponding functions. decompose takes P, k,
a multiplicity dictionary and optional positive integer or Fraction
prices. It returns k minimum-price separating subsets. It does not count
different decompositions as different fixed designs. Under general
prices, a minimum-price subset need not have minimum cardinality.

## Data and checks

* fixed125.py implements the closed formulas and catalogue.
* verify_fixed125.py independently reconstructs physical pair constraints
  and uses capped-coverage dynamic programs for exact minimum costs and
  counts. It also checks distinct sums of unit covers and the public
  decomposition API. Explicit finite ranges are recorded in its log.
* data/fixed125.json stores the 194 cost-polynomial classes, their exact
  frequencies, witnesses, and coefficients of binom(k,j). It includes
  the degree and minimum-core-size histograms. Exactly 59 polynomials
  occur. data/verification125.json records finite-check diagnostics.
* repertoires123.py and the inherited experiment kernels preserve the
  type numbering and the separation clauses. Their output is explicitly
  for the earlier repertoire classification.
* rank75.py and ray75.mjs produce the finite and infinite rank witnesses.
  The ray file's degreeBound=160 is nu; the bivariate degree is 486.
* TIMING185.md, pool185.mjs, weights185.py, expanded185.mjs and
  decode185.py give and check all 185-arm counts. A chosen optional-arc
  pool can be evaluated with weights185.py --pool pool.tsv --start b;
  the TSV must have tail and head columns, with leaf labels 0 through 184.

Use a separate working copy for regeneration. Run fixed125.py --write,
verify_fixed125.py --write, and generate125.py. The last command
regenerates the seven numerical stages sequentially. It writes data and
per-stage logs but does not regenerate the final SHA256SUMS.txt.

CHECKS.txt distinguishes executed generation and quick replay. In
particular checks/quick125.log is the historical pre-manifest quick run, invoked
with --quick --skip-manifest. It is included before manifest closure;
it is not described as a log of verification of the final archive itself.
The final archive's byte integrity is checked after assembly. The historical
logs have the explicitly documented path and display-text edits listed in
REVISION125.txt. The full confirmation replay remains in its historical
log; the DOI-finalization quick replay is labelled final_quick separately.

Run python -B document125.py for reproducible current document checks
(requires Poppler pdftotext), and python -B verify_high_degree125.py
for the supplemental local DP
checks at k=5,6. The old document125_proposal.log is historical and its
original producer is not reconstructed. See REVIEW125.md for the review
request and disposition, and REFERENCES.txt for sources.
The inherited mathematical kernels are attributed in their headers.
The prescribed copy locations after confirmation are in PROOF_ja.md.
Zenodo upload is performed by Koji Okino. SHA256SUMS.txt lists every
distributed file except itself. Japanese text is confined to PROOF_ja.md.

Keywords: fixed query design; adversarial substitutions; marked erasures;
separating repertoire; total unimodularity; integer decomposition;
minimum cost; counting polynomial; adaptive identification;
continued fractions; stabilization threshold; shortest chains.

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.

PDF rebuilding: python -B paper/build_pdf.py. This optional document step
requires Pandoc, a complete XeLaTeX installation, DejaVu fonts and Latin
Modern Math. It keeps TeX intermediates outside the distribution.

Whole-record copy check (read-only): copycheck125.py verifies the complete
file inventory and hashes and optionally compares a second directory,
including each manifest itself. For the combined PC matching folder,
repeat --manifest for SHA256SUMS_v2125a.txt and SHA256SUMS_v2125b.txt.
Both manifests jointly define its complete inventory. These records are
not included in this distribution. Keep the checker outside that folder.
See PROOF_ja.md for the requested PC locations.

PDF delivery comparison: paper/compare_pdf.py compares two PDF paths by
extracted text, 108-dpi page pixels and URI links (requires PyMuPDF).
The delivered standalone PDF is byte-identical to the PDF inside the ZIP.
See CHECKS.txt for the disclosed PDF serialization change.
