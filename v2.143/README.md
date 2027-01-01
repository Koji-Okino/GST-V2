# Generative Structural Theory v2.143 • v2143b

## Double Order Reversals in Shortest Restart Counts, an Eventual Two-Reversal Bound in the Interior, and Shortest-Chain Counts for Every 221-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 10, 2026 · DOI 10.5281/zenodo.25003345 · CC BY 4.0

Start with GST_v2.143_EN.pdf. Its text and Japanese proof are in PROOF_en.md and PROOF_ja.md. ZENODO.md contains the record text. RANK93.md and TIMING221.md give the two continuing calculations. REVIEW143.md lists review questions; REVISION143.md explains the changes and review status. All supplied checks are author-side. Independent external verification remains open.

## Which result applies?

At degree 12, (7,10420) and (9,10120) reverse twice. The second is smaller precisely at blocks 15 through 21. At every sufficiently large degree, codes 10420 and 10120 at positions x and x−2 reverse twice for every integer x from 0.334j through 0.337j.

For each fixed positive endpoint exclusion fraction below one half, all pairs in the remaining interval eventually have at most two reversals, and at most one at position gap 15 or greater. No explicit starting degree is supplied. The finite census covers every position through degree 128. The general endpoint problem remains open. The specific interval construction above selects 13 pairs through degree 128, at degrees 92, 95, ..., 128. Each reverses once; the census double reversals occur outside this restricted construction.

## Reproduction

Use a clean extraction. Put redirected output outside the extracted directory. The calculation programs require only standard libraries, assertions enabled and Node.js on PATH. The original recorded versions are Python 3.12.16 and Node.js v24.22.3. The full rerun receipt records the versions used for the revision.

    python -B -X utf8 verify143.py --manifest-only
    python -B -X utf8 verify143.py --quick
    python -B -X utf8 finite_window143.py
    python -B -X utf8 verify143.py

The first command checks all other files against SHA256SUMS.txt. Quick mode also regenerates the exact limiting polynomial certificates, seven span windows, profiles, weights, rotations and parity witnesses and checks saved evidence. The full command adds census143.py, recheck143.py, the four rank grids and both streams. It runs sequentially. The calculation limit is 27,500,000,000 bytes. The two logical streams each exceed 115 GB and are hashed with bounded buffers. No expanded file is required. Generation tools and --write or --skip-manifest options are for separate working copies. The Linux-only capture143.py records generation stages, and is unnecessary for verification. The full supplied driver has also been executed sequentially on the received v2143a archive; its log is included. All original numerical programs and data remain unchanged in v2143b.

## Navigating the evidence

- finite_window143.py checks the 13 pairs in the construction interval through degree 128. It evaluates the defining coefficient formula using binomial sums, translates by forward differences, and certifies exactly one reversal from a single coefficient sign variation and opposite endpoint signs. It shares the catalogue with the census.

- limit143.py checks the exact sign tests in Sections 4 and 6. In data/limit143.json, bounds contains the code, logarithmic derivative bound and count of nonzero transformed coefficients. Refined pairs are zero-based indices into the interior list. Each tree row gives gap, number of comparisons, number of terminal intervals and maximum depth. Every split point is tested separately. Witness entries give v, rho and f as fractions. The proof of uniform convergence in Section 3 is analytic.
- census143.py evaluates at m=j+1 through 2j+1. Every vector is ordered by increasing binomial index and the list is sorted by reversed vectors. The digest hashes one comma-separated decimal vector per line with LF. Each bit mask represents a set of later indices. In data/census143.json, at_least gives counts for at least 0, 1, 2 and 3 coefficient variations. Reversals counts actual changes, with tied blocks omitted. An event is [earlier index, later index, earlier y, earlier code, later y, later code, coefficient variations, first blocks of new signs, ties, certified positive tail from]. The difference is later minus earlier. Only candidates with at least two coefficient variations are stored. There are no ties among those candidates. The file is not a full tie list.
- recheck143.py uses a separate convolution and integer packing to recreate the translated vectors. It checks all candidate endpoints and certifies positive tails. It shares the regional catalogue. The longest record gives interval length, degree, earlier and later indices and the two change blocks. The second construction does not repeat the bit-mask census.
- data/order142.json is the earlier census through degree 64, used as a regression test. SOURCE143.json gives SHA-256 values for 15 unchanged files and 14 adaptations or partial reuses. Parent sources for the new comparison arguments are cited in the paper. The inherited folder includes earlier proofs for context.
- data/spans93.json contains the seven paired row digests. data/ray93.json gives the sign summaries for the large-size proof. Running the full check recomputes the grids.
- data/arcs.tsv and data/timing221_profiles.tsv give the weights and compressed timing profiles. To evaluate a pool run python -B -X utf8 weights221.py --pool pool.tsv --start 0 with integer columns tail and head separated by a tab. Put this input outside the extraction and give its path. Duplicate arcs count once. Loops and rim arcs are excluded. The stream reports include their header in the first part.

## Typesetting and licence

Optional typesetting uses python -B -X utf8 build_pdf.py in a separate copy, with Pandoc, a configured pdfLaTeX installation, Palatino, Helvetica, Latin Modern and the packages in the script. The script creates the plot directly from exact degree-12 counts and substitutes it for the plot input in PROOF_en.md. Typesetting replaces the PDF in that copy. Byte identity across TeX installations is not assumed.

Copyright 2026 Koji Okino, SD Lab LLC. Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). Retain attribution, indicate changes and link the licence when distributing adaptations.
