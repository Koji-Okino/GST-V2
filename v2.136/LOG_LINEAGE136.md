# Execution-log lineage for v2.136

All execution records are author-side. These records do not establish external
review or execution in any other environment.

| Record | Origin and scope |
|---|---|
| checks/rank86.log | Successful rank stage of the first v2136a generation attempt. The seven boundary sizes and 21,763 comparisons passed before the later failure. |
| checks/pool207.log | Successful pool/profile stage of that same first attempt. |
| provenance/generation_attempt_1.log | The first v2136a run: rank and pool stages passed, then weights207.py raised IndexError. It is not a complete successful run. |
| checks/generation136_continued.log | The corrected v2136a continuation, starting at weights207. It includes ray86, both full stream expansions, and rotation. |
| checks/quick136.log | The final v2136a quick verifier. It omits the large rank and stream reruns, as explicitly stated. |
| checks/numerical136.json | The historical v2136a stagewise execution receipt and its code hashes. |
| checks/manuscript136b.log | New direct comparison of the printed English/Japanese operations with all CSV states. |
| checks/controls136b.log | Rejection controls, including the two former printed-operation errors. |
| checks/full136b.log | Default v2136b verifier, without --quick or --skip-manifest: includes all rank and stream checks. Child commands, outputs and output digests are retained. |
| checks/full136b_receipt.json | Exact full-run snapshot, code/data identities, exit status and delivery-only differences. |
| checks/pdf136.json | Historical v2136a PDF build and delivery hashes. |
| checks/pdf136b.json | Corrected PDF build and render/text checks; includes delivery normalization if applicable. |

The serial CSV, all numerical data, and the mathematical continuation code are
unchanged from v2136a. The default verification reruns them against those same
saved results. The manuscript error was an incorrect final removal in the
printed example, and is addressed by a dedicated manuscript-to-CSV check.
