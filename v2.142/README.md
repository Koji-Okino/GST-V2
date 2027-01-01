# Generative Structural Theory v2.142 • v2142a

## Counting Shortest Restarts of Optimal Coverage Lotteries, a Cubic Order Reversal Without a Tie, Permanent Rankings Through Degree 64, and Shortest-Chain Counts for Every 219-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 10, 2026 · DOI 10.5281/zenodo.24975488 · CC BY 4.0

Read GST_v2.142_EN.pdf for the English paper. PROOF_en.md is its source. PROOF_ja.md gives the Japanese proof. ZENODO.md contains the record text. RANK92.md and TIMING219.md give supporting definitions and formulas. The calculations are author-side. Independent external verification remains open.

## What changes between blocks?

A move adds or removes one ticket while preserving optimality. Divide the number of shortest paths to the empty allocation by the minimum positive count for the starting size. The paper compares these quotients at integer blocks m, with N = 33m + r and 1 ≤ r ≤ 33. A degree j family is used only at m > j.

At 211 tickets, A has 64 fewer units of normalized path count than B. At 244 tickets it has 28 more. The same two families, extended to degree 3n, reverse exactly once without a tie. Theorem 1 gives the exact last block before reversal, with a correction only at n = 21. The zero-spare contributions keep their order.

For all distinct polynomials within one degree, L is the last block with a tie and S is the first block of permanent strict order. Across degrees 1 to 64 the census covers 37,884 polynomials and 14,733,894 pairs. The largest S is 1,004,410 at degree 61. The universal result for the selected pair gives a cubic lower bound on S along degrees divisible by three. The census places no upper bound on S beyond degree 64.

## Reproduction

Use a fresh extraction and keep any redirected output outside it. The numerical programs use standard libraries. The recorded environment used Python 3.12.16 and Node.js v24.22.3. Enable assertions, keep node on PATH and choose one of the following commands.

    python -B -X utf8 verify142.py --manifest-only
    python -B -X utf8 verify142.py --quick
    python -B -X utf8 verify142.py

The first command checks the inventory. Quick mode also repeats the cubic certificates, recurrence calculation, seven boundary sizes, compressed timing profiles, weights, rotations and parity edges, then audits the stored evidence. Full mode adds the complete pair census, rank grids and two stream computations. The driver runs sequentially. The calculation limit is 27,500,000,000 bytes. The streams are hashed in bounded buffers. No expanded stream file is needed. Use --write, --skip-manifest and capture142.py only in a generation copy.

## Reading the evidence

- Run python -B -X utf8 cubic142.py 21 to display the transition at degree 63. The argument is n. Without an argument the program verifies the 31 small cases and the two positive forward-difference certificates at 32. See data/cubic142.json.
- data/order142.json uses zero-based indices in increasing ultimate order. Each source is [y, code] with x = j − y. Ties are [m, i, k]. A double reversal records [i, k, first negative block, last negative block] for the ultimately positive difference. The coefficient hash uses one ascending vector per line, comma-separated decimal integers and LF.
- data/direct142.json reports the recurrence check and selected pairs of allocations. The recurrence and convolution share the regional catalogue. The full pair calculation establishes exhaustiveness of the tie list.
- data/spans92.json and data/rank92.json cover seven odd sizes. data/ray92.json gives the all-larger-size sign counts. The full calculation regenerates all four triangular grids.
- data/arcs.tsv and data/timing219_profiles.tsv encode 47,523 arc weights and 865 profiles. Run python -B -X utf8 weights219.py --pool pool.tsv --start 0 with an external TSV containing tail and head columns. Labels run from 0 to 218. Omit loops and directed rim arcs. The expanded and decoded reports include the header in the first part.
- SOURCE142.json identifies the predecessor, inherited files and adaptations. CHECKS.txt describes the recorded executions. REVIEW142.md gives review questions. SHA256SUMS.txt covers every other member.

## Typesetting and licence

For optional typesetting run python -B -X utf8 build_pdf.py in a separate copy. This replaces the PDF in that copy. It needs Pandoc, pdfLaTeX and the packages in build_pdf.py, including mathpazo, helvet, microtype, titlesec, fancyhdr and booktabs. PDF bytes can change on rebuilding. Numerical verification requires neither Pandoc nor TeX.

Copyright 2026 Koji Okino, SD Lab LLC. Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). Retain attribution, source DOI and licence and identify changes when distributing adaptations.
