# Generative Structural Theory v2.86 — Final distribution

Koji Okino · SD Lab LLC · 1 December 2026 · DOI 10.5281/zenodo.24702820

GST_v2.86_EN.pdf is the English paper. PROOF_en.md and PROOF_ja.md give the proof in English and Japanese. ZENODO.txt contains the deposit metadata.

## Reproducing the results

From the extracted directory run the following commands. Python 3.8+ and Node.js 18+ are sufficient. The scripts use their standard libraries and run offline. Use ordinary Python with assertions enabled.

1. `python scripts/verify_timing.py` verifies the member hashes, restores all 417 timing profiles and checks all 11,235 labelled weights, the counts of zero and positive bins, and the full-pool count.
2. `python scripts/rankings.py` sorts all spans at 361 sizes using a generating function. It also recovers every signed fraction in the last-gap table, independently of the fixed-offset interpolation.
3. `node scripts/verify.mjs` imports the exact-arithmetic routines from `scripts/exact.mjs` and recomputes the endpoint and both rank quadrants, the finite sign rows, the gap reductions and the higher differences. It checks the finite forecasts, four full rankings, every timing profile and independent interior-weight and small-graph checks.

The standard verification uses the compressed timing tables. To obtain an expanded local TSV, supply a new path with `python scripts/verify_timing.py --timing timing.tsv`. The writer streams the rows and refuses to replace an existing file. This optional expanded file is intended for local PC storage.

## Counting a specific fixed pool

Number leaves 0 to 106 in the direction of the rim. Prepare a tab-separated file with header `tail` and `head`, and one labelled optional arc per line. The program treats the rows as a set. Represent the empty pool by the header alone. For start 7, run

```
python scripts/verify_timing.py --pool pool.tsv --start 7
```

For example, a pool with the single row 7, 9 (tab-separated) and starting leaf 7 has 16696 C / 5565 chains, where C = 106! / 2^53. A shortest chain has 54 moves for every pool.

## Checking the PDF and the numerical records

The English PDF is the six-page typeset original. Its document information includes the eight keywords in ZENODO.txt. Page 1 links the paper DOI. Page 6 links all six reference DOIs. In the page layout for reference [1], the complete DOI appears on the line after “Zenodo. DOI”. Rendering all six pages gives the same page images as verification package 02. The final PDF contains zero embedded files.

The archive has 24 members. SHA256SUMS.txt lists the 23 other members. Compared with verification package 02, the numerical record in data/summary.json changes only its stage to final. Every other data member, both proof texts, the deposit metadata and all four script files match that package byte for byte. To check the full contents of long README lines in a text viewer, enable soft wrapping.

## Numerical records

- data/summary.json collects the thresholds, proof counts, crossing sizes and pool totals.
- data/rankings.tsv records the top 37 spans in decreasing absolute error for 1,291 through 2,011 arms. The precursor archive GST_v2.85_distribution.zip had SHA-256 c860cb4102d8e224425d118ad4388690f9bcffbd10ce38d997f0117d32bfd8c1. Its data/rankings.tsv had SHA-256 e7e7460ceb30fb7978ce7c0bd52873bb46ec11fd249d6e40ba8ef4c2d6f9aa2b. The top 36 entries coincide on all 332 common rows.
- data/endpoint.json stores P in ascending powers of m and the linear factors of L as [constant, slope]. data/quad1.json, data/quad2.json and data/small.json record the counts defining the binomial certificate. The quadrant entries are in plus, minus order.
- data/last_gap.tsv contains the reduced signed fractions for g35 − g34 from 1,293 through 2,013 arms. data/gap_certificate.json stores the numerator and denominator coefficients in ascending powers of y = m − 1005 and the three probe fractions.
- data/higher.json lists the 34 comparisons with preceding gaps, the last gap itself and 33 right-edge signed differences. Each entry records the translation base, number of nonzero Newton coefficients, and last coefficient. data/forecast_check.tsv lists the gap thresholds and predictions on the stated interval.
- data/pools.json gives the exact empty and full counts, family totals, and full-pool ratio. data/timing_checks.json summarizes the separate five-arm state enumeration and the 107-arm interior-weight comparison.
- data/arcs.tsv maps labelled arcs at start zero to their weights and timing profiles. Incident arcs 0→v use span v, and u→0 uses 107−u. All other profiles use |u−v|.
- data/timing_profiles.tsv stores each profile H(i,j) for 1 ≤ i < j ≤ 54 using its first row, the diagonal H(i,i+1) for i≥2, the increments H(2,j+1)−H(2,j), and the slope of each increment in i (zero prefix at j=3). Divide by a common positive integer, difference-code each field, and store it in signed base 36. A single hyphen denotes an all-zero field. The encoder compares the reconstructed bins against direct timing-formula evaluation for every profile.
- SHA256SUMS.txt covers all members except itself. The English PDF in the archive is byte-identical to the standalone copy. Its SHA-256 is a49b488ccf563ef8c3f31ea386fc21d862a43293b0b40f186a457370cd439f99.

The 107-arm counts use the odd-arm timing theorems. Direct state enumeration covers the 45 bins at five arms. The historical score 23/23 applies to gap counts 13 through 35.

© 2026 Koji Okino. CC BY 4.0.
