# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — historical reproducibility evidence exists; current-head release freeze is not complete.**

See [deep repository and publication audit](DEEP_AUDIT_2026-12-03.md) for the branch-lineage and metadata findings.

## Historical successful CI evidence

| Snapshot | Tested commit | Workflow run | Result |
|---|---|---|---|
| CORE | `40342a3e58444b168650945cfba3b46d75b0c1d4` | [47101409106](https://github.com/AssayFlux/Molecularis/actions/runs/47101409106) | 1,033 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.35% coverage; 6/6 jobs passed |
| Publication-preparation snapshot | `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a` | [47101546985](https://github.com/AssayFlux/Molecularis/actions/runs/47101546985) | 1,030 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.34% coverage; 6/6 jobs passed |

These are historical tested commits, not the current branch heads after the subsequent citation, CI workflow and documentation updates. The active branches are `CORE` and `Publication/Software/001`; the old lowercase branch name is obsolete. The CI filters have been corrected on both branches, but fresh current-head CI runs remain required.

A direct comparison of historical publication evidence commit `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a` with the active `Publication/Software/001` branch reports the branch 10 commits ahead and 0 behind; the tested commit is an ancestor of the current branch. CORE is 9 commits ahead of its historical tested commit `40342a3e58444b168650945cfba3b46d75b0c1d4`. These post-test commits still require CI; no merge has been performed.

## Historical evidence artifact identity

| Snapshot | Artifact | ID | ZIP SHA-256 | Expiry |
|---|---|---:|---|---|
| CORE | all-optional evidence | 15713146068 | `b68c221ff37ebe26164fc0a00db97f7ed2399e503dfca0c9dbd7b3b9d8342461` | 2027-03-03 |
| CORE | Python environment SBOM | 15711228783 | `113952f9e40186fd2a00782d482844c28cdb28a4dd0b25a4eee1bf1f509b25a5` | 2027-03-03 |
| Publication-preparation snapshot | all-optional evidence | 15711149309 | `6e2cf8a621733348c226f7f4a6846c15c7b7fe9e961af686f309a647dc014379` | 2027-03-03 |
| Publication-preparation snapshot | Python environment SBOM | 15713425809 | `0bb309efbffde1380da3db73f76b9ea48c0e4b812242324a930258937de091a` | 2027-03-03 |

The four ZIPs were previously downloaded and checked: ZIP CRC checks passed, GitHub ZIP SHA-256 digests matched, both evidence archives passed all 19 internal `SHA256SUMS` entries, seven of seven reference reports passed in each archive, and the 14-domain benchmark JSON reported zero failures. Both SBOM archives parsed as SPDX-2.3 with 1,310 package records. The evidence metadata explicitly sets `scientific_validation: false`.

These artifacts are temporary and expire 2027-03-03. They are not a persistent research archive.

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
| Current active-branch-head CI | PENDING | New citation/workflow/documentation commits postdate the historical runs |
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
