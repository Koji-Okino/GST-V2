# Generative Structural Theory — V2

[![GST Research Verification](https://github.com/Koji-Okino/GST-V2/actions/workflows/verify.yml/badge.svg)](https://github.com/Koji-Okino/GST-V2/actions/workflows/verify.yml)

## Mathematics of Structure

Generative Structural Theory (GST) is a long-term mathematical research program investigating the principles of structural generation and the mathematical foundations of future computation.

## Author

Koji Okino  
SD Lab LLC  
ORCID: https://orcid.org/0009-0003-9273-9813

## Research Objectives

- Mathematical principles of structural generation
- Exact algebraic and combinatorial classification
- Coefficient windows, exponent lattices and arithmetic precision
- Structural invariants, rank persistence and shortest-chain counts
- Reproducible proofs and computational verification

## Latest Registered Paper

<!-- GST-LATEST-START -->
**GST v2.150**

Generative Structural Theory v2.150 — Prime-Power Exponent Lattices, Exact Precision for Coefficient Windows, and Shortest-Chain Counts for Every 235-Arm Pool

Publication date: 2026-12-11

https://doi.org/10.5281/zenodo.25003650

[Research materials and reproducibility resources](./v2.150/)
<!-- GST-LATEST-END -->

## Research Materials

Each version is stored in its own `v2.N/` directory. The original distribution files, source code, evidence, and checksum manifests are preserved. Use the version's own documentation for its definitions, hypotheses, and research scope.

[Version directories](https://github.com/Koji-Okino/GST-V2/tree/main)

## Reproducibility

GitHub Actions checks the SHA-256 manifest before and after running the selected version's registered reproduction command. Version-specific commands and runtime versions are declared in `.github/replay-profiles.json`.

On pushes, added or changed version directories and changed reproduction profiles are selected automatically. To run an existing version manually, use **Actions → GST Research Verification → Run workflow**, enter the version (e.g. `v2.150`), and select full, quick, or manifest mode as supported by that version. An empty version selects the latest registered directory.

- Full: the declared complete mathematical replay.
- Quick: a documented reduced replay when available; not a complete verification.
- Manifest: file integrity only.

The badge reflects a workflow run, not a proof of every version or independent peer review. Historical versions without a confirmed reproduction profile fail explicitly rather than silently passing.

## Publication Policy

Zenodo is the primary publication and DOI registration platform. GitHub provides complementary research materials, source code, version history and reproducibility resources. The latest entry above is derived from the version's packaged registration metadata; it does not independently establish Zenodo publication status.

The license of each research distribution is stated in its own materials. CC BY 4.0 applies where explicitly specified by that distribution. No additional software license is imposed here.

## Related Series

- [GST-V3 — Generation of Time and Space](https://github.com/Koji-Okino/GST-V3)
