# GST v2.119

**All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool**

Koji Okino, SD Lab LLC. 6 December 2026. DOI 10.5281/zenodo.24860215.

The English paper is GST_v2.119_EN.pdf. Its source is GST_v2.119_EN.tex with UNIFORM_PROOF.tex. Run pdflatex twice from this directory in a separate build copy. The only Japanese document is PROOF_ja.md. The PDF inside the ZIP matches the separate English PDF byte for byte.

## Main results

- All length-17k interval designs of minimum distance at least k are exactly the four-parameter family in `PROOF_en.md`. Count: (k+1)²(5k²+10k+6)/6.
- Every such design is a sum of k of 14 distance-one designs; the support polynomial counts uses of 17 through 21 types.
- Each of the 14 minimum 17-type repertoires has no-error adaptive optimum five and permits the inherited 3e+9+u upper bound for all error/erasure budgets. The general lower bound remains 3e+6+u for e≥2.
- K(69)=2495, an increase of 38 from K(68)=2457.
- Every one of 2^29583 pools on 173 arms has shortest length 87. Exact timing weights are supplied.

These are specific to the inherited 70-history, 42-class experiment. The 41 interval types identify equality partitions, not all possible raw indices separately. Designs are unordered multiplicity vectors. Exact optima for arbitrary e≥9 and exact positive-error optima of each minimum repertoire remain open.

## Run

Use 64-bit Python 3.10 or later and Node.js 18 or later. No third-party Python package, C++ compiler or optimization solver is needed. Run from the extracted archive directory, without Python `-O`:

```text
python -B verify119.py --quick
python -B verify119.py
python -B optimal119.py --schedule 3 1 1 1 1
python -B uniform119.py --demo --palette 0 --errors 8 --erasures 1
```

The full command replays the infinite-ray certificate and both complete streamed encodings; the quick command checks 8,540 representative answers, the printed cut table, the classification, restricted strategies, lower certificate, all profile integers/arc weights, deliberate corruptions and saved stream-report agreement. Quick does not rehash 31.75 GB of generated stream content. Generation uses `--write` on the individual programs; verification defaults to comparing saved data.

The replay runs child programs sequentially. On Windows, the inherited Job Object enforces an aggregate process-tree committed-memory ceiling of **27,500,000,000 bytes** and fails if it cannot install the limit. On Linux the entry point applies that value as an inherited address-space limit per process. See CHECKS.txt for the scope and memory measurement of the complete calculation. For PC calculations use the entry point, which installs the limit before launching Node.js. Running a `.mjs` file directly does not itself install the Windows Job Object.

The 31,754,487,553-byte expanded table is never written to disk or included in this archive. Both encoders hash one arc at a time. The 20 digest ranges are stream ranges, not allocated buffers or delivered large files.

## Important files

| File | Purpose |
|---|---|
| `PROOF_en.md`, `PROOF_ja.md` | New statements, definitions, proofs and limits |
| `UNIFORM_PROOF.tex` | Weighted-comparison proof specialized to the minimum repertoires |
| `TIMING173.md` | Full 173-arm timing formulas |
| `optimal119.py`, `data/optimal119.json` | Complete equality classification and constructive decomposition |
| `uniform119.py`, `data/uniform119.json` | 14 restricted decoders, 546 cuts, exact depth checks, simulations |
| `rank69.py`, `ray69.mjs` | Boundary and infinite-ray certificates |
| `pool173.mjs`, `weights173.py` | Timing profile construction and separately written integer formulas |
| `expanded173.mjs`, `decode173.py` | Complete direct and decoded stream digests |
| `CHECKS.txt`, `checks/` | Verification scope and logs |
| `ZENODO.txt` | Zenodo metadata and four references |
| `REVIEW119.md` | Review points and corrections to v2.118 |
| `SHA256SUMS.txt` | Exact archive content manifest, excluding itself |

`data/arcs.tsv` gives every optional arc weight at starting leaf zero. A chosen pool is a TSV with `tail` and `head` columns; `python weights173.py --pool pool.tsv --start 0` returns its exact shortest-chain count.

## Provenance and release handling

The original preparation used the confirmed v2.118 distribution ZIP, 265,528,457 bytes, SHA-256 `0d89c2938e8d49fca99c8d4fb2a8a43c5eae365f46aca01202207abd0f79a1d9`. All 151 input manifest entries were verified before reuse. The older modules and small certificates are retained with their original versioned names; the large v2.118 decision graphs are not needed by the new theorems and are not duplicated.

The new rank, pool and profile scripts specialize the inherited exact formulas. The v2.118 displayed rotation modulus and falling-factorial parameter errors are documented in the proofs; its previously delivered files are not altered here. The checks are author-side verification, not independent review.

The input proposal ZIP was 4,626,630 bytes, SHA-256 098c34115772becb77b9fe1679e78f38d482ebed51decb355c667c9f154c1ea0. All 61 entries in its manifest passed. The 13-page paper includes the two corrections to v2.118. Reproduction uses the commands above. Earlier modules are dependencies and may have separate historical entry points that require files from those versions.

Copyright 2026 Koji Okino. The inherited and new material is distributed under Creative Commons Attribution 4.0 International.
