# Generative Structural Theory v2.141 • v2141a

## Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 9, 2026 · DOI 10.5281/zenodo.24975451 · CC BY 4.0

GST_v2.141_EN.pdf is the English paper. PROOF_en.md is its source and PROOF_ja.md is the Japanese proof. The papers in inherited/ are earlier results. ZENODO.md gives the record text. The calculations are author-side and external verification remains open.

## What is counted

Each vertex is an optimal allocation of equally likely tickets on 24 orders. A step adds or removes one ticket. We count the shortest paths to zero and normalize by the minimum at the starting size. In block m write N = 33m + r with 1 ≤ r ≤ 33. At the first block boundary reached by each shortest path, take the combined ACBD and ACDB multiplicity. Its maximum over paths, truncated at m, is J. The present classification concerns J = j < m.

Fix the layer r, the zero-based type, p = ACBD and ell = ACDB. The resulting family has one normalized count polynomial in m, valid for m ≥ j+1. The profile retains a separate polynomial for each exact number of spares used. Different families may define the same polynomial. Different polynomials may take the same value in an individual block.

| Degree | Addresses | Count polynomials | Profiles |
|---|---:|---:|---:|
| 0 | 300 | 4 | 8 |
| 1 | 593 | 21 | 33 |
| j ≥ 2 | 307j+286 | 18j+7 | 25j+12 |

In the binomial basis the top three coefficients determine the entire count polynomial. At each positive multiple of five, exactly one pair needs the third coefficient. The two examples at 211 tickets have normalized counts 73,930 and 71,940. The top two coefficients of both polynomials are 2,560 and 2,688. The next coefficients are 854 and 774.

Within each degree j ≥ 2, seven polynomials describe the first 301 starts by quotient. The following 62 share one value, strictly above those 301, at every m > j. Section 7 lists the five possible ratios at which some of the seven values coincide. At degree eight, two of the 151 polynomials still agree at m = 48. No two agree at any integer m ≥ 49.

The continuations give K(91) = 3,295 and a shortest length of 109 for every optional-arc pool on 217 arms. RANK91.md and TIMING217.md give the supporting formulas.

## Reproduction

Use an unmodified extraction, Python 3.10 or later with assertions enabled and Node.js 20 or later on PATH. Only standard libraries are needed. Keep any redirected output outside the extraction. The three commands are alternatives.

    python -B -X utf8 verify141.py --manifest-only
    python -B -X utf8 verify141.py --quick
    python -B -X utf8 verify141.py

Quick mode reruns the nine original short stages, the degree-eight certificate and the parity witnesses. With the inventory enabled it also audits saved evidence. Full verification also repeats the bivariate grids and both complete stream computations. The driver is sequential. The calculation budget is 27,500,000,000 bytes. The labelled streams are hashed in bounded buffers. The --write and --skip-manifest switches and the Linux capture helper are for a working copy only.

## Queries

    python -B -X utf8 query141.py 5 9
    python -B -X utf8 query141.py 1000000000 2999999999
    python -B -X utf8 query141.py 13 2 0 4
    python -B -X utf8 polynomial140.py 13 2 0 4 6
    python -B -X utf8 polynomial140.py 13 6 1 4 6
    python -B -X utf8 weights217.py --pool pool.tsv --start 0

With one or two arguments query141.py takes j and optionally m. The ratios for the first 301 starts and the next 62 are in units of 2^j C(m,j). With four arguments it takes r, type, p, ell and returns a compact representation. Each [a,b,c,n] contributes n times R_m(a,b) to exact spare use c. The five-digit code refers to the untrimmed representative row of the specified region. The inherited polynomial evaluator takes a fifth argument m and supplies the actual quotient and B exponent. It is intended for modest degrees. For a pool, the input TSV has tail and head columns with indices 0 through 216. Self-loops and forward rim arcs are invalid.

## Reading the certificates

- data/addresses141.json uses clipped p and ell. Add the two saved offsets to the true p and ell to obtain x and y. A profile term [i,k,c,n] gives n R_m(x-i-k,y+k) at spare count c. Missing rows have no below-cap family.
- data/catalog141.json has three regions. At each point discard terms with a negative subscript. Small degrees are tabulated separately in the ascending binomial basis.
- data/separate141.json lists the exceptional same-position pair and all candidate positive resultant roots for the 11 shifts. Each row lists two five-entry codes, y and the admissible x roots of the first equation. None satisfies both equations.
- data/census141.json records the finite checks through degree 40 and counts by block of all equal pairs at degrees 1 through 12. The last witnesses include vectors in ascending order. data/examples141.json contains the numerical examples.
- data/audit141.json gives the 151 degree-eight polynomials in increasing order at 512. Each source is [x,y,code,address multiplicity]. The newton and at512 vectors are in ascending order at origins 0 and 512. Run python -B -X utf8 audit141.py for the direct convolution and adjacent differences.
- data/graph141.json summarizes a fresh BFS using the inherited type generator. It does not load the old distance table. The digest covers increasing sizes 34 through 363 in solve138.items order, restricted to below-cap starts. Decimal fields N,type,p,ell,D,j,Q0,Q1,Q2 are comma-separated with LF and no header.
- SOURCE141.json records the identification of the v2140a archive, unchanged members, adaptation hashes and the initial v2.141 archive. Inherited modules provide selected functions. Use the current verification driver to reproduce the study.
- CHECKS.txt specifies the recorded runs. REVIEW141.md suggests review questions. SHA256SUMS.txt covers every other file.

## Paper and licence

For an optional PDF rebuild, run python -B -X utf8 build_pdf.py in a separate working copy. This step needs Pandoc and pdfLaTeX with the standard TeX Live fonts, mathpazo, helvet, microtype, titlesec, enumitem, fancyhdr and booktabs. Rebuilding may change PDF bytes with the toolchain. Verification of the delivered files requires neither Pandoc nor TeX.

Copyright 2026 Koji Okino, SD Lab LLC. Released under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). Retain the author, source DOI, licence and an indication of changes when redistributing adaptations. Source history and adaptations are listed in SOURCE141.json.
