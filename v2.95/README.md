# GST v2.95

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24715546

## Reproduce the paper

Extract the ZIP to a new directory. With 64-bit Python 3.10 or later and Node.js 18 or later on PATH, run from the extracted directory:

```sh
python scripts/verify.py
```

The entry point checks SHA256SUMS.txt and runs the calculation stages in sequence. It uses Python’s standard library and Node.js built-in modules. Run Python with assertions enabled. On Windows the entry point applies a job memory limit of 27,500,000,000 bytes to the process tree. The verification hashes the expanded timing stream in blocks. The expanded TSV is 5,730,513,808 bytes and is not required on disk.

The paper is GST_v2.95_EN.pdf. PROOF_en.md and PROOF_ja.md give the proofs in English and Japanese. ZENODO.txt contains the deposit metadata. SHA256SUMS.txt covers all other archive members. All tab-separated data use UTF-8/ASCII and LF line endings. For the Zenodo deposit, extract GST_v2.95_EN.pdf from this ZIP and upload that file. Its SHA-256 is listed in SHA256SUMS.txt. The separately offered PDF is a reading copy. Delivery may add embedded provenance metadata to that copy, changing its byte count and SHA-256.

## Finite patterns

In a word, 0 denotes a 36-arm increment and 1 a 38-arm increment. Leading zeros are significant. The cut pair (c,d) represents the exact number c+dα. Each row in data/patterns6.tsv gives a word, its inclusive left endpoint, exclusive right endpoint and exact frequency. Read words as text when opening this file in a spreadsheet.

```sh
python scripts/patterns.py --length 6
```

This command accepts any positive length. Its running time and the text output grow with the length. By refining a rational bracket on the root, it decides the order of every cut; a change of order would force a nonzero multiple through the chosen length to cross an integer. At the left endpoint indexed by j, prefix floors use a constant plus the floor of an integer multiple of α. The default verifier checks h=1 through 12, including the total frequency of the upper window count, and verifies the seven six-increment words and percentages. The general proof is in the paper.

## Rank 45

scripts/rank45.py calls the exact binomial moments in scripts/exact_rows.py. data/rank_windows.tsv gives the two all-span comparisons and the reduced rational margin between the candidate and span two. scripts/ray45.mjs reconstructs the signed comparison rows for q=44 and m≥811, both quadrant interpolations through total degree 306, the remaining finite span rows, and the 44 adjacent comparisons. It asserts the necessary signs and endpoint conditions. The resulting integer summary must match data/ray45.json.

## Count a fixed pool

For 125 arms, label leaves 0 through 124. The optional directed arcs exclude loops and arcs u→u+1 modulo 125. Create a TSV with column names tail and head and one arc per row. A header alone specifies the empty pool. Duplicates contribute once. For a pool in pool.tsv and prescribed starting leaf 4, run:

```sh
python scripts/verify_timing.py --pool pool.tsv --start 4
```

The output is an integer. The empty-pool count is 3C and the singleton 4→6 contributes an additional C/7626, where C=124!/2^62. data/arcs.tsv lists every single-arc contribution at start zero; the decoder rotates a given start to zero. data/pools.json records C, the empty and full counts, the reduced full-pool ratio, and the sum by family.

## Timing checks

data/timing_profiles.tsv stores 489 profiles by family and span. The gcd field is the positive scale. Each comma-separated field stores signed base-36 first differences from zero in the scaled coordinates, with a dash denoting an all-zero field. The four fields encode the first row, the diagonal starting at introduction 2, the changes in removal time at introduction 2, and their slopes with respect to introduction time. scripts/verify_timing.py reconstructs each triangular grid and compares all labelled weights and family totals. With --digest, it also compares every one of the 955,017 decoded integers against the direct formula, profile by profile, before checking the expanded stream. The family tallies are in data/families.tsv.

The direct formulas and separate decoder serialize ASCII records in the order tail, head, introduction, removal, including one header and LF after each line. Each stream has 30,027,375 data rows. SHA-256 of the expanded stream:

```text
0976112cf1a0c0efc1283553f9643936851b9ed845afd5b1b65aa5d4f602305e
```

All 121 distinct interior-span weights have also been compared with a separate discrepancy formula. Direct state enumeration on five arms supplies 45 additional timing-bin checks. To replay the decoder and digest alone:

```sh
python scripts/verify_timing.py --digest
```

To write the expanded TSV, specify `--timing NEW_LOCAL_FILE.tsv` and use a new path on the PC’s local disk. Keep the expanded file on the PC only. Both distribution files are below 400 MB.

## Previous-version replay

The verifier regenerates the 123-arm arc and packed timing tables and checks their v2.94 digests. For an additional comparison of the actual bytes, use the data directory extracted from the previous distribution:

```sh
python scripts/verify.py --previous-data PATH_TO_V2.94_DATA
```

The reference 123-arm files contain 3,029,238 bytes (arcs.tsv) and 726,966 bytes (timing_profiles.tsv). Both regenerated byte sequences matched the archived v2.94 files.

## License

© 2026 Koji Okino. The paper, data and code are licensed under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The binomial-row and single-arc routines are adapted from previous GST distributions, most directly v2.94. See the references in the proofs and in ZENODO.txt.
