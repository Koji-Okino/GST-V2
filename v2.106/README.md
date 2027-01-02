# Generative Structural Theory v2.106

Koji Okino · SD Lab LLC · 5 December 2026 · DOI 10.5281/zenodo.24784807  
ORCID 0009-0003-9273-9813 · CC BY 4.0

## Final distribution

This edition differs from GST_v2.106_precheck01.zip only in README.md and SHA256SUMS.txt. The other 36 members are byte-identical, including the English PDF, both proof texts, the TeX sources, the data, all scripts, the original computation transcript and the deposit fields. The 2,932,892-byte review ZIP was read back and compared byte for byte. Its SHA-256 is

    7ac1646b7cc0c4582a33e76090f24b97876f99790e4f9c5ff4172a7a38a659d5

For the deposit extract GST_v2.106_EN.pdf from this archive. The paper has 12 pages, 118,430 bytes and no embedded files. Its SHA-256 is

    8f017a4156d81a4ba44e58ea88f9784c38b65700b85bde5f4cab2afcbad2798d

The 160,122-byte viewing copy checked for this release has one embedded Content Credentials file. The twelve page sizes, text, link targets, metadata and page renderings at 75 dpi agree with the paper in the archive. Use the size and digest above for the archive member only.

PROOF_en.md and PROOF_ja.md give the proofs in English and Japanese. ZENODO.txt contains the deposit fields. The author handles publication.

## Review record

The reported v2106b comparison on the author's PC recorded 81 passes, zero failures and six open items across 87 checks. All 15 perturbation groups containing scored checks detected a change. All eight input controls changed the outcome. This describes a comparison program, separate from the distribution replay. The corrected comparison included 244 plot points. The 241 grid positions are floor-rounded and augmented by the first crossing, the maximizing position and 2q−1. All three added positions are distinct from the grid and from one another. The two positions 2q−1 and 2q coincide at the seven-decimal plot precision, so there are 244 integer samples and 243 distinct displayed coordinate pairs. The underlying paper and figure did not need correction.

The six open items concerned proofs, replay, the last peak, two checks involving reference [3], and read-back. Their original statuses remain as reported. The following follow-up work was performed on the preparing side. There has been no independent mathematical review.

- The full launcher ran from a fresh extraction of the read-back precheck ZIP on Linux, including 37 member checks and direct comparison with both v2.105 tables. The separate input check also reproduced the proposal comparisons. REPLAY.txt preserves the original run.
- The proof review covered the endpoints and ties in Theorem 1, the discretization and remainder in Theorem 2, the degree bounds and strict signs in Theorem 3, and the deletion budget and disjoint counting classes in Theorem 4. Earlier results cited for the counting laws are inputs to the review.
- A separate arithmetic calculation divided each qualifying block at every exceptional residue. It summed successive affine segments and compared neighboring ratios by cross multiplication. Both peak bounds were satisfied on all 81 full blocks. All 244 pairs of rounded plot coordinates agreed with the underlying sums.
- The printed first two pages of reference [3] give inequality (1) and the theorem for algebraic irrationals. The bibliographic record gives Mathematika 2(1), 1–20 (1955), <https://doi.org/10.1112/S0025579300000644>. The polynomial f is monic and its positive zero is strictly between 36 and 37, so that zero and the slope are irrational. Using exponent 2 + ε/2 in Roth's theorem gives the eventual strict lower bound with exponent 2 + ε used in §3. The convergent upper bound then gives Q/q < q^ε. This leaves boundedness of the partial quotients undecided.

## The final peak and the search limit

The last row of data/interval_extrema.tsv is block 223, with a = 10. It is the 81st block with q > 1 and a ≥ 3. The preceding 80 such blocks end below the search limit. In this last block, 2q − 1 < 10^100 < Q − 1. Theorem 1 places every maximizer before the cutoff. The full and clipped searches therefore have the same unique maximum, approximately 3.345313322672507 at H/q approximately 1.887715477756906. This is a block maximum. The maximum over the entire search starting at 1,000 is 36.564042145870 to twelve decimal places.

For q = 1, the four initial normalized values are 5, 11/4, 2 and 23/16. This case is evaluated directly. The q > 1 condition in the tail argument marks the scope of the general formula.

The full-block check in scripts/check.py uses Q − 1 as its right endpoint. At the last maximum, the margins above the lower height bound and below the upper height bound are approximately 2.07218 × 10^−99 and 7.00124 × 10^−99. The position inequality has slack approximately 3.70903 × 10^−98. The signs were determined with rational arithmetic. The following optional check uses the last stored position and numerator. Run it in the archive root with Python.

~~~python
import csv
from fractions import Fraction as F
with open("data/interval_extrema.tsv", encoding="ascii", newline="") as f:
    r = list(csv.DictReader(f, delimiter="\t"))[-1]
