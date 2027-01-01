# Review handoff: v2.136 revision v2136b

DOI 10.5281/zenodo.24938496. Date 2026-12-09.

## Correction

The last removal in Section 7 is -CABD, not -CADB. This is corrected in the
English manuscript, the Japanese proof note, and English PDF page 6.
The final core vector is (4,1,0,0,1,5,3), exactly the stated y_0.
The supplied CSV and Theorem 3's endpoints were already correct.

check_manuscript136.py reads the CSV differences, extracts both printed
operation lists, checks every intermediate state and the printed excesses,
and verifies the endpoint. The regression controls reject both former printed
variants and an altered excess. No mathematical data file was modified.

The Japanese Theorem 2 commentary now states that neither one nor four spare
tickets is ever the minimum, agreeing with the English statement.

## Execution records

The author-side default full verifier has now been executed without --quick
or --skip-manifest. Its full output, snapshot hashes and exit status are in
checks/full136b.log and checks/full136b_receipt.json. LOG_LINEAGE136.md explains
that the older rank86.log and pool207.log came from successful early stages
of a generation attempt that later failed. These historical records are kept
unchanged and are not described as a successful past default full run.

These new author-side records do not change the reviewer's five OPEN items
into PASS. The inherited theory, all-count argument, Newton degree/sign
certificate, full stream hashes, and author execution records remain subjects
for external examination to the extent the reviewer has not verified them.

## Handoff

Use a new work/02 directory; preserve work/00 and work/01. Confirm the ZIP and
English PDF sizes and hashes, the manifest, and equality of the standalone
and archived PDFs. Recheck the corrected printed sequence against the CSV.
Continue the reviewer's existing separate-implementation workflow. No change
to an agreement not to execute distributed programs is requested here.

After review and version confirmation, copy the ZIP and English PDF to the
final PC V2/v2.136 directory and its corresponding Drive directory. Publication
is performed by the author.
