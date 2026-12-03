# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — current-head CI and reproducibility evidence PASS; immutable release/archive freeze remains open.**

See [deep repository and publication audit](DEEP_AUDIT_2026-12-03.md) for the branch-lineage and metadata findings.

## Current branch-head successful CI evidence

| Active branch | Tested head commit | Workflow run | Result |
|---|---|---:|---|
| CORE | `b2a28d993154241782827ee5f75ef47e42fc989e` | [47106095385](https://github.com/AssayFlux/Molecularis/actions/runs/47106095385) | 1,033 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.35% coverage; 6/6 jobs passed |
| Publication/Software/001 | `a192455a18e76d993bc11a5c6daba944ad5430ce` | [47106107763](https://github.com/AssayFlux/Molecularis/actions/runs/47106107763) | 1,030 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.34% coverage; 6/6 jobs passed |

The active branch names are `CORE` and `Publication/Software/001`; the old lowercase branch name is obsolete. The CI filters now target both active branches. Both current branch heads passed the strict all-extras evaluation and all six workflow jobs.

## Current evidence artifact identity

| Branch | Artifact | ID | ZIP SHA-256 | Expiry |
|---|---|---:|---|---|
| CORE | all-optional evidence | 15721200616 | `26decd9c7b8f9a783c0b3de7edb6debd829dc41b304396c516ca89db88d8bef5` | 2027-03-03 |
| CORE | Python environment SBOM | 15720730669 | `c654ccf0f61dda2c65fd0aa09d912db20f4655d459c6dadc694a25c1f4ff5df7` | 2027-03-03 |
| Publication/Software/001 | all-optional evidence | 15718852360 | `210597df63122bcb9c8f0a969e94c4c202c150e91f841a48625672a32d58191f` | 2027-03-03 |
| Publication/Software/001 | Python environment SBOM | 15721090464 | `5b78e8095b6495f7e0e7db448914caa65104d2128664e622c66e3834cc6d985f` | 2027-03-03 |

Both evidence ZIPs were downloaded and checked: their calculated SHA-256 values matched GitHub metadata, all 19 internal `SHA256SUMS` entries passed, seven of seven reference reports passed, and each 14-domain benchmark contained 42 workload points with zero failures. Both SBOMs parsed as SPDX-2.3 (1,311 packages on CORE; 1,310 on Publication/Software/001). The evidence metadata sets `scientific_validation: false`. Artifacts expire 2027-03-03 and are not permanent archives.

## Acceptance matrix

| Criterion | Status | Evidence / reason |
|---|---|---|
| Historical exact commit, branch and workflow identity | PASS | Recorded in the historical run metadata |
| Historical clean checkout and tracked-source-tree cleanliness | PASS | CI evidence-generation step |
| Historical Python/platform and resolved environment | PASS | Python 3.11.18 Linux run metadata and dependency freeze |
| Historical SBOM generation | PASS | SPDX environment SBOMs uploaded |
| Historical tests, demos and reference reports | PASS | Full/focused reports, three demos and seven reference runners |
| Historical raw benchmark and workload hash | PASS | 14-domain JSON/SVG; 42 workload points and 126 timed runs per branch |
| Historical SHA-256 manifest | PASS | Internal manifest verification recorded above |
| Current active-branch-head CI | PASS | Both active branch heads passed all six jobs; run IDs and artifact identities are recorded above |
| Immutable version tag and GitHub release | BLOCKED | No tag or release exists; available connected actions do not expose creation |
| Persistent archive / DOI | BLOCKED | No archive or DOI exists; no connected Zenodo/archive upload action is available |
| Archive download and hash verification | BLOCKED | Depends on persistent archive creation |
| Independent second environment | NOT VERIFIED | No separately provisioned environment is evidenced |
| Post-tag CI and source/archive identity check | BLOCKED | Depends on approved tag and archive |

## Required completion sequence

1. Obtain successful CI on the current `CORE` and `Publication/Software/001` heads.
2. Approve the exact release-candidate commit and version number.
3. Create an immutable version tag and GitHub release.
4. Deposit the exact source snapshot and evidence bundle in a persistent archive; record the DOI.
5. Download the archive and verify every internal SHA-256 manifest entry.
6. Re-run documented verification in a separately provisioned clean environment.
7. Run CI against the immutable tag and confirm the archive resolves to the same source commit.
8. Update the manuscript and citation metadata with the final tag, commit, version and DOI.

Do not mark Stage 7 complete until all applicable items above are evidenced. A clean CI checkout alone is not independent cross-environment reproducibility.
