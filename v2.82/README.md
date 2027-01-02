# Generative Structural Theory v2.82

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24699765

The five-page English paper is **GST_v2.82_EN.pdf**. PROOF_en.md and PROOF_ja.md give the English and Japanese proofs. ZENODO_METADATA.txt gives the title, description, keywords, references and creator details for the deposit.

The PDF inside this ZIP has 128,561 bytes and SHA-256 a40d7020436023186f99310527c73d02f9751c0390b58e858fe9cbbb30b188cc. Extract that PDF to obtain the exact standalone deposit copy.

## Reproduce a shortest-chain count

Number leaves from 0 to 98 in cyclic order. A pool is a set of optional directed arcs. The following commands give exact integers for the empty pool, the full pool and a two-arc example with specified starting leaf 7.

~~~sh
python src/pool.py 99 0
python src/pool.py 99 0 full
python src/pool.py 99 7 5,9 10,3
~~~

For the last example the two indices in weights.tsv are (97,2) and (3,95), after rotation modulo 99. Add these weights to 3 times 98!/2^49. Named families in the command line use labels relative to the start. The distance is 50 for each choice.

## Tables

| File under data/ | Data rows | Contents |
|---|---:|---|
| rankings.tsv | 887 | First 33 ranks on every odd star from 5 to 1,777. A dash marks an unavailable rank. Comparisons include the next width at the cutoff when present. |
| boundaries.tsv | 4 | Exact signed margins at the two rank and two gap boundaries. |
| gap_orders.tsv | 315 | Order of the 31 gaps at every odd size from 1,149 through 1,777. |
| spans99.tsv | 95 | Width, scale, exact error Z, approximation A and discrepancy E for the 99-arm star. |
| quadrants.tsv | 892 | Summaries for the four 223-by-223 grids. Each row is indexed by the order in h and lists a digest across orders in a. |
| translated_rows.tsv | 3,748 | Two translated Newton rows for each s from 4 through 1,877. |
| span_two.tsv | 162 | Ordinary coefficients after setting m=574+y in the reduced K+E(m,2) and K−E(m,2) fractions. |
| shifted_gap.tsv | 86 | Ordinary coefficients of the reduced last-gap difference at m=888+y. |
| spacings.tsv | 8,806 | Newton coefficients for 60 endpoint-gap comparisons and higher differences. |
| weights.tsv | 9,603 | All optional arcs with family and integer weight for starting leaf zero. |
| timing.tsv | 11,763,675 | All arc and introduction–removal bins, including zero counts. |
| pools.tsv | 6 | Exact counts for the empty, interior, one-boundary, forward, backward and full pools. |

Data tables use ASCII, tabs and LF, with a header. Certificate row digests use SHA-256 on the coefficient sequence. Each nonnegative integer is written as a four-byte unsigned big-endian byte length followed by the minimal unsigned big-endian representation. Zero has length zero.

## Reproduce and check

Use Python 3.10 or later, with assertions enabled, and SymPy for the symbolic computations. From the extracted package root, run the following commands. Use an empty sibling directory for regenerated data.

~~~sh
python src/verify_manifest.py
python src/reproduce.py ../rebuild_v282
python src/endpoint.py
python src/audit_certificates.py
python src/audit_clearing.py
python src/audit_clearing.py --endpoint-linear
python src/check_tables.py
python src/audit_ranks.py
~~~

reproduce.py generates all 12 tables and checks their SHA-256 against the delivery. verification/regeneration.txt records the matched digests. audit_clearing.py compares the cleared rows with direct rational evaluations at 84 sign/size/span combinations. Its endpoint-linear option regenerates the 381 rows in verification/endpoint_linear.tsv, checks their full-row digests and evaluates both sides of the first-difference identity.

check_tables.py reads all timing bins, checks all 9,603 arc sums and six pool totals, tests rotation at all 99 starts, and reconstructs the stored gap orders and four boundary margins from the endpoint polynomials. audit_ranks.py uses first-cut weights at all 5,832 spans of the four boundary stars. To cross-check the 286 shared sizes, append --prior-rankings PATH to that last command with the v2.81 data/rankings.tsv path. The reference hashes are in verification/predecessor.txt.

The packed multiplication in the translated-row calculation uses exact integer arithmetic. Python provides the default multiplication. For faster regeneration, compile src/packed_mul.cpp with C++17 and GMP and set GST_PACKED_MUL to the absolute path of the resulting executable. Either path produces the same integer convolution.

The author-side check of the second review package passed all 143 items. The perturbation tests detected changes in all 21 test families. A separate comparison of the 381 endpoint rows passed all six checks and detected all six perturbations.

## Graph-state enumeration and paper

The graph-state audit uses GCC or Clang with C++17, unsigned 128-bit integers and GMP. Pass the path to the resulting executable on your operating system.

~~~sh
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check282
python src/graph_audit.py ../state_check282
~~~

The audit covers 36,547 distinct bins on 99 arms and all 2,370 bins on 5, 7, 9 and 11 arms. Separately, the paired-slot calculation checks all 4,753 backward-arc profiles. The graph audit and generator outputs are recorded under verification/.

Matplotlib generates the two-panel figure from exact rational values. To rebuild the paper, create a build directory, then run the following from the package root. Font or graphics versions can change the resulting PDF bytes.

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -output-directory=../paper_build -jobname=GST_v2.82_EN src/paper.tex
xelatex -output-directory=../paper_build -jobname=GST_v2.82_EN src/paper.tex
~~~

## PC and release copies

The twelve delivered data tables total 1,708,480,917 bytes. An additional regenerated copy brings the two data sets to 3,416,961,834 bytes. The PC computation limit is 27,500,000,000 bytes. Extract and rebuild in an unsynced PC directory. The extracted timing.tsv alone occupies 1,702,878,184 bytes and stays on the PC. After checking the release hashes, copy the release ZIP and its extracted English PDF to the PC version folder (.../V2/v2.82/) and to G:/マイドライブ/AI/V2/v2.82/. Only files up to 400,000,000 bytes are eligible for the Drive copy.

© 2026 Koji Okino. CC BY 4.0. Sources adapted from earlier GST distributions by Koji Okino.
