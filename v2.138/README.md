# Generative Structural Theory v2.138

## Shortest Restarts of Optimal Coverage Lotteries with One Additional Spare, Exact Distance Profiles, and Shortest-Chain Counts for Every 211-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 9, 2026 · DOI 10.5281/zenodo.24975330 · CC BY 4.0  
Review revision v2138a. All computations are author-side. External verification remains open.

The English preprint is GST_v2.138_EN.pdf. Its source is PROOF_en.md. PROOF_ja.md is the only Japanese document. ZENODO.txt, metadata138.json and REFERENCES.txt supply the publication fields.

## Shortest restarts

One move adds or removes one ticket. All intermediate allocations must be optimal at their own count. Counts may drop below the start. A ceiling is absolute, fixed throughout the path. For a movable start of size N, R is the least feasible spare capacity and D is unrestricted distance to zero. The length at R is D+G, with G equal to zero, two or four. At R+1 it is D. The minimum capacity giving D never exceeds four. Positive isolated vertices have no restart.

## Reproduction

Use a fresh extraction, Python 3.10+ with assertions enabled, and Node.js 20 or later. Only standard libraries are needed for numerical checks. Run the following commands from the extraction root. The first is the full run. The other two are alternatives.

    python -B -X utf8 verify138.py
    python -B -X utf8 verify138.py --quick
    python -B -X utf8 verify138.py --manifest-only

The default runs sequentially, limiting the Windows process tree or Linux virtual address space to 27,500,000,000 bytes. The quick run omits only the full rank sign calculation and the two labelled timing stream expansions. It checks their saved reports and recomputes the parity edges. Do not use --write, --skip-manifest or the Linux generation helper capture138.py on a preservation copy. The top-level driver is the reproduction entry point. Scripts under inherited/ and continuation/ retain historical names and standalone examples.

For a shortest path and a pool query, using POSIX quoting:

    python -B query138.py '{"ABCD":4,"ADCB":1,"CABD":2,"CADB":4,"CBAD":2}' --ceiling 14
    python -B weights211.py --pool pool.tsv --start 0

The first query accepts a JSON object of nonnegative integer multiplicities. Omit the ceiling to get only the profile. For the second, the tab-separated file has tail and head columns. Duplicate arcs count once. Both endpoints rotate with the selected start. Invalid arcs are rejected.

## Evidence map

- types138.py and data/bases138.csv specify type numbering. Negative formal coordinates are allowed. solve138.py constructs data/labels138.csv, data/hist138.json and data/certificate138.json. Delta 9 marks individual rows through 33. The spares value -1 marks isolation. The gap_pairs field is G/2. Section 3 explains the offset.
- local138.py assembles upward edges from separate raw bases. Graph construction covers 0–367. The local audit covers positive centers through 363 with neighbors through 364. check138.py enumerates raw multiplicities and runs 137 fresh searches. Each ASCII row for the comparison digest gives ceiling, count, global zero-based index and distance (−1 for failure), comma separated with LF. Indices follow increasing size and lexicographic multiplicities, starting at the empty vector.
- The evidence check invokes ceiling138.py to rerun three capped searches using the generator’s type enumeration. These supplement the local equations for starts 361 through 363 with five spares. Each digest hashes 24 multiplicities in lexicographic order of the order names followed by the distance (−1 for failure), comma separated with LF, one line per allocation in items(n) order.
- data/examples138.json gives six paths. witness138.py uses just the inequalities for the small lower bounds. In data/witness138.json the rows are indexed by additions used and the columns by current size, both starting at zero.
- count138.py enumerates 15 blocks. cells138.py sums the stable cells and checks all paths. In data/cells138.json use per_residue[r-1] with N=33m+r, 1<=r<=33. For a triple [a,b,c] evaluate (a+b*m+c*m*m)/2. Override individual fields using actual_exceptions at N. Keys R_G refer to extra moves, not pairs. The monotone count is a subset of class 0_0. Isolation is separate.
- RANK88.md supplies the signed errors and degree proof. boundary138.py covers the last failure and seven odd sizes. ray88.mjs checks the all-larger claim. data/ray88.json records its sign totals.
- TIMING211.md gives the timing formulas. data/arcs.tsv and data/timing211_profiles.tsv give weights and compressed profile data. The direct and decoded reports include all labelled zeros. Canonical ASCII begins with the tab-separated header tail, head, introduced, removed, count. Rows are in numeric lexicographic order on the first four fields, tab separated, LF terminated. The header belongs to part one. Only hashes and counts are retained for the expanded stream.
- SOURCE138.json identifies the previous archive and the initial study. SOURCE_DIFF138.patch compares selected adapted sources with v2137b. The inherited coverage reduction and timing identities are used within their original scope.
- checks/ contains stage logs, receipts, a PDF audit and the quick verification record. See CHECKS.txt. To typeset in a working copy use python paper/build_pdf.py with XeLaTeX. The optional paper/check_pdf.py audit requires PyMuPDF. Rebuilding can change PDF bytes.
