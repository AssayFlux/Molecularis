# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — reproducibility evidence captured; release freeze not complete.**

This audit deliberately distinguishes a successful CI evidence package from a permanent, versioned software release.

## Verified branch-head runs

| Branch | Commit | Workflow run | Result |
|---|---|---|---|
| CORE | `cef8e8e7c5fd4f166da91bbebb832f0cb294f5f3` | [47094867288](https://github.com/AssayFlux/Molecularis/actions/runs/47094867288) | 6/6 jobs passed |
| publication/software-paper-prep | `dc19ee124035751c0a5e59fa2fb7965b44912f9d` | [47094888146](https://github.com/AssayFlux/Molecularis/actions/runs/47094888146) | 6/6 jobs passed |

Each run recorded a clean tracked source tree before evidence generation and generated run metadata, dependency freeze, SBOM, test outputs, demo outputs, independent reference reports, benchmark outputs and SHA-256 checksums.

## Artifact verification available from GitHub metadata

| Branch | Artifact | ID | SHA-256 | Expiry |
|---|---|---:|---|---|
| CORE | all-optional evidence | 15713146068 | `b68c221ff37ebe26164fc0a00db97f7ed2399e503dfca0c9dbd7b3b9d8342461` | 2027-03-03 |
| CORE | Python environment SBOM | 15711228783 | `113952f9e40186fd2a00782d482844c28cdb28a4dd0b25a4eee1bf1f509b25a5` | 2027-03-03 |
| publication/software-paper-prep | all-optional evidence | 15711149309 | `6e2cf8a621733348c226f7f4a6846c15c7b7fe9e961af686f309a647dc014379` | 2027-03-03 |
| publication/software-paper-prep | Python environment SBOM | 15713425809 | `0bb309efbffde1380da3db73f76b9ea48c0e4b812242324a930258937de091a` | 2027-03-03 |

The SHA-256 values above are GitHub's artifact ZIP digests. The four ZIPs were downloaded and checked locally: all ZIP CRC checks passed, and each calculated SHA-256 exactly matched the digest reported by GitHub. Both all-optional evidence archives passed all 19 entries in their internal `SHA256SUMS` manifests (zero missing files and zero mismatches); each contains 7/7 independent reference reports with `overall_pass: true`, and the 14-domain benchmark JSON reports 14 domains with zero failures. Both separate SBOM archives parsed as SPDX-2.3 and contained 1,310 package records. The evidence metadata explicitly sets `scientific_validation: false`; these are engineering/reproducibility artifacts, not general scientific or biological validation.

## Acceptance matrix

| Criterion | Status | Evidence / reason |
|---|---|---|
| Exact commit, branch and workflow run | PASS | Run metadata generation step and run head metadata |
| Clean tracked source tree | PASS | CI step verifies clean checkout before evidence generation |
| Python/platform and resolved environment | PASS | Python 3.11.18 Linux run metadata and requirements freeze |
| SBOM generation | PASS | SPDX environment SBOM uploaded as separate artifact |
| Test, demo and reference reports | PASS | Full and focused reports, three demos, seven independent runners |
| Raw benchmark + workload specification hash | PASS | 14-domain JSON/SVG; 42 points and 126 timed runs per branch |
| SHA-256 manifest | PASS | Manifest generated and uploaded with evidence |
| Independent second environment | NOT VERIFIED | Only the listed GitHub-hosted Linux/Python 3.11.18 run environment is evidenced |
| Immutable version tag and release | BLOCKED | No tag/release currently exists; connected GitHub actions expose no create-tag/release operation |
| Persistent archive / DOI | BLOCKED | No DOI archive connection or upload operation is available |
| Post-tag CI and archive hash verification | BLOCKED | Depends on tag and persistent archive creation |

## Important reproducibility qualification

A clean CI checkout with an exact commit and frozen environment is valuable reproducibility evidence. It is not equivalent to an independent second environment. Therefore, do not claim cross-platform or independent-environment reproducibility from these runs alone.

## Next required operator actions

1. Approve a version number and release candidate commit for the publication branch.
2. Create an immutable annotated version tag and GitHub release pointing to that exact commit.
3. Upload the source archive and complete evidence bundle to a persistent repository (for example Zenodo); mint/record the DOI.
4. Download the archived bundle and verify every file against the internal SHA-256 manifest; record the archive checksum and DOI.
5. Run the documented verification from a separately provisioned clean environment and record platform differences.
6. Run post-tag CI, then update the release checklist and manuscript citation with the exact tag, commit and DOI.

Do not mark Stage 7 complete until steps 2–5 are evidenced. Do not describe this audit as a software release or DOI archive.
