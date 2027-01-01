# Generative Structural Theory v2.137

## Serial Reachability of Optimal Coverage Lotteries, Exact Restart Capacities, Isolated Allocations, and Shortest-Chain Counts for Every 209-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 9, 2026 · DOI 10.5281/zenodo.24975268 · Preprint · CC BY 4.0  
Review revision v2137b. Author-side checks completed. External verification remains open.

The English paper is GST_v2.137_EN.pdf. PROOF_en.md is the source. PROOF_ja.md is the sole Japanese document. ZENODO.txt, metadata137.json and REFERENCES.txt contain the publication fields.

## Result and conventions

All 24 permutations are available. Each edge adds or removes one ticket and both ends are optimal at their own counts. Zero is included. The minimum spare count measures the maximum excess on a path from the given vertex to zero. Reverse the path for construction. No monotone-path or shortest-operation claim is intended.

Every movable vertex is in the component of zero. The exceptional capped components occupy sizes 33m+7 through 33m+10, requiring 4, 3, 2 and 1 spares there. Outside them, any legal removal gives capacity zero. Otherwise any legal addition gives capacity one. No legal move means isolation. At count 40 the histogram in order 0,1,2,3,4,isolated is (144,20,0,0,4,617).

For N=33m+r use 1 to 33 for r. Arrays of polynomial coefficients are constant first. Use the six actual rows of data/counts137.json for the six histogram exceptions at 1,2,4,5,7,13. Total counts are the sum of the six fields. The auxiliary up_only polynomial counts movable states without a removal from N=14 on. Its earlier exceptional values are 0 at 1, 3 at 4 and 7 at 7. In data/isolation137.json total and isolated exceptions are listed separately. In residue 1 only N=1 has no isolated states. The cumulative isolated fraction tends to 774/1081.

## Reproduction

Use Python 3.10+ and Node.js with BigInt support (tested with Python 3.12 and Node.js 24). Run in a clean extraction. The numerical tests use standard libraries. Keep assertions enabled.

    python -B -X utf8 verify137.py
    python -B -X utf8 verify137.py --quick
    python -B -X utf8 verify137.py --manifest-only

The default recomputes the rank certificate and both complete streams. Quick mode omits those three large reruns and checks the stored records. Manifest-only mode checks bytes. The driver runs sequentially. The limit is 27,500,000,000 bytes with a Windows process-tree job limit or a Linux address-space limit. The expanded timing stream is never retained on disk. Its logical parts are independently hashed.

For a count query, an allocation query (POSIX quoting) and a pool query:

    python -B counts137.py --tickets 40
    python -B restart137.py --query '{"ABCD":2,"CADB":3,"CBAD":2}'
    python -B weights209.py --pool pool.tsv --start 0

The allocation input maps orders to nonnegative integer multiplicities. The answer is the minimum spare count or "isolated". The pool TSV has tail and head columns. Duplicate arcs count once. Both endpoints rotate with the selected start. Invalid arcs are rejected.

## Evidence map

- data/serial137.json gives layer counts, sorted-state digests and minimum-spare histograms. data/root_tree137.csv records parent paths. Index zero denotes the empty vector. Sort by size, then lexicographically by the 24 coordinates in data/serial137.json.
- data/trap137.json contains the full component below eleven and the 17-operation witness. data/restart137.json stores both base components, support minima, the 30 side translations and histogram rows. data/induction137.json contains the three vectors and the 33 cover bases.
- data/isolation137.json lists 1,081 type decisions. The parameter called M in the data is J in the English core equations. data/counts137.json gives every class polynomial. data/second137.json records the separate raw-column checks.
- RANK87.md gives the error formulas and degree proof. data/rank87.json and data/spans87.json cover the last failure and boundary. data/ray87.json records the sign totals, regenerated in full mode.
- TIMING209.md gives the formulas. data/arcs.tsv and data/timing209_profiles.tsv give the weights and compressed profiles. data/expanded209.json and data/decoded209.json cover all 24 parts including zero bins.
- SOURCE137.json identifies the initial study and the v2136b archive. SOURCE_DIFF137.patch records changes to adapted sources. Files in inherited/ and continuation/ retain their historical version names and entry points. Only the current top-level drivers should be used for this study.
- checks/ contains generation logs, stage receipts, a PDF audit and the quick rerun. See CHECKS.txt for the execution scope. Paper regeneration in a working copy uses XeLaTeX via paper/build_pdf.py. Optional PDF checking uses PyMuPDF via paper/check_pdf.py. A rebuild can change the PDF digest.

The fixed-experiment endpoint reductions, error convention, empty-pool result and general timing identities are inherited. The separate implementation uses the same mathematical specification. External review is pending. The reproduction commands do not change any reviewer's execution agreement.
