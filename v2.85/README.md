# Generative Structural Theory v2.85 — Final distribution

Koji Okino · SD Lab LLC · 2026-12-01 · DOI 10.5281/zenodo.24699796

The English paper is GST_v2.85_EN.pdf. PROOF_en.md and PROOF_ja.md contain the arguments in text. ZENODO.txt holds deposit metadata.

## Reproduce the counts and certificates

With standard Python 3 run `python scripts/verify_timing.py` from the extracted archive. It verifies the member SHA-256 manifest and decodes all 409 timing profiles, checks 10,815 labelled weights, their positive and zero bins, and the full-pool count. Run without the -O flag. Optionally add `--timing timing.tsv` to write the full expanded table to a new file. The expansion fits in 2.7 billion bytes and is intended for local storage only. It is unnecessary for the checks.

With Node.js 18 or newer run `node scripts/verify.mjs` from the extracted archive. It recomputes the reduced rational functions, proves denominator divisibility, checks the shifted coefficients, mixed partial forward differences and all small-span rows, reorders every width at 350 boundary and intermediate sizes, recomputes the compressed timing data, and tests the small physical graph and the 105-arm interior weights. It uses integer arithmetic and has no third-party dependencies. Neither script requires network access.

## Archive contents and timing format

- data/rankings.tsv records the 36 largest distinct widths at every odd size from 1,255 to 1,953. All widths were considered in each sort.
- data/gap_certificate.json gives the reduced numerator and denominator in ascending powers of y = m−976, plus the exact reduced values at m = 975 and 976. data/endpoint.json specifies P in ascending powers of m and L as a product of the listed linear factors [constant, slope]. data/summary.json records the proof counts, crossing sizes, pool totals and separate checks.
- data/arcs.tsv records tail, head, profile family, profile span and exact weight for start zero. Rotate a prescribed start b to zero by subtracting b modulo 105 from both endpoints. For an incident arc u→0 the profile span is 105−u, and for 0→v it is v. Otherwise it is |u−v|.
- data/timing_profiles.tsv stores exact values for all 1,378 bins of each profile using the affine removal differences from v2.42. Let H(i,j) denote a bin. Store H(1,j) for j=2,…,53, H(i,i+1) for i=2,…,52, H(2,j+1)−H(2,j) for j=3,…,52, and the difference of this increment at i=3 and i=2 for j=4,…,52 (prefix a zero at j=3). For arbitrary i≥2 the removal increment is the stored change plus (i−2) times the stored slope. Each field first divides by the common positive scale and then encodes consecutive differences in signed base 36. A single hyphen denotes an all-zero field. scripts/verify_timing.py implements the inverse. All reconstructed bins were compared to the original counts in their profiles.
- SHA256SUMS.txt covers every member except the manifest itself. The PDF delivered separately is byte-identical to the member in the archive.

## Scope of verification

The physical enumeration covers all 45 timing bins on five arms. A separate count recovers the weights for all 101 interior spans on 105 arms, representing 5,151 arcs, from the exact error formula. Published full-pool counts for sizes 5 through 15 (odd) and the ratio for 103 arms agree. A graph-state enumeration at 105 arms was not performed. The 22/22 observation concerns gap counts 13–34. The 35-gap threshold remains a forecast. The v2.84 forecast file records the 1,257-arm prediction. The creation time of the underlying PC record was not audited here.

© 2026 Koji Okino. CC BY 4.0.
