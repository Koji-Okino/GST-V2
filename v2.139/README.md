# Generative Structural Theory v2.139

## Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 9, 2026 · DOI 10.5281/zenodo.24975370 · CC BY 4.0

The English paper is GST_v2.139_EN.pdf, with text in PROOF_en.md. The Japanese proof is PROOF_ja.md. The supplements RANK89.md and TIMING213.md specify the two star calculations. ZENODO.txt contains the deposit metadata. SOURCE139.json records provenance. The calculations are author-side. Independent external verification remains open.

## Questions and results

A path changes one ticket at a time while remaining optimal. Ticket copies of one order are indistinguishable. The peak is the largest size reached. For a start of size N, the spares actually used equal peak minus N. A specified ceiling is absolute and stays fixed for the entire path.

Every unrestricted shortest path uses at most four spares. The possible sets of attained spare counts for one start are exactly the five singletons from 0 to 4 and {0,1}, {0,2}, {1,2}, {0,1,3}, {1,2,4}. For example, one 18-ticket start has 128 shortest paths of length 22, half with peak 18 and half with peak 20. None has peak 19. Among movable allocations pooled over increasing sizes, the fraction with a gap tends to 9/1228.

Let e(M) count positive integers up to M in residues 2, 8, 14, 17, 26 and 32 modulo 33. For any fixed complete size history of a shortest path with maximum M, the number of paths with that history is divisible by 2^e(M). The result holds for shortest paths under a fixed ceiling too. At size N the minimum and greatest common divisor of the positive total counts both equal 2^e(N). At 33k tickets, the removal-only counts are coefficients of [64(L+W)(3L+W+2P)]^k. The exponents of P, L and W are the ACBD, ACDB and ADCB multiplicities.

## Reproduction

Use Python 3.10+ with assertions enabled and Node.js 20+ in a clean extraction. The numerical stages need only standard libraries. Run the first command for full verification. The other two modes are alternatives.

    python -B -X utf8 verify139.py
    python -B -X utf8 verify139.py --quick
    python -B -X utf8 verify139.py --manifest-only

The driver runs sequentially under the 27,500,000,000-byte calculation limit on Linux and Windows. The quick mode checks stored evidence for the rank grids and two full streams, recomputing the smaller tests. Use the current driver. Inherited files keep earlier entry points. For an optional PDF rebuild, use Pandoc 3 with pdfLaTeX and the standard LaTeX extra and recommended fonts packages. Run `python paper/build.py` only in a working copy. It replaces the English PDF and a different toolchain can change its hash. The Linux capture helper, --write and --skip-manifest are for working copies only.

For a count, a path of a specified one-based rank at exact spare use two, and a capped optimum, use POSIX quoting as follows.

    python -B query139.py '{"ABCD":5,"ACBD":1,"CABD":2,"CADB":6,"CBAD":4}'
    python -B query139.py '{"ABCD":5,"ACBD":1,"CABD":2,"CADB":6,"CBAD":4}' --peak 2 --rank 64
    python -B query139.py '{"ABCD":4,"ADCB":1,"CABD":2,"CADB":4,"CBAD":2}' --ceiling 13 --rank 1

The --peak filter uses spares above the starting size. The --ceiling argument uses total tickets. Unranking orders removals before additions and orders the four-letter words lexicographically within each sign. It builds only the shortest-path graph reachable from the queried start. Memory and time grow with that graph. The driver tests small instances. weights213.py --pool pool.tsv --start 0 accepts a tab-separated file with tail and head columns.

## Evidence

- The predecessor's core reduction and distance rows are in inherited/PROOF138_en.md and data/*138.*. SOURCE139.json identifies all byte-identical inherited inputs and the sources of the adaptations.
- peaks139.py records exact-peak supports as bit masks with bit j indicating j spares. In JSON support keys such as "013" list the attained spare values, including zero. The path vector in examples139.json starts at zero, with internal zeros retained. A positive isolated state has no row in peaks139.csv. The empty state has mask 1.
- local139.py rebuilds the raw bases, checks the set recursion with no bit truncation, and tests all individual labels. census139.py gives per-residue and block counts. A triple [c,b,a] in census139.json represents (c+b*m+a*m*m)/2. Use r in 1 through 33, per_residue[r-1] and the actual counts in actual_exceptions, overriding just the listed fields.
- cuts139.py checks the 18 segment multisets, the final visit to 33m+26 and sharpness witnesses. A segment is read backwards from its lower endpoint. The last_26 rows count distinct reachable states after each run of removals and the distinct upward successors. shapes139.py checks the exact peak and complete size-history divisibility and the coefficient identity.
- bfs139.py builds the graph directly from the 24 raw columns. Its comparison digest orders rows by ceiling, size and zero-based global index in size then lexicographic order, including zero in the indexing. The comma-separated ASCII fields are ceiling, size, index, distance (-1 for failure) and count, with LF. In shapes139.json the digest rows contain ceiling, 24 multiplicities, length, size-history bits and count, in that order and sorted by ceiling, size, allocation and bit integer. Bits describe the reversed path from zero, with 1 for addition and the first move most significant. In graph139.json the digest is over positive movable starts ordered by size and lexicographic multiplicities, with size, 24 multiplicities, distance and all peak counts through the last positive entry.
- RANK89.md gives the exact error convention, denominator and degree arguments. TIMING213.md gives the five timing formulas. The two stream files record total size and hash plus 24 contiguous parts. The first 23 cover nine tails each, the last covers 207 through 212. The first part includes the header. All integers are exact.


## Additional checks in this revision

- histories139.py derives the shortest addition-position lists for the 18-, 33-, 34- and 35-ticket examples from the seven prefix tests without distance or support tables. Each list in data/histories139.json has one-based addition positions. All other operations are removals.
- joint139.py verifies the thirteen joint populations in blocks 0 through 14. It also checks the first radius-five reduction, from 686 to 653 tickets, on all 946 centers. The paired states and the directed legal steps are counted separately for each center. The all-size proof is in Sections 5 and 7 of the paper.
- checks/quick139.log is the study-stage log. checks/repeat/ records the subsequent author-side reruns, including the full rank grids and both stream traversals. The two additional tests are in the new quick run. CHECKS.txt describes the scope of those records.
