# Review of v2132a and disposition in v2132b

GST v2.132 · 2026-12-09 · DOI 10.5281/zenodo.24938398

The supplied author-side review of the confirmation draft reports **67 items,
62 PASS, 0 FAIL, 5 OPEN**. Those figures belong to v2132a. Independent
verification remains pending. This record summarizes the report supplied
by the author. The external review files were not imported or re-audited.

## What was checked

The report gives matching sizes, archive CRCs, 77 manifest hashes and
identical PDF copies. It reports successful application of the 12 nonempty
patch sections. The lineage file lists 13 source mappings, including the
unchanged predecessor proof under a different path.

The reported recalculations cover the 14 action rows at seven tests, dual
weights, 165 gap coefficients at 13, the 11 coefficients at 26, the seven
orders, 21 choices of columns with 13 nonsingular cases, three vertices,
and all 32,000 probabilities. For clarity, the endpoint guarantees are
minima over distance. Individual distances can have higher success.

The report also covers all 20,727 boundary spans, 785 profiles, 3,885,750
profile entries, 39,203 arc weights and the lengths of the logical stream
and its 23 partitions. The large rank tables were counted by dimensions.
The review distinguishes this from regenerating their entries. Likewise
the stream lengths do not by themselves verify the stream digests.

## Five items still OPEN in that review

1. Derivation of inherited Lemma 1, the local counts and the v2.131 benchmark.
2. Extension to arbitrary positive prices beyond reading the English argument.
3. Reviewer recomputation of the 560,740 large-domain rank coefficients.
4. Reviewer recomputation of the complete timing streams and 7,801,397
   start–arc relabellings.
5. Reviewer execution of the distributed code and audit of the author-side
   execution records.

The calculations in this distribution do not change those review statuses.

## Editorial disposition

- The English source now marks Section 1 at the same level as Sections 2–9.
  The paper has nine pages and ten outline destinations including the title.
- Section 7 keeps the general translation formula and evaluates it for the
  whole small range. The largest ceiling term is 1,239, below 1,483.
- The unmodified initial study program, its JSON and original log are in
  inherited/study132/. Its fresh output is in checks/study132_rerun.log.
- All text fonts remain embedded. The paper retains searchable equations,
  title, author and DOI metadata. Section 5 illustrates the success floor.

The four earlier study comments were addressed in v2132a. These concerned
the start at 13, weak monotonicity of enlargement, inherited assumptions on
both sides of the bound and the narrower diagonal split under nesting.

## Review procedure as reported

The first trial's two failures came from checker assumptions about a literal
number and the message's folder syntax and line count. The trial was kept.
The corrected review totals above supersede those trial results.

The report records two procedural events. A directory listing included a
disallowed inline Python invocation. The approval mechanism rejected it
before execution and the listing was repeated without it. A checker was
also passed through a gate once before the gate itself had been checked.
Its output reportedly agreed with the recorded gate log. Both events were
documented by the reviewer. No additional clearance is inferred here.

The reviewer reports a standard run, a perturbed run and seven substituted
inputs on the PC, a peak resident size of 540,212 kB and 63 record files
read back at two destinations. These records are distinct from the paper
and distribution. The report covers draft placement only.
