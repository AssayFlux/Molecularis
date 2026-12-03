# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — current-head CI and reproducibility evidence PASS; immutable release/archive freeze remains open.**

See [deep repository and publication audit](DEEP_AUDIT_2026-12-03.md) for the branch-lineage and metadata findings.

## Current branch-head successful CI evidence

| Active branch | Tested head commit | Workflow run | Result |
|---|---|---:|---|
| CORE | `fa0862a2cf7d0597cc3ed271308a718df4092e73` | [47114222039](https://github.com/AssayFlux/Molecularis/actions/runs/47114222039) | 1,035 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.35% coverage; 6/6 jobs passed |
| Publication/Software/001 | `4d89e35f10a7490029e89c6d8c23dc1a8d622877` | [47114147036](https://github.com/AssayFlux/Molecularis/actions/runs/47114147036) | 1,032 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.34% coverage; 6/6 jobs passed |

The active branch names are `CORE` and `Publication/Software/001`; the old lowercase branch name is obsolete. The CI filters now target both active branches. Both current branch heads passed the strict all-extras evaluation and all six workflow jobs.

## Current evidence artifact identity

| Branch | Artifact | ID | ZIP SHA-256 | Expiry |
|---|---|---:|---|---|
| CORE | all-optional evidence | 15725770355 | `72fc0b884f3b34d7b7f624ebf1a790f053ba13d4c4c73e09d00bb79c638f453c` | 2027-03-03 |
| CORE | Python environment SBOM | 15724655905 | `a35e6b3ebbe2d1f06c84c40eecd3afdb79afaeb55e50296066ae2cca0dd0d1df` | 2027-03-03 |
| Publication/Software/001 | all-optional evidence | 15724203141 | `ce53bae7959045cc614b9e3d78a1640f96da55f97aeb6306fc71829dc302a574` | 2027-03-03 |
| Publication/Software/001 | Python environment SBOM | 15724660566 | `1198f483cb3b13877685ff0340bbedacd413f5ee999d5279c523b138b8767192` | 2027-03-03 |

The latest CORE (#924) and Publication (#922) evidence ZIPs were downloaded and checked: GitHub ZIP digests matched, both 19-entry internal manifests passed, seven reference reports passed in each, and both 14-domain benchmarks had zero failures. The independent Python 3.12 run #16 passed its separate 14-entry checksum manifest. SBOMs parse as SPDX-2.3 (1,311 CORE packages; 1,310 Publication packages), but all package license fields are `NOASSERTION`; license compatibility is not cleared. Evidence metadata sets `scientific_validation: false`. Artifacts expire 2027-03-03 and are not permanent archives.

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
| Independent second environment | PASS | Ubuntu 24.04 / Python 3.12.16 run #2 passed 1,032 tests, 15 focused suites, seven reference reports, three demos and 14/14 checksums |
| Post-tag CI and source/archive identity check | BLOCKED | Depends on approved tag and archive |

## Required completion sequence

1. Confirm the final CI and independent-runner workflows on the latest documentation commit.
2. Approve the release candidate commit and version (`0.1.0` is already declared in `pyproject.toml` and `CITATION.cff`).
3. Create an immutable `v0.1.0` tag and GitHub release.
4. Deposit the exact source snapshot and evidence bundle in a persistent archive; record the DOI.
5. Download the archive and verify every internal SHA-256 manifest entry.
6. Run CI against the immutable tag and confirm the archive resolves to the same source commit.
7. Complete third-party license/data/model rights review and update the manuscript/citation metadata with the final tag, commit, version and DOI.

Do not mark Stage 7 complete until all applicable items above are evidenced. The independent clean-runner reproduction is now complete; it does not replace the tag, DOI, rights-review or post-tag verification gates.
