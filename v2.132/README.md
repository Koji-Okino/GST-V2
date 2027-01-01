# Generative Structural Theory v2.132

**Final distribution v2132b** · Koji Okino · SD Lab LLC · 2026-12-09  
DOI 10.5281/zenodo.24938398 · CC BY 4.0

## Main result

Choose the distribution before either the coverage target or distance is known.
Both parameters are independent of the realized draw. The benchmark knows the
target alone. Its success probability is the best worst-case probability over
unknown distances. Equality at the target counts as success.

| Price settings | Sharp factor | Benchmark levels | Guaranteed probabilities |
|---|---|---|---|
| 1 | 2/3 | 1, 1/2 | 2/3, 1/3 |
| 2 | 6/11 | 1, 1/2, 1/3 | 6/11, 3/11, 2/11 |
| 3 | 2/3 | 1, 1/2 | 2/3, 1/3 |
| 4 | 1 | 1 | 1 |

The displayed guarantees are worst-case values over distance. At two
settings and target 7/8, success is one at distance 1 and 6/11 at distance 6.

The benchmark thresholds are 35/54 for one, 7/8 and 35/36 for two,
and 2464793/2512451 for three settings. Each interval includes the upper
endpoint. Enlarging a positive-price optimum family to a full maximal family
does not decrease coverage or success. This inherited reduction is used in
both directions, together with the binary representatives and the benchmark
of v2.131. For the first triple the ratio is one through distance 12. At
13 the larger B count changes from b0 to b1, so only then is Q needed.

The laws attaining all four factors simultaneously form a triangle on the
seven admissible permutations of four full families. The three vertices are
exactly the laws supported on five orders. Open edges use six orders and the
interior uses seven. With two settings alone the diagonal mass 2/11 splits
freely. For a nested law the pair 00+11 receives at most 2/33, and 01+10
receives at least 4/33. The classification concerns full families. Numerical
prices and proper subfamilies are outside the order classification.

## Reading the package

- GST_v2.132_EN.pdf is the nine-page paper. PROOF_en.md is its source.
  PROOF_ja.md is the only Japanese proof. No Japanese PDF is included.
- Sections 1–6 cover the new problem. Section 7 gives K(82)=2,967.
  Section 8 gives shortest length 100 and counts for every fixed pool on
  199 arms. Section 9 states the verification scope and references.
- ZENODO.txt and REFERENCES.txt contain the submission fields. REVIEW132.md
  records the reported review and its five open items. CHECKS.txt
  separates executed calculations from inherited arguments.
- targetblind132.py writes data/targetblind132.json, including all 15 union
  counts per distance and the 32 endpoint probabilities per distance. Rational
  numbers are numerator-denominator pairs. Success rows correspond to V0,
  Vt, Vu and their barycentre in that order. Within a row the eight entries
  follow the endpoint table in Section 3, ordered by stage and then target.
  The always_positive_orders field uses zero-based indices.
- check_targetblind132.py uses a separate membership-cell computation and
  determinants. mutation132.py tries 16 selected alterations. The finite
  experiment supplements the degree-bounded certificates at 13 and 26.
- RANK82.md gives the signed error and recurrence. rank82.py and ray82.mjs
  give boundary and all-larger-count calculations. TIMING199.md describes
  the arc weights. pool199.mjs, weights199.py, expanded199.mjs, decode199.py
  and rotation132.py cover timing, streaming and relabelling.
- INHERITED132.json and SOURCE_DIFF132.patch identify unchanged sources
  and specializations. Paths starting with prev/ and init/ in the patch
  denote the extracted predecessor and study archives. The three earlier
  English proofs in inherited/ are historical evidence only. The original
  initial study is identified by digest and is not a second current proof.
- SHA256SUMS.txt covers every other member. Keep new logs outside the tree.

## Reproduction

Use Python 3.10 or later, Node.js 18 or later and enabled assertions. Run
from a fresh extraction. Only document132.py additionally needs PyMuPDF.

    python -B -X utf8 verify132.py --manifest-only
    python -B -X utf8 verify132.py --quick
    python -B -X utf8 verify132.py
    python -B -X utf8 document132.py
    python -B -X utf8 check_finalization132b.py

The last command reruns the unmodified initial checker and compares both
logs. It also checks all endpoint minima and the new examples. Pass
--reviewed-zip PATH_TO_V2132A to compare the reviewed archive as well.
The optional archive should be outside this extraction.

Full mode is the default. Quick mode checks the manifest, lineage, numerical
reports, both lottery calculations, negative controls, profile weights, all
rotations and parity edges. It compares stored stream reports. Full mode
also recomputes the direct rank sums, pool, large sign tables and both
complete streams. The large calculations can take several minutes.

For a fixed pool supply a tab-separated file with tail and head columns
and integer labels from 0 through 198. Repeated arcs count once. Loops,
rim arcs and invalid labels are rejected.

    python -B -X utf8 weights199.py --pool pool.tsv --start 198

To regenerate numerical files in a separate working copy, use these commands.
Data regeneration may change log bytes, so preserve the original extraction.

    python -B -X utf8 targetblind132.py --write
    python -B -X utf8 check_targetblind132.py --write
    python -B -X utf8 mutation132.py --write
    python -B -X utf8 generate132.py

The PDF builder uses XeLaTeX with Latin Modern fonts and the packages
listed in paper/build_pdf.py. In a working copy run
python -B paper/build_pdf.py --work-dir EXTERNAL_BUILD_DIRECTORY.
Rebuilt PDF bytes may differ with software, font versions and timestamps.
All formulas are typeset as text. The distribution PDF is the reference.

## Resources and status

The PC calculation ceiling is 27,500,000,000 bytes. Run the sequential driver.
It applies a Windows Job Object limit or a Linux address-space limit.
The 66,324,047,255-byte logical stream is never stored whole. All supplied
files are below 400 MB. Anything above 400 MB stays on the PC.

The supplied author-side review of v2132a reported 62 PASS, 0 FAIL and
5 OPEN in 67 items. The five review items remain open. The final distribution
keeps the numerical evidence, mathematical statements and submission fields.
REVISION132b.json records the reviewed member hashes and the changed files.
Independent verification remains pending. No device placement or publication
is claimed here.
