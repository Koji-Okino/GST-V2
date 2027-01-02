# Generative Structural Theory v2.116 — Mixed Observations with Errors and Erasures, a Parity Law for Optimal Fixed Query Counts at Every Distance, and Shortest-Chain Counts for Every 167-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 6 December 2026  
DOI 10.5281/zenodo.24850351

The English paper is GST_v2.116_EN.pdf. The source is source/paper.tex. PROOF_en.md and PROOF_ja.md provide the English text and Japanese proof. ZENODO.txt contains the record fields. PROVENANCE.txt and REPLAY.txt describe the inputs and the author-side run. To typeset the source, use XeLaTeX twice or Tectonic with P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. PDF serialization can change the file digest.

Theorems 1–4 give the distance criterion, optimal fixed schedules and adaptive depths. Theorems 5–6 give the rank-66 threshold and the 167-arm pool count. The period argument in Theorem 1 is a specialization of known parametric integer programming theory. The parity and depth formulas use this particular instance.

## Scope

The known indexed tail (354,1,0) leaves 70 histories at denominator 1,003,944. The exact answers separate 42 classes. An observation is an increment D, count w or interval I at a positive index. A coordinate is the pair of type and index. By default no coordinate is used twice on a path. Different types at one index are allowed. Errors change individual answers. An erased answer returns a question mark. An interval pair is a single answer. The common tail is reliable. Shared upstream corruption of multiple answers is outside this model.

## Run an identification

    python -B query116.py --simulate 485 --errors 1 --erasures 1 --bad 1 --erase 2
    python -B query116.py --simulate 719 --errors 1 --erasures 1 --bad 1 --erase 2
    python -B query116.py --errors 1 --erasures 0 --simulate 719 --bad 2
    python -B query116.py --fixed --simulate 485 --errors 1 --erasures 0 --bad 3
    python -B query116.py --fixed --repeat --errors 2 --simulate 485 --bad 1 4
    python -B query116.py --test

Omit --simulate and the injected error arguments for interactive mode. Use a single integer for D or w, two comma-separated integers for I, and ? for an erasure. Enter canonical integer strings. The default is one wrong answer and no erasures. In simulation --bad and --erase use one-based step numbers on the actual path. A step after termination is never reached. An unrecognized ordinary answer follows the first ordinary child, covering all out-of-alphabet substitutions. The decoder assumes the stated budgets hold.

All six feasible no-repeat mixed budgets are available. The special --tags DI tree also supports one substitution without erasures. With --fixed use any of D, w, I, Dw, DI, wI, DwI. The --repeat switch enables fixed designs for arbitrary distances. Their explicit lists grow linearly with the distance. Use fixed116.repeat_cost(tag,k) for the size alone at large k.

## Verification

Extract to a fresh directory. Use 64-bit Python 3.10 or later with assertions enabled. Full mode additionally needs Node.js 18 or later. The Windows launcher applies the 27,500,000,000-byte job limit. Run commands sequentially.

    python -B verify.py --quick
    python -B verify.py
    python -B audit116.py

Quick mode checks the manifest, fixed plans and exact dual bounds, the parity certificates, all adversarial lower-bound states, all seven trees, the rank boundary, the saved ray report and the 167-arm profiles and weights. Full mode additionally rebuilds the old candidate data, all 1,331,200 intervals, quadratic checks, the new trees, the entire rank certificate and both expanded-stream hashes. Set GST_OLD_DATA to the absolute path of the extracted v2.115 data folder for both old table byte checks. Otherwise the old digests are checked. No expanded stream is written.

The separate audit116.py uses only the endpoint changes and stored witnesses to reconstruct capacities, evaluate 30 schedules, propagate the remaining budget of each possible class through all trees and check the two example transcripts. The --quick run is optional when the full check is run. The solver is never needed for either check.

## Evidence map

- mix116.py groups all available coordinates into partitions. The run endpoints are inclusive and null denotes an infinite tail. Q identifiers and class numbers start at zero. D, w and I are kept distinct in the capacity calculation.
- fixed116.py checks every lower-bound block against the actual separating sets for the 861 class pairs. data/fixed116.json holds integer plans and rational dual witnesses. data/witness116.json contains the exact class pairs, partitions, concrete fixed schedules and repeatable building blocks. Answer labels in a partition refer to its earliest occurrence. Actual values at other occurrences are recomputed.
- build_fixed116.py is optional and requires NumPy and SciPy with scipy.optimize.milp. It prints candidate witnesses. Solver choices can vary. No solver or numerical tolerance is needed for verification.
- lower116.py checks the proof of impossibility at depth 4 without errors and depth 7 with one error. The certificate is a list of [unused error mask, exhausted error mask, remaining depth] in increasing depth. The check only needs elementary terminal tests and already verified states.
- adapt116.py and robust116.py construct decision trees. data/trees116.json contains each tree as [type,index,answer-to-child map], or a class number at a leaf. Order matters for the fallback answer. The optional --write modes of fixed116.py, lower116.py and robust116.py regenerate their respective evidence files. Use an experimental copy for regeneration.
- rank66.py and ray66.mjs certify the boundary and infinite range. weights.py, pool167.mjs, expanded167.mjs and decode167.py handle the fixed-pool counts. A pool is a TSV file with tail and head columns, numbered 0 through 166, excluding loops and rim arcs. Use python -B weights.py --pool pool.tsv --start 7.
- The older support modules are inherited from v2.115. Use the current launcher. Some old standalone entry points require data from their own versions.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).