q, Q, T, H, A = (int(r[k]) for k in ("q", "Q", "A_before_q", "max_H", "A_at_first_max"))
assert 2*q - 1 < 10**100 < Q - 1 and q <= H <= 2*q - 1
x, b, M = F(Q, q), F(T, q*q), F(A, H*H)
c = x + F(1, 2) - b
y, peak = 2*c/x, F(1, 2) + x*x/(4*c)
margins = M-peak+x/(q*q), peak+(x+1)/q-M, F(48, q)-(F(H, q)-y)**2
assert min(margins) > 0
print([float(z) for z in margins])
~~~

## Search scope

The main result bounds the two candidate sets separately. At most four candidates per extreme suffice in a single block. In the search from 1,000 through 10^100, the two totals are 512 and 768, with a union of 1,121. The peak law is conditional. Boundedness of the slope's partial quotients remains open.

## Reproduce

Extract the entire archive. In the extracted directory run these commands with a 64-bit Python 3.10+ interpreter and Node.js 18+ on PATH. The programs use their standard libraries. Keep Python assertions enabled. The first command runs all checks. The second selects the short document and hash checks.

    python -B scripts/verify.py
    python -B scripts/verify.py --documents-only

The Windows launcher sets a Job Object memory limit of 27,500,000,000 bytes for its process tree, and stops if that fails. Run a single launcher at a time. The archived calculations used Python 3.12.16 and Node.js 24.22.3 on Linux. A Windows run has not been verified. The full replay takes several minutes and hashes the two expanded streams without writing either one to disk.

For a direct byte comparison with the preceding release, point the launcher at the extracted v2.105 data directory. Without this option the reconstructed files are still checked against their two archived digests. The proposal and previous ZIPs are optional inputs to a separate provenance check. Supply the original files under their actual local names.

    python -B scripts/verify.py --previous-data ../v2.105/data
    python -B scripts/check_inputs.py ../GST_v2.106_proposal.zip ../GST_v2.105_distribution.zip

REPLAY.txt records the sequential calculation run, the input comparison and the document check. The previous-data path is abbreviated. The initial manifest used during calculation covered 26 inputs. The ray report was compared separately. The final SHA256SUMS.txt covers every distributed member except itself. Leave archived outputs unchanged when verifying. The developer option --write on individual generators is for rebuilding in a working copy.

## Queries

    python -B scripts/extrema.py 1000 18702832007847
    python -B scripts/extrema.py 1000 18702832007848
    python -B scripts/verify_timing.py --pool mypool.tsv --start 3

The first two commands bracket the first strict improvement. Supply two integers 1 <= L <= R <= 10^100. The result includes all ties and exact H, A pairs. Decimal ratios are for display. For a pool, use a UTF-8 tab-separated file with columns tail and head. Labels are 0 through 146. Loops and rim arcs are excluded. Duplicate rows denote one arc. A header alone gives the empty pool. Rotation is applied by the program.

The optional --timing output.tsv switch of verify_timing.py creates a new 13,474,608,791-byte local TSV. It is unnecessary for verification. Keep this file on local PC storage only, outside synchronized folders. The distribution contains compact data only.

## Evidence and limits

- data/ranges.json contains the 256-place root bracket, partial quotients, denominators and six exact interval reports. In data/interval_extrema.tsv the initial block uses p=1 as a placeholder. Its four values are handled directly. The last block is clipped at 10^100. The peak-bound test also uses its full mathematical interval.
- data/blocks105.tsv supplies the 23 previous block comparisons. The check program uses all residue exceptions and a discrete search to recheck the six ranges and the full range before the record. data/checks.json records exact crossing products, counts and test scope.
- data/rank_windows.tsv includes all six rational boundary margins. scripts/ray56.mjs regenerates the sign certificate summarized in data/ray56.json. Signs are ordered plus, minus. The fixed offset is 55 and the ray starts at m=1011. The nonnegative mixed differences total 279,004. Of 4,788 small signed rows, 949 required translation.
- data/arcs.tsv and data/timing_profiles.tsv give the weights and timing encoding. data/families.tsv, pools.json, timing_checks.json and expanded.json record totals, scope and the canonical digest. Each difference array resets to zero, uses signed base-36 increments and is multiplied by the common gcd. A dash denotes a zero array. Expansion order is tail, head, introduction, removal, all increasing, with ASCII decimal fields, tabs and LF including the last line.
- The translated formulas and scripts build on the author's v2.37, v2.88, v2.90 and v2.103–105 releases. The present version adds the extremum and first-crossing calculations, rank 56 and the 147-arm tables. The checks compare implementations using common mathematical inputs. They are author-side reproducibility checks. No independent review is claimed.

## Paper source

Run XeLaTeX twice on paper.tex from source/ with the TeX packages named in its preamble, P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. The P052 path in the preamble is the Debian URW Base 35 location. Adjust it on another system. scripts/figure.py checks the plotted coordinates against the exact sums. TeX is optional for calculation replay. The published numerical comparisons do not use the plotted samples.

© 2026 Koji Okino. Creative Commons Attribution 4.0 International. https://creativecommons.org/licenses/by/4.0/
