# Revision v2143b

Date: 2026-12-10. DOI: 10.5281/zenodo.25003345.

## Clarification

Section 6 now distinguishes the asymptotic construction from the finite
census. The interval 334j/1000 <= x <= 337j/1000 selects 13 pairs through
degree 128: j = 92, 95, ..., 128 and x = 31, 32, ..., 43. Every pair
reverses once. The census contains 1,121 other pairs with two reversals.
This does not determine the eventual starting degree.

The clarification appears in PROOF_en.md, PROOF_ja.md, the English PDF,
README.md and ZENODO.md. Title, date, DOI, theorem statements and the
original numerical results are unchanged. No Japanese PDF is supplied.

## Evidence added

- finite_window143.py and data/finite_window143.json give an exact check
  of all 13 pairs by direct binomial sums and forward differences.
- checks/finite_window143.log records its successful execution.
- checks/full143_v2143a.log and its JSON receipt record one sequential
  execution of the full supplied driver, including the rank grids and
  both streams. Wrapper time: 1286.925 seconds.
- checks/SHA256SUMS_v2143a.txt preserves the received inventory.
- The staged v2143b quick log, receipt and inventory document the later
  check of the revision. Final packaging adds the full-run records and other audit materials
  and notes after that staged run; the delivered PDF may also include
  provenance metadata without changes to its rendered content; the final inventory is checked again.

## Scope of remaining questions

| Review item | Status in this revision |
|---|---|
| Inherited definitions and earlier results | Reused with provenance; not independently rederived here. |
| Uniform C2 convergence and compactness | Analytic proof retained; computation does not certify it. No explicit onset degree is given. |
| Four rank grids and both stream bodies | Executed in the full author-side rerun; all saved results agree. |
| Historical 109.102-second run | No supplied log; historical claim only. New executions have their own logs. |
| Supplied numerical programs | All stages of the supplied driver were executed sequentially. |
| External independent verification | Still open. |

## Review and delivery

Use this as the second review draft in v2.143/work/02. REVIEW143.md lists
the revision-specific checks. The prior review draft remains v2143a.
The archive and standalone English PDF are intended for final copying
only after the user designates the version final. Upload is performed
by Koji Okino.
