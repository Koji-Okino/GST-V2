# Generative Structural Theory v2.89 · Final

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
2 December 2026 · DOI 10.5281/zenodo.24707392

The English paper is `GST_v2.89_EN.pdf`. Its editable text is `PROOF_en.md` and the Japanese proof is `PROOF_ja.md`. The English title, description, keywords and references for deposit are in `ZENODO.txt`.

## Replay both results

Extract the ZIP. From its root run the following command with Python 3.9 or later and Node.js 18 or later on PATH. The programs use their standard libraries and run sequentially.

~~~sh
python scripts/verify.py
~~~

The uniform bound holds at every integer m ≥ 128 and every admissible offset. The fixed-rank theorem combines that certificate with the published fixed-offset expansion in GST v2.88. The assumption m ≥ 128 applies to the uniform inequality. The settling threshold in Theorem 1 may depend on r.

| File | Contents |
|---|---|
| `scripts/certificate.py` | Build the mixed differences at the two quadrant bases. Compare direct evaluation and the binomial-row recurrence on every small span. |
| `data/uniform_certificate.json` | All 1,984 mixed coefficients and summaries of the 244 translated rows. For each sign the array is indexed first by the order in h, then by the order in a. |
| `scripts/check_error.py` | Cross-check 5,823 exact errors using a binomial-moment generating function and compare the clearing factor with the sign polynomials. |
| `scripts/timing.mjs`, `scripts/pools.mjs` | Generate the timing profiles and arc weights from the published timing formulas. Check five-arm state sequences, 109 interior-span identities and the preceding 111-arm tables. |
| `data/arcs.tsv` | All 12,543 optional labelled arcs, family and span keys, and exact weights at start zero. |
| `data/timing_profiles.tsv` | All 441 family/span profiles. For each profile the first row, diagonal and removal-time increments with their slopes reconstruct its 1,596 bins. |
| `data/pools.json`, `data/timing_checks.json` | Family totals, normalization, exact full and empty counts, reduced full-pool ratio and the five-arm and interior-span checks. |
| `scripts/verify_timing.py`, `data/expanded.json` | Decode and sum all weights, evaluate a chosen pool, and stream the canonical labelled timing TSV into SHA-256. |
| `SHA256SUMS.txt` | SHA-256 of every archive member except the manifest. |

With `--write`, either `certificate.py` or `pools.mjs` regenerates its own data files in an extracted working copy. Without this option the programs compare their results with the supplied files. In the timing profile encoding, signed base-36 vectors are delta-coded after division by the profile gcd. A hyphen represents an all-zero vector. Increments at removal time j in rows i ≥ 2 are the stored increment for i = 2 plus (i − 2) times its slope. Each step in the encoder is checked against the original exact count.

## Replay the cross-version byte comparisons

Run this command from the extracted v2.89 distribution, supplying the local path to the original v2.88 distribution ZIP:

~~~sh
python scripts/replay_release.py "path/to/GST_v2.88_distribution.zip"
~~~

The script verifies the previous ZIP digest, reads its two reference TSVs, and starts with an empty output data directory. It regenerates five v2.89 data files and compares their bytes with the release. It also compares the two newly computed 111-arm TSVs directly with the reference files. The author-side run output is in `REPLAY.txt`. The canonical expanded 113-arm stream is verified separately by `scripts/verify.py`.

## Count a chosen pool

Use a tab-separated UTF-8 file with column names `tail` and `head` and optional arcs between leaves 0 through 112. A header alone selects the empty pool. Repeated pairs name the same arc. To count from starting leaf 7, run

~~~sh
python scripts/verify_timing.py --pool pool.tsv --start 7
~~~

For a pool with the single row 7 → 9, the output is 18649 C / 6216, where C = 112! / 2^56. The shortest distance is 57.

## Expanded timing table

The canonical table uses ASCII, tab separators, LF line endings and a final LF. Its row order is increasing tail, head, introduction move and removal move. There are 20,018,628 data rows plus one header, 3,361,073,280 bytes in total. The full replay hashes the stream in memory. To save the expansion, use a new path on the local PC:

~~~sh
python scripts/verify_timing.py --timing timing.tsv
~~~

Keep the expanded file on the PC. The compact ZIP and standalone English PDF are the two files for version placement after confirmation. The PC computation limit is 27,500,000,000 bytes.

## Provenance

The error rows, fixed-offset expansion, generating-function check and timing kernel build on GST v2.88 (DOI 10.5281/zenodo.24707377). The source distribution `GST_v2.88_distribution.zip` has SHA-256 `0cbb86075b6296a8db7ac2ccec6168929c3ad88875f6403742f36d50034937f7`. The bundled regression checks compare digests for both 111-arm tables. Supplying the preceding distribution to the cross-version replay additionally checks byte equality with both original TSV files. References [3] and [4] of the paper give the general distance, empty-pool multiplicity and additive count; [5–9] give the timing formulas used for the 113-arm evaluation.

© 2026 Koji Okino · CC BY 4.0.
