# GST v2.150 — v2150b correction record

Date: 2026-12-11. DOI 10.5281/zenodo.25003650.
Status: corrected confirmation draft; final placement awaits confirmation.

## Change

The received v2150a review identified an unused stage name in capture150.py.
The tuple controlling additional input-hash recording now contains only
period150 and lattice150. The removed name was not an instruction to launch
a generation stage. The correction does not change the command, dependencies
or output of any of the nine existing generation stages.

Only capture150.py changed among executable sources. SOURCE150.json and
checks/quick_inputs.txt were updated to describe the current bytes. README.md,
REVIEW150.md and CHECKS.txt explain this revision and the new work/02/ review.
SHA256SUMS.txt covers the complete final distribution.

## Preserved evidence

The v2150a ZIP had 82 files and 81 manifest rows. Its size was 12,185,007 bytes;
SHA-256 b96b363a8a25551f0ec70aa95d60dcbe57eefb365876c7709ddd3beb3c05e242.
Its received size, SHA-256, MD5, full manifest and standalone/internal PDF
equality were checked against the received archive.

All original generation receipts remain byte-identical. The original
checks/verify150_final.json and checks/verify150_final.log are historical
v2150a records, not new v2150b runs. Their input snapshot is preserved as
checks/v2150a_quick_inputs.txt, with its original hash. The original log's
78-row manifest preceded three final v2150a record files.

Both proof sources, the English PDF, all data, the mathematical programs,
the verification programs and Zenodo registration text remain byte-identical.
The PDF is 273,040 bytes; SHA-256
720ea781df17b8a70d527edfcadcb7eaba83f4cff9b383fc9aa7d46891bde902.
No Japanese PDF is included.

## New execution

1. The corrected recorder actually regenerated period150 in a disposable
   copy. Stage arguments, all recorded input hashes, stdout and generated
   data match v2150a. The new receipt and stage log are in
   checks/recorder150_v2150b.json and checks/recorder150_v2150b.log.
2. python3 -B -X utf8 verify150.py --quick completed eight programs with
   exit code zero in 128.001 seconds. Largest child peak RSS was
   3,135,533,056 bytes, below 27,500,000,000 bytes. The complete
   code/data input snapshot remained unchanged. See
   checks/verify150_v2150b.json and checks/verify150_v2150b.log.
3. The run checked a manifest of 84 rows. These two execution records and
   this revision note/report were added after the run. The final manifest
   contains 88 rows for 89 ZIP files. The final manifest and evidence audit
   were checked after these additions.

The quick run recomputes arithmetic, boundary spans, parity edges, compressed
profiles, weights and rotation. It checks stored reports for the large rank
grid and the two full streams. Those three large computations were not rerun
for v2150b. The historical generation records remain the evidence for them.
The four changed-input controls were not rerun; their programs are unchanged
and their retained records were checked by the evidence audit.

## Review and placement

Keep the v2150a review record unchanged. Use a new V2/v2.150/work/02/ directory,
after confirming it does not exist, for review record 02. Focus on this small
source change, original/current snapshot attribution, the actual recorder run,
quick-run scope, final manifest and PDF byte identity. The eight original
mathematical review points remain in REVIEW150.md for reference.

All checks remain on the drafting side. Independent verification,
comprehensive priority investigation and explicit eventual no-tie onsets for
every fixed integer c remain open. The earlier review's unperformed checks
must not be relabelled as newly completed.

After confirmation, copy the ZIP and English PDF to both
L:\…\V2\v2.150\ and G:\マイドライブ\AI\V2\v2.150\, then read back
and check sizes, SHA-256, MD5, manifest and standalone/internal PDF equality.
Files larger than 400 MB stay on the PC. Zenodo upload is performed by Koji Okino.
