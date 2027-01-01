# v2145b revision record

Date: 2026-12-10. DOI 10.5281/zenodo.25003449.
This is a revised review draft of v2.145, not a new version or a final designation.

## Input and review scope

The supplied v2145a ZIP is 10,748,355 bytes, SHA-256
02e8762e2a50206a3bdcc4c85fa3854828a378b99ec451c0177613f14b280384,
MD5 dc3b84d74552cf7e24b6a8c84a2a8616. Its 83 members and 82 manifest
rows were verified. The supplied English PDF is 245,920 bytes, SHA-256
743eeb6d6ef649083bc5d772dfe6ac922a8a481d107f07e56a1620f4fccb29b3,
MD5 d4af2b953a986fea32c9e22066505cfc. It matches the embedded PDF.

The user supplied a review reporting PASS 48, FAIL 0 and OPEN 4, together
with a mathematical reading of Sections 3-6 and recomputation of 531
certificates and 3,233 original-definition values. The review's underlying
programs and records are not attached to this revision and were not
independently inspected here. That reported scope is not enlarged by
this revision. The four OPEN items remain unresolved by that report.

## Changes

1. Section 3 now explicitly extends uniform convergence of derivatives
   from (0, delta] to rho=0. The actual rational function is analytic at
   zero after cancellation; continuity of its derivatives and those of
   the limit transfers the same uniform bounds to the endpoint.
2. Section 4 now lists the possible b=d+kappa values for both codes:
   {0,-1,-2} for 10420 at d=0, and {1,2} for 10120 at d=2. Thus b<=2.
   Clearing (y+1)(y+2) gives a leading-factor degree i+2; loss k then
   has degree at most (i+2)+2(k-i)<=2k+2. It also explicitly identifies
   the stored rational formulas as coefficients of m^(-k), before
   substituting m=j/rho. The Japanese proof has the same additions.
3. Q_3(3n) in Section 5 is inside the math delimiters in the English PDF.
   The two-digit subscript in E_{94} in Section 8 is grouped correctly.
4. Verification and limits is Section 10 in both language versions.
5. Section 7 states that the fixed-c convergence gives no bound or
   onset uniform in c. The twenty discrepancies are retained, and no
   numerical error estimate or sufficient onset is added.
6. The four Japanese characters in evidence145.py are represented by
   Unicode escapes. Its parsed Python syntax tree is unchanged.

All data/ files, the mathematical generation and verification algorithms,
the inherited proofs, title, DOI, date, keywords and references retain
their v2145a bytes. In particular, ZENODO.md is unchanged. No new theorem,
numerical certificate, sufficient onset, or full-driver run is claimed.

## Checks and retained records

checks/revision145b.json records the base-file comparison, catalogue
shifts and syntax-tree equality. checks/diff145b.patch gives the text
changes relative to v2145a. The original ten stage receipts and their
logs are retained unchanged. The original staged quick log and PDF
records have names containing 145 without the b suffix and refer only
to v2145a. checks/packaging145a.txt preserves its packaging explanation.

The revised PDF records are checks/pdf_layout145b.json and
checks/pdf_delivery145b.json. The saved PDF was read back: all 11 pages
have identical text, rendered pixels at 108 dpi and link targets to the
typeset copy. The saved standalone bytes are embedded in the ZIP.

The revised staged quick execution is recorded in checks/quick145b.log,
checks/quick145b.json and checks/stage_inventory145b.json. PACKAGING145.txt
defines the difference between that tested stage and the final archive.
Quick mode does not regenerate the 531 large polynomial certificates,
3,233 original-definition values, full rank grids or two full streams;
it checks their retained evidence. The full driver remains unrerun.

The reviewed finite results still do not prove that n=42 is sufficient.
This revision awaits review of the changes. The author performs final
designation and the Zenodo upload.
