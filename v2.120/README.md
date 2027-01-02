# Generative Structural Theory v2.120

**Exact Adaptive Identification for Every Error Budget with Each Minimum Interval Repertoire, a Common Optimal First Query, and Shortest-Chain Counts for Every 175-Arm Pool**

Koji Okino · SD Lab LLC · 6 December 2026  
DOI 10.5281/zenodo.24860233

## Result

All 14 minimum separating sets of 17 interval types achieve the full mixed-query optimum in the specified 42-class game. With e substitutions and u marked erasures the cost is 5+u at e=0, 8+u at e=1 and 3e+6+u at every e≥2. Type 91 (I_2831) works first for every repertoire and budget. Two repertoires force it when e=1. At e≥2 type 90 also works for every repertoire.

The proof combines three local games. Two finite strategy tables, with 21,486 rows in total, cover infinitely many deadlines by an induction that allows early termination, reflection, conservative budget increases, and restarts at smaller deadlines. The inherited mixed-query lower certificate is replayed. The rank and star calculations give K(70)=2531 and shortest length 88 on all 175-arm pools.

## Reading guide

| File | Contents |
|---|---|
| `PROOF_en.md` | Concise English proof notes with separate section numbering |
| `PROOF_ja.md` | Japanese proof notes |
| `GST_v2.120_EN.pdf, GST_v2.120_EN.tex` | English preprint and XeLaTeX source |
| `ZENODO.txt` | Deposit metadata |
| `CHECKS.txt`, `checks/` | Test scope, logs, second edge checker and decoder example |
| `certify120.py`, `data/rules13.tsv`, `data/rules23.tsv` | Verifier and two finite strategy tables |
| `build120.py` | Deterministic regeneration of table bytes |
| `small120.py`, `data/small120.json` | Small-budget minimax recurrence and first-query lists |
| `play120.py` | Adaptive interval decoder and repeatable simulations |
| `lower117.py`, `data/lower117.json` | Inherited liftable lower certificate |
| `optimal119.py`, `uniform119.py` | Inherited repertoire enumeration and comparison witnesses |
| `rank70.py`, `ray70.mjs` | Finite boundary and infinite-ray proof computations |
| `TIMING175.md`, `weights175.py`, `data/arcs.tsv` | Formulas, exact weights, chosen-pool evaluator |
| `pool175.mjs`, `expanded175.mjs`, `decode175.py` | Generate profiles and compare whole labelled streams |
| `SHA256SUMS.txt` | All archive members except the manifest itself |

## Reproduction

Use 64-bit Python 3.10 or later and Node.js 18 or later. No external Python packages or solver are required. Extract to a clean directory. Keep assertions enabled. Run the following commands from the directory containing this file.

```text
python -B verify120.py --manifest-only
python -B verify120.py --quick
python -B verify120.py
```

The quick pass replays the lower and upper certificates, first-query recursion, simulations, budget-transition cross-check, answer table, repertoire witnesses, profile entries and arc weights. It reads the saved ray and stream summaries. The full pass also regenerates the tables, enumerates finite binary error patterns, compares the span evaluators, rebuilds the ray, and streams every labelled timing value in two ways. Allow several minutes for the full pass. Individual generation options such as `--write` are for a separate working copy.

Additional examples are available separately.

```text
python -B play120.py --demo --palette 3 --errors 9 --erasures 2 --target 26
python -B checks/interval_paths120.py --two
python -B weights175.py --pool pool.tsv --start 0
```

The first command produces the example in `checks/example120.json`. A null reply represents a marked erasure. The second exercises reachable ordinary reply paths of the global decoder at selected budgets. For the third, supply a tab-separated file with columns `tail` and `head`, one optional arc per row, endpoints 0 to 174. Duplicate arcs count once. The result includes the empty-pool contribution.

The function `play120.play(p,e,u,read)` uses zero-based repertoire p, a nonnegative substitution budget e and erasure budget u. The callback receives a type number q and a tuple of possible registered replies and returns an endpoint string or None. The physical index is `Q[q]['c']`. The return value is the class number and actual number of calls. It may stop early. The mathematical bound concerns the worst case.

## Calculation limits and provenance

The entry point launches one child at a time. On Windows it installs a Job Object for aggregate committed memory with a ceiling of 27,500,000,000 bytes and fails if it cannot do so. On Linux the launcher caps each process's address space at that value or a tighter pre-existing limit. Use the launcher for the Node.js stages. Direct invocation of a Node.js script does not install the Windows limit. No expanded 33.74 GB file is needed. The two stream encoders process bounded chunks.

The source distribution of GST v2.119 was 4,981,389 bytes with SHA-256 793877bdfa04f7210a1111212769f71cda68714202c6411a022fd96e1641a4a5. All 65 manifest entries matched. Earlier numbered modules and data support the inherited reductions. Historical standalone modes may need files from those earlier releases. Use the commands above to reproduce the present results.

## Paper source

The included English PDF is identical to the separate paper. PROOF_ja.md is the sole Japanese document. The PDF and the proof notes use the same theorem numbers. Their sections are arranged differently. The certificate argument is in PDF Sections 4–6, English notes Sections 4–5 and Japanese notes Sections 5–6. The rank calculation is in PDF Sections 9–10, English notes Section 7 and Japanese notes Section 8.

To typeset the paper, copy GST_v2.120_EN.tex to a separate build directory and run XeLaTeX twice. The fonts are Liberation Serif, Open Sans, DejaVu Sans Mono and Latin Modern Math. The numerical verification requires no TeX installation. The calculation logs document author-side checks only.

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.
