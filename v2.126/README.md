# GST v2.126 checked release

DOI: 10.5281/zenodo.24891431. Koji Okino, SD Lab LLC. December 7, 2026.
CC BY 4.0. Author-side verification; independent verification remains pending.

The new result classifies the optimal fixed interval designs for arbitrary
positive prices in the experiment of v2.125. There are 498,015 distinct unit
optimum families, all realizable by full-repertoire prices 1, 2 and 3, and
245 counting polynomials. The maximum count changes its B factor at k=13.
These are families of labelled multiplicity vectors, not a count of prices
or of the 302,818,560 separating repertoires. Rank 76 and 187-arm pool
calculations continue the separate numerical sequences.

## Contents

- `PROOF_en.md`, `GST_v2.126_EN.pdf`: English proof text and PDF.
- `PROOF_ja.md`: Japanese proof text; no Japanese PDF is included.
- `weighted126.py`: exhaustive ternary-price generator and rational-price query.
- `verify_weighted126.py`: separate closure enumeration and coverage DP.
- `data/weighted126.json`: all 219 local families and 245 global polynomials.
  Each polynomial uses N(k)=sum(c[j]*binom(k,j)), not monomial coefficients.
  Global representative entries are zero-based indices into local family lists.
- `data/example_*.json`: two exact-price queries at distance three.
- `rank76.py`, `ray76.mjs`: exact boundary rows and infinite rank certificate.
- `pool187.mjs`, `weights187.py`, `expanded187.mjs`, `decode187.py`:
  timing profile generation, formula comparison, labelled stream and decoder.
- `TIMING187.md`, `data/arcs.tsv`: specialized formulas and labelled arc weights.
- `SOURCE_DIFF126.patch`, `INHERITED126.json`: source lineage from v2.125.
- `ZENODO.txt`, `REFERENCES.txt`, `REFERENCE_CHECK126.txt`: publication metadata.
- `CHECKS.txt`, `checks/`, `REVIEW126.md`: results, logs and follow-up review request.
- `CONFIRMATION126.txt`, `FINAL_CHANGES126.json`: correction and recheck record.
- `budget_check126.py`: memory-limit configuration and Linux inheritance check.
- `SHA256SUMS.txt`: every other file in this package.

## Reproduction

Use a separate working copy, with Python 3.10 or later and Node.js 18 or later.
The mathematical programs need only the standard libraries. Keep assertions
enabled (do not use Python -O). Run from this directory:

```
python -B budget_check126.py
python -B verify126.py --quick
python -B verify126.py
```

The quick run verifies the manifest, saved summaries, all local families by
both enumeration methods, 1,106 local-family DP cases, 1,182 rational-price
restricted-repertoire DP cases, all timing profile integers, and parity edges.
It does not recompute the full rank Newton tables or expanded timing stream.
The full run additionally recomputes these expensive stages sequentially.
Finite DP checks supplement the all-budget proofs; they do not replace them.

For explicit regeneration in a working copy (this rewrites data and logs):

```
python -B weighted126.py --write
python -B verify_weighted126.py --write
python -B generate126.py
```

These commands invalidate the original manifest if any saved bytes change.
Keep reproduction output outside an unmodified distribution when checking
its original manifest. A later run can compare byte-exact numerical outputs;
elapsed time and memory statistics are environment-dependent.

Example queries:

```
python -B weighted126.py --query data/example_maximum_k3.json
python -B weighted126.py --query data/example_degree14_k3.json
python -B weights187.py --pool pool.tsv --start 0
```

The query JSON has `repertoire` (type numbers), `prices` (type-number keys and
positive rational strings or integers), and nonnegative integer `k`.
Omitted prices default to one. Fraction strings such as "3/2" are exact.
Use strings for nonintegral prices to avoid a JSON floating-point round trip.
The equivalent prices preserve optimal vectors, not the original minimum cost.
For a pool, TSV columns `tail` and `head` specify optional arcs. Duplicates
are counted once. Invalid arcs are rejected. Both endpoints rotate modulo 187.

The launcher enforces a 27,500,000,000-byte Windows job memory limit, or a
Linux address-space limit for itself and inherited children. Run the supplied
launcher for this protection; direct Node invocation has no such wrapper.
Timing streams are generated incrementally and discarded after hashing; the
large expanded text is not written to disk. Twenty-one digest partitions also
match between the direct stream and the separate decoder.

## English PDF

`paper/build_pdf.py` uses Pandoc, XeLaTeX, DejaVu fonts and Latin Modern Math.
Use `--work-dir` outside this package. The English Markdown is authoritative
for text. `paper/compare_pdf.py` checks text, links and rendered pages when
the delivery system serializes a PDF differently. A rebuild can have different
bytes while preserving the content. The PDF inside the delivered ZIP is the
exact same byte sequence as the standalone delivered English PDF.

## Delivery of the checked release

The supplied DOI is embedded; independent verification remains pending.
The reported Linux limit mismatch has been corrected; see CONFIRMATION126.txt.
Zenodo upload is performed by Koji Okino. For this finalized package,
copy the ZIP and English PDF to both `…\V2\v2.126\` and
`G:\マイドライブ\AI\V2\v2.126\`, then read both destinations back and compare
file size and SHA-256 with the received final files. `copycheck126.py` supports
that comparison. No L: or G: destination was accessed in this execution.
Files larger than 400 MB are to remain on the PC and are not to be copied to
Google Drive. Neither delivered file approaches that size.
