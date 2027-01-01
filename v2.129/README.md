# GST v2.129 finalized distribution

Koji Okino · SD Lab LLC · December 8, 2026  
DOI 10.5281/zenodo.24891520 · CC BY 4.0.

Three price settings fixed before the budget is known achieve at least
2464793/2512451 of the corresponding distance-aware coverage optimum.
The exact one-, two-, three- and four-setting guarantees are 35/54, 7/8,
2464793/2512451 and one. The optimal family collections are unique and
nested. Actual price vectors are not unique. With prices one and two,
there are 2^17, 2^39, 2^63 and 2^82 unordered realizing price collections.

The supplied proposal-review summary reports no mathematical or computational
discrepancy. This distribution corrects its two editorial findings and records
the five OPEN items in REVIEW129.md. All reported computations are author-side;
independent verification remains pending. See REVISION129b.md for the exact
scope of finalization. The English PDF and mathematical contents are unchanged.

## Files and scope

- PROOF_en.md and GST_v2.129_EN.pdf contain the English paper. PROOF_ja.md is the Japanese proof source; no Japanese PDF is included.
- robust129.py and data/robust129.json give all-distance proof certificates, all 15 unions at distances 1 through 200, and integer-price counts for H=1 through 20.
- check_robust129.py uses the inherited class answers, direct local enumeration, finite price scans and membership cells. It does not import robust129.py. data/check_robust129.json describes its finite scope.
- mutation129.py runs an unchanged control and six single-entry mutations on temporary copies of the new coverage data. This is a limited check of detection, not exhaustive fault coverage.
- rank79.py compares direct sums and moments near K(79)=2857. ray79.mjs supplies the all-larger-count certificate. data/rank79.json, spans79.json and ray79.json hold the outputs.
- pool193.mjs, weights193.py and TIMING193.md supply the 193-arm profiles and all weights. expanded193.mjs directly expands the logical stream; decode193.py separately decodes it. The two data/*.json stream reports agree on all partition and total hashes. rotation129.py checks endpoint rotations, wraparound and duplicate-arc handling.
- verify129.py coordinates reproduction. generate129.py regenerates the numerical continuation in a separate working copy. The baseline107 tree and ten root-level observation modules provide inherited dependencies.
- INHERITED129.json and SOURCE_DIFF129.patch identify unchanged and specialized code. inherited/ preserves selected predecessor sources and reference evidence for reading, not standalone execution. The source archive is the revised v2128b distribution, SHA-256 2e9de44c57e3eb6dd82ef51e5705acc259dd0484f8a9ff7254aadc2e83f27248.
- document129.py checks matching displayed mathematics, numerical anchors, metadata and PDF bounds. paper/ contains PDF building support and metadata. ZENODO.txt and REFERENCES.txt contain the publication fields.
- CHECKS.txt, REVIEW129.md and checks/ state the executed scope and remaining review scope. SHA256SUMS.txt lists every other file.

## Reproduce in a clean extraction

Use Python 3.10 or later and Node.js 18 or later. Keep assertions enabled.
The document check additionally uses PyMuPDF. Run each command separately
from the extracted directory; redirect logs to a directory outside it.

```text
python -B -X utf8 verify129.py --manifest-only
python -B -X utf8 verify129.py --quick
python -B -X utf8 verify129.py
python -B -X utf8 document129.py
```

The default verification is full. Quick mode verifies the manifest,
source lineage, new coverage certificates, separate local checker,
all profile integers and weights, endpoint rotation and parity edges.
It compares the stored stream reports but does not recompute the large
Newton tables, boundary rows or complete timing streams. Full mode also
recomputes those. The inherited mathematical constructions remain
review dependencies even when all executable checks pass.

The numerical continuation was generated in 589.203 seconds in the recorded
environment, with largest child peak RSS 1,874,636,800 bytes. Runtime depends
on the machine. The new coverage calculation is much smaller.

For a distance-specific ratio, run:

```text
python -B -X utf8 robust129.py --distance 26
```

For a particular pool, supply a UTF-8 TSV with tail and head columns,
using leaf labels 0 through 192. Duplicate optional arcs count once.

```text
python -B -X utf8 weights193.py --pool pool.tsv --start 192
```

Regeneration overwrites data: use a separate working copy and run
robust129.py --write, check_robust129.py --write, then generate129.py.
PDF rebuilding uses Pandoc, XeLaTeX, DejaVu and Latin Modern Math:

```text
python -B -X utf8 paper/build_pdf.py --work-dir EXTERNAL_BUILD_DIRECTORY
```

If the host has XeLaTeX but lacks its format, the builder creates the
format from the installed xelatex.ini in that external build directory.
Rebuilt PDF bytes may differ because of metadata. Compare text, page
geometry, links and bookmarks with paper/compare_pdf.py BEFORE AFTER.

## Resource limit and final placement

The PC calculation limit is 27,500,000,000 bytes. Use the sequential
Python driver so child processes inherit its limit. The logical timing
stream is 56,438,278,366 bytes but is never stored as a complete file;
it is hashed incrementally. Keep any generated file exceeding 400 MB
on the PC only, without copying or uploading it to Google Drive.

Copy GST_v2.129_distribution.zip and the unchanged standalone English PDF to both …\V2\v2.129\ and G:\マイドライブ\AI\V2\v2.129\.
Read each destination back and compare size and SHA-256 against the agreed
files. The omitted local parent path is the existing project location,
not a literal ellipsis directory. The author performs the Zenodo upload.
No new PC placement or publication is claimed by this distribution.
