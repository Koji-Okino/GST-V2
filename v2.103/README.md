# Generative Structural Theory v2.103 — final distribution

Koji Okino, SD Lab LLC · 4 December 2026
Reserved DOI: https://doi.org/10.5281/zenodo.24763597
License: Creative Commons Attribution 4.0 International.

This package contains the English paper, its English text source, the Japanese
proof text, exact calculation programs and their data. The calculations are
author-side checks, not independent validation. The DOI is reserved; this package
does not imply that the deposit has been published.

## Final distribution preparation

This final distribution is based on preliminary check package 02. Only this
README and SHA256SUMS.txt change. The other 40 members remain byte-identical,
including both proof texts, the English PDF, all data, every calculation script,
source/paper.tex, ZENODO.txt, CORRECTIONS.txt and both replay records. No numerical
calculation was rerun for this publication-preparation change. Final checks cover
the exact member differences, the manifest, archive extraction and the printed
claims already checked by scripts/check_release.py. The previously reviewed PDF
is retained without typesetting or metadata changes.

REPLAY.txt preserves the correction record without rewriting its outputs.
Its ENVIRONMENT, RUN, EXIT and SUBSET lines, timestamps and correction-summary
lines were produced by an orchestration wrapper outside this distribution;
they are not stdout emitted by the archived calculation scripts. The RUN paths
are normalized archive-relative paths and the interpreter label is python.
The output between each RUN and EXIT is the corresponding archived program's
recorded output. SUBSET lines report the wrapper's arithmetic summaries of the
two specified length sets. Running scripts/verify.py reproduces the checks and
their program output, not the complete annotated REPLAY.txt byte sequence.

The recorded correction run used Linux, Python 3.12.16 and Node.js v24.22.3.
As stated by windows_job_limit_applied=false, it did not activate the Windows
Job Object memory ceiling. The archived PC entry point still applies the
27,500,000,000-byte process-tree ceiling when run on Windows. No Windows run or
measured peak-memory claim is inferred from the Linux record.

Review record v2103c reports 118 PASS, 0 FAIL and 3 OPEN among 121 checks.
That report describes author-side matching, not independent validation. Its
OPEN items were the undelivered viewing PDF, external-source checking, and
checking of the author's execution and Theorems 1-4. A viewing PDF is provided
again with this distribution; receipt is not inferred from its creation.
The two substantive OPEN items are not relabelled as externally verified.
Koji Okino performs the Zenodo upload; creating this final package is not a
claim that publication has already occurred.

## Deposit copy and delivery

For deposit and final placement, use the English PDF extracted from the verified
ZIP. A separately delivered viewing copy may acquire additional provenance
metadata. The archived PDF is the canonical byte sequence covered by the
manifest. Equality before delivery does not establish byte equality after
delivery. Re-extract the PDF from the ZIP rather than trying to remove metadata
from a delivered viewing copy. The title, DOI, date and twelve keywords in the
archived PDF agree with ZENODO.txt; keyword order and spelling are identical.
SHA256SUMS.txt covers every other archive member using original bytes and LF
text line endings. Japanese text is confined to PROOF_ja.md. The English
placeholder <My Drive> below denotes the user's existing localized Drive root;
it is not a request to rename that root.

## Correction from precheck 01

The mathematical results and all data files are unchanged. This revision removes
the Japanese folder-name characters from this README, makes ZENODO.txt the exact
ASCII-symbol source for the displayed description, aligns PDF keywords, restores
the viewing-copy caveat, and cites reference [7] at the recurrence bound in both
proof texts. ZENODO.txt now declares Language: English (eng).

The decoder now directly checks its reconstructed full-pool ratio against the
printed numerator and denominator, separately from pools.json. The release
checker binds those constants to both proof texts. The correction replay checks
these changes and reruns the decoder, every direct timing integer and its
expanded digest. Pattern and rank programs and data remain byte-identical; their
full replay is retained, not represented as a new run. This correction does not
turn author-side calculations into external validation.

