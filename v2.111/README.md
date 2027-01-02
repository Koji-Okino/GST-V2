# Generative Structural Theory v2.111 — Admissible Continuations after Partial Quotient Two, the Sharp Threshold 3/32, Realization of Arbitrary Five-Symbol Sequences, and Shortest-Chain Counts for Every 157-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
5 December 2026 · DOI 10.5281/zenodo.24833092 · CC BY 4.0

## Paper and scope

GST_v2.111_EN.pdf is the 12-page paper. PROOF_en.md and PROOF_ja.md contain both texts, source/paper.tex is the editable source and ZENODO.txt contains the deposit metadata. To typeset a separate copy, run XeLaTeX twice on paper.tex with P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. A new build can have a different binary digest. Keep it outside the extracted release.

Theorems 1–3 concern the count law on continued fractions beginning with 5. In the five-symbol construction the first component records an actual outcome and the second lists possible choices. Each stage appends c and 2. Whether the following actual digit succeeds is determined by the next stage. The numerical census uses one fixed algebraic slope.

## Query a history

    python -B phase.py --prefix 5 200000 2 --c 187500
    python -B phase.py --prefix 5 200000 1

List the digits after the initial zero through the denominator r, with r >= 1000000. Append c, then 2. Write I for all successful choices of the following digit a. first_3 is the first c admitting 3. last_2 is the last c admitting 2. The admissible interval is inclusive. If the given history ends in 2, the five rows list the lower and upper c, the actual outcome in the block starting at p and the list of admissible digits at q. A null upper bound means infinity. The first query gives first_3 = 4, last_2 = 187499 and I = [3,3]. The second gives 3 and 93748.

## Data

- data/examples111.tsv contains six prefixes. upper110 is the upper bound for c allowing any next digit in the preceding block. The cutoff called nearest in this table concerns the new 3/32 transition.
- data/bracket111.json contains neighboring rational bounds with denominator 10^4064. The integer Newton iteration is only a way of finding the endpoints. Strict opposite signs and matching continued fractions certify them.
- data/census111.tsv selects the left denominator q <= 10^2000. The initial block is a fixed failure. An empty interval is represented by zero endpoints. The first three rows use zero padding for joint history fields. For subsequent rows c and b lead to p and q, respectively. prev_hit refers to p. The fields first_3, last_2 and nearest are zero unless b = 2 and r >= 10^6. Read integers at full precision. A changed last digit uses its complete block. The first 1,976 rows are compared on index, q, actual digit, interval endpoints and hit with baseline110_census.tsv.
- data/census111.json summarizes the two cutoffs. eligible counts histories satisfying r >= 10^6. five_state_1 through five_state_5 correspond to A through E and apply only when both r and q are reached by 2. Missing counters are zero.
- data/audit111.json gives the exhaustive candidate and small-window checks. data/tests111.json records the interval, rectangle, coding and actual-digit comparisons. data/rank61.json contains exact rational margins and data/ray61.json the certificate summary.
- data/arcs.tsv lists all 24,335 weights at start zero. data/timing157_profiles.tsv uses the signed base-36 difference encoding of GST v2.110. data/families.tsv and data/pool157.json include totals and the reduced full-pool ratio. The expanded ASCII stream is hashed one labelled arc at a time, with a tab-separated header tail, head, introduced, removed, count and LF line endings. The two JSON summaries are data/expanded157.json and data/decoded157.json.

## Repeat the checks

Extract the whole ZIP. Run a single command at a time using 64-bit Python 3.10+ with assertions enabled and Node.js 18+ on PATH. The computations use only standard libraries. The dedicated PDF extraction mode also needs Poppler (pdfinfo and pdftotext) on PATH. The Windows launcher uses a job memory limit of 27,500,000,000 bytes. No 19 GB stream file is written.

    python -B verify.py --quick
    python -B verify.py

    python -B verify.py --documents-only

Quick mode verifies the manifest, census, all new interval tests, coding, finite rank scan, weights and decoded integers. It checks the recorded certificate and stream summaries. The full command additionally runs audit111.py and regenerates the ray, timing profiles and both streams. The certificate is regenerated from the integer formulas. The JSON report summarizes signs and counts. REPLAY.txt records the integrated numerical replay on the supplied inputs, the additional audit and the earlier-table comparison. These checks share mathematical inputs.

All modes verify the manifest and the exact digest of the inspected PDF. The documents-only mode requires PDF extraction and fails if either executable is unavailable or the PDF cannot be read. It checks all 12 pages, selected PDF values, the manuscript tables, metadata, the census row count and sample pool queries. Full and quick modes also extract the text when both programs are on PATH. Otherwise the log distinguishes the checksum check from text extraction. Missing or empty input tables fail validation.

## Query a pool

    python -B weights.py --pool pool.tsv --start 7

Supply a UTF-8 TSV with tail and head fields and labels 0 through 156. Loops and directed rim arcs are excluded. A header alone selects the empty pool. To compare the two older tables directly, use node pool157.mjs --old PATH where PATH is the data directory of the extracted v2.110 distribution.

## Timing representation

For arcs incident with zero take (head-tail) mod 157. The other families use the absolute difference. Take prefix sums of each signed base-36 vector and multiply by its row gcd. A dash represents the all-zero vector. Read the first row and diagonal j = i+1 for i >= 2. With zero-based indices, the change from j to j+1 is changes_at_i2[j-3] + (i-2) times slope_by_i[j-3]. The 617 profiles give 1,900,977 integers. Each labelled arc uses a full profile. The default verification checks two recorded 155-arm hashes. The --old option above also compares actual file bytes.

## Attribution

The baseline107 directory, digits.py, rectangles.py, two_digits.py and baseline110_census.tsv (formerly data/census.tsv) are unchanged extracts from Koji Okino, GST v2.110, DOI 10.5281/zenodo.24802417, CC BY 4.0. Sections 4–7, the typesetting, the rank and timing programs and the additional audit adapt that release. Use the entry points described here. Older standalone commands can require files from earlier releases.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).
