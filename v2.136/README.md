# GST v2.136 - review distribution v2136b

**Reconfiguring Optimal Coverage Lotteries at Every Ticket Count: Sharp One- and Two-Ticket Rewrite Bounds, a 33-Residue Classification of Serial Buffers, and Shortest-Chain Counts for Every 207-Arm Pool**

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 9, 2026 · DOI 10.5281/zenodo.24938496 · CC BY 4.0

This is the completed author-side manuscript and reproducible review package. External review remains pending. The English paper is `GST_v2.136_EN.pdf`, with source `PROOF_en.md`; the sole Japanese document is `PROOF_ja.md`. No Japanese PDF is included. The standalone English PDF is byte-identical to the copy in the ZIP.

## Revision v2136b

The final removal in the twelve-operation example is -CABD. Revision v2136a
printed -CADB in both manuscripts and on PDF page 6; the CSV certificate was
already correct. The corrected operation sequence is now checked against all
thirteen CSV states, and regression controls reject the former English and
Japanese errors. The Japanese note also states that one spare is never the
minimum. The mathematical data and continuation programs are unchanged.

`checks/full136b.log` records the default full verifier without --quick or
--skip-manifest. It includes the complete rank certificate and both complete
stream expansions, commands, child outputs, output hashes and elapsed times.
The snapshot and its relationship to the final delivery are recorded in
`checks/full136b_receipt.json`. This is author-side execution, not external
review or evidence of execution on a reviewer's PC.

The earlier rank86.log and pool207.log are successful stages of the first
v2136a generation attempt; that attempt subsequently failed in weights207.py.
They are historical stage outputs. The full v2136b run recomputes both stages
and all later stages. See LOG_LINEAGE136.md for the precise provenance.

## Main results

All 24 orders of A=00, B=01, C=10 and D=11 are allowed. An allocation is optimal precisely when its seven prefix counts dominate M(N) as defined in the paper.

The least connecting batch capacity is zero for N=3,6, one for N congruent to one modulo three, and two otherwise. The exact finite serial buffers, apart from N=3,6, are:

| Extra capacity | Residues modulo 33 |
|---:|---|
| 2 | 0, 3, 12, 21 |
| 3 | 11, 17, 26, 32 |
| 5 | 6, 8, 15, 30 |
| 6 | 14 |

The other twenty residues have no finite buffer connecting all base allocations. Every serial state must be optimal at its own count, and the count may never fall below its initial value. Nineteen residues have a dead-end state; residue 23 has a two-layer trap. Infinity does not assert that every pair is disconnected.

For every N=33m+14 an explicit pair at direct rewrite cost two needs exactly twelve serial operations and six spare tickets. A three-translate cover from N=83 lifts the finite upper-bound certificates to every count; 83 is sharp for these translations. Complete relaxed affine-type graphs and periodic potentials give the lower bounds.

The continuation proves K(86)=3,113 and gives shortest-chain counts for every pool of 42,435 optional arcs on 207 arms, with minimum chain length 104. There are 817 profiles and 227,281,860 labelled timing bins. The formula expansion and a separate compressed-data decoder agree on all stream digests.

## Reproduce

Use Python 3 and Node.js. Keep assertions enabled. No third-party Python package is required for numerical verification.

```
python -B -X utf8 verify136.py
python -B -X utf8 verify136.py --quick
python -B -X utf8 verify136.py --manifest-only
```

The default run recomputes the full rank certificate and both expanded timing streams. Quick mode omits those three expensive steps and checks their stored results and structural invariants. Manifest-only mode checks bytes; it is not a mathematical verification. The driver runs sequentially under 27,500,000,000 bytes. Windows uses a process-tree job limit; Linux uses an address-space limit. Streams are hashed incrementally, never retained as expanded files. Each logical part has nine consecutive tails and is below the byte limit.

To regenerate numerical evidence use a working copy: `python -B generate136.py` rebuilds continuation data. The main and second reconfiguration programs and `check_structure136.py` accept `--write`. Regeneration can invalidate the manifest. `paper/build_pdf.py` additionally requires XeLaTeX and rebuilds the English PDF from the English source.

For a pool TSV with `tail` and `head` columns:

```
python -B weights207.py --pool pool.tsv --start 0
```

Duplicate arcs are treated as a set. Both endpoints are rotated for the selected start. Invalid optional arcs and out-of-range starts are rejected.

## Certificate map

- `data/rewrite_trees136.csv`: 27,870 actual batch edges at the induction bases.
- `data/serial_trees136.csv`: 1,914 actual serial edges connecting base allocations.
- `data/induction136.json`: 33 cover rows, three translations and impossibility witnesses.
- `data/invariants136.json`: all affine bases, all 472 linear edges and thirteen potentials.
- `data/structure136.json`: six type totals and all three uncovered allocations at 82.
- `data/serial_example136.csv`: thirteen states of the twelve-operation example.
- `RANK86.md`, `data/ray86.json`: definitions, proved degree bounds and exact sign totals.
- `TIMING207.md`, `data/arcs.tsv`: exact bin formulas and weights for every labelled arc.
- `data/expanded207.json`, `data/decoded207.json`: whole-stream and 23 part digests.
- `SOURCE136.json`, `SOURCE_DIFF136.patch`: source provenance and specialization changes.
- `checks/`: execution records identified by revision in LOG_LINEAGE136.md; `provenance/`: explicitly historical initial records.
- `ZENODO.txt`, `metadata136.json`, `REFERENCES.txt`: publication metadata.

The second implementation does not import the enumeration or graph construction modules. It is still an author-side calculation using the same mathematical specification. The inherited optimality criterion and graph/timing theory are not independently rederived in this package. The initial-study records under provenance retain their historical pending status and are superseded by the present certificate data.

Suggested review placement: a new `V2/v2.136/work/02/` directory. After review and version confirmation, copy the ZIP and English PDF to the PC `V2/v2.136/` directory and the corresponding Drive directory. Publication is performed by the author.