The proposal's selected lengths were
1,5,16,21,78,79,99,100,101,177,178,278,279,1000: 7,919 phase cells and
3,531,844 adjacent arrival differences. The fourteen publication examples use
10 instead of 78. They are a different subset (7,772 cells and 3,518,270 gaps).
The release's direct verification covers every h=1..1000, not either subset:
1,657,730 cells and 1,037,552,705 gaps. No proposal subset count is used as
evidence for the publication example set.

## Main results

- Theorem 1 gives every positive atom of the stall position and excess (J,E),
  using consecutive denominators p,q,Q and their two errors. Contributions at
  the same pair are added. The first possible position is p or q at the specified
  switch h=p+q-1, with no gaps in the range of possible positions.
- Theorem 2 counts positive first-arrival vectors without enumeration. It covers
  every fixed h. The command supplied here certifies h through 10^12.
- K(53)=1913. The all-size integer certificate starts at 1915 arms, with the
  boundary scan covering 1907, 1909, 1911, 1913, 1915 and 1917 arms.
- All 2^19599 fixed pools on 141 arms have distance 71. The timing table has
  48,703,515 bins: 46,906,019 positive and 1,797,496 zero.

## Files

- GST_v2.103_EN.pdf: English paper.
- PROOF_en.md: English source, including the proofs and references.
- PROOF_ja.md: Japanese proof text. This is the only Japanese-language member.
- source/paper.tex: typesetting source (XeLaTeX, P052, Open Sans and Latin Modern Math).
- ZENODO.txt: title, description, keywords, creator and references.
- scripts/classify.py: explicit joint law, position marginal and support count.
- data/classification.tsv: all 1,000 classification summaries.
- data/classification_examples.tsv: all atoms at fourteen specified lengths.
- data/classification_checks.json: comparison counts, digest, certified large
  evaluations and the full continued-fraction prefix used.
- scripts/waiting.py and scripts/process.py: inherited last-wait and direct
  binary-word algorithms; the latter supplies the direct scan for classify.py.
- data/process_*.tsv and data/process_checks.json: retained v2.102 summaries.
  The canonical joint digest is checked again by classify.py.
- data/waits.tsv, statistics.tsv and joint_examples.tsv: inherited final-wait data,
  regenerated by waiting.py. These are not the new full-process classification.
- scripts/rank53.py, exact_rows.py, direct_rows.py, ray53.mjs: rank witnesses
  and the integer certificate; data/rank_windows.tsv and ray53.json store results.
- scripts/timing.mjs, pools.mjs, expanded.mjs and verify_timing.py: direct timing
  formulas, compressed tables, decoder, fixed-pool queries and streamed hashes.
- scripts/check_timing_scope.py: six deliberate wrong-scope checks.
- data/pools.json, families.tsv, arcs.tsv and timing_profiles.tsv: 141-arm data.
- data/timing_checks.json: explicit 141-arm / 137-span / 9453-interior-arc coverage.
- data/expanded.json: canonical expanded-stream size and SHA-256.
- scripts/check_release.py: numerical links between manuscript and stored results.
- scripts/pc_limit.py: Windows process-tree memory budget.
- REPLAY.txt: correction replay, with recorded environment and normalized commands.
- REPLAY_precheck01.txt: original full precheck-01 transcript, preserved byte for byte.
- CORRECTIONS.txt: scope and dispositions of the precheck-01 review findings.
- SHA256SUMS.txt: hashes of every other distribution member.

## One sequential replay

Use 64-bit Python 3.10 or later and Node.js 18 or later. No Python package beyond
the standard library is needed for the computational checks. Do not use Python
optimization flags (-O or -OO), which disable assertions.

```text
python scripts/verify.py
```

The entry point verifies all member hashes, the last-wait results, the new law
and all binary-word discovery vectors for h=1..1000, the rank witnesses and ray,
the pool tables, explicit timing coverage, direct timing integers and both
expanded-stream hashes. It also checks that key manuscript claims match the
stored data. A mismatch raises an exception and prevents the final PASS.

On Windows, the entry point installs a Job Object limit of 27,500,000,000 bytes
for its whole process tree before starting workers. All steps run sequentially.
If the limit cannot be applied, the program stops. Start with this entry point;
running a Node.js worker directly does not install that Windows limit. On other
operating systems the Windows limit is not installed. The limit is a ceiling,
not a measured claim about peak use. Do not start parallel replays on the PC.

To additionally compare both regenerated predecessor tables byte for byte with
an extracted v2.102 package:

```text
python scripts/verify.py --previous-data "PATH_TO_V2_102/data"
```

Without that option the regenerated tables are still checked against the two
embedded v2.102 SHA-256 values. The retained wait/process files are byte-identical
to the predecessor; their interpretations and parameter ranges are unchanged.

## Count or list processes

```text
python scripts/classify.py --count 1000000000000
python scripts/classify.py --distribution 178
```

Count queries allow 1 <= H <= 10^12 and do not enumerate the support. Distribution
output is limited to H <= 1000 to avoid an accidental enormous text dump. Mass
columns A and B mean A+B*alpha, exactly; mass_pct is a rounded percentage. The
atom with J=H+1 and E=0 is no stall. Arrival j is H+j-1+E if j>J, and H+j-1 otherwise.

## Ask for a fixed pool

Prepare a UTF-8 TSV with header `tail` and `head`, followed by one optional arc
per row. Labels range from 0 to 140. Loops and directed rim arcs are rejected;
duplicate optional arcs are treated as one member of the pool.

```text
python scripts/verify_timing.py --pool pool.tsv --start 0
```

The selected start can be any leaf 0..140. The answer is the exact shortest-chain
count. Empty pool: 3C; singleton start -> start+2: 3C+C/9730, with C=140!/2^70.

## Large timing expansion: PC storage only

The full expansion is 10,816,237,998 bytes, including its header. It is not in
the ZIP and is not needed for verification. Both direct and decoded paths hash
the same 48,703,515 rows in memory-bounded blocks. If an actual TSV is wanted:

```text
python scripts/verify_timing.py --timing timing_141.tsv
```

The destination must not already exist. Keep this file on the PC; it exceeds
400 MB and must not be copied or uploaded to Google Drive. The PDF and compressed
ZIP are below that cutoff. Temporary and expanded calculation outputs are not
publication deliverables.

## Checks and their limits

For h=1..1000 the direct scan covers 1,657,730 phase cells, 1,037,552,705 adjacent
arrival differences and 1,425,245 positive masses. Joint law, count, position,
position marginal and completion CDF all agree. The general statements rely on
the proofs, not extrapolation from this finite range. The four large support
counts are certified formula evaluations, not direct enumerations.

The 53rd-rank check compares 11,448 spans with direct sums; the certificate has
52 adjacent pairs and 252,760 mixed differences. Its two quadrants and 4,788
small sign rows are regenerated by ray53.mjs. All 1,374,205 timing integers are
compared between the compressed decoder and the direct formula. Five-arm state
enumeration and the 139-arm regression provide additional consistency checks;
they are not a separate 141-arm state-space enumeration.

## Final placement

Koji Okino uploads the final package to Zenodo. After checking this distribution, copy
the final distribution ZIP and the English PDF extracted from that same ZIP to
both `...\V2\v2.103\` and `G:\<My Drive>\AI\V2\v2.103\`, then read them back
and compare their SHA-256 values. Preserve preliminary check packages separately.
Do not describe a copy, a read-back or a publication as completed unless it was
actually performed. Files over 400 MB remain on the PC only.

## External-source scope

The recurrence formula is stated in [10], equation (1.1), with attribution to
[3]. The trapezoidal characterizations in [14], Section 2, Propositions 2.8 and
2.9, attribute the underlying result to [13]. The complete 1940 and 1999 texts
were not directly inspected for this revision. [11], Section 1.2, gives the
Rauzy-graph input. [9] defines initial non-repetitive complexity, and [16] studies
Sturmian slope/intercept structure and initial repetitions. The literature
comparison is limited to these cited inputs, not an exhaustive priority claim.
These source checks and the proofs remain author-side work.
