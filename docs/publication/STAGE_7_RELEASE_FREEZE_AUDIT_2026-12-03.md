# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — current-head CI and reproducibility evidence PASS; immutable release/archive freeze remains open.**

See [deep repository and publication audit](DEEP_AUDIT_2026-12-03.md) for the branch-lineage and metadata findings.

## Current branch-head successful CI evidence

| Active branch | Tested head commit | Workflow run | Result |
|---|---|---:|---|
| CORE | `6a0a295fc524d077ece4eb86125e0852ac9cf22e` | [47108447585](https://github.com/AssayFlux/Molecularis/actions/runs/47108447585) | 1,033 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.35% coverage; 6/6 jobs passed |
| Publication/Software/001 | `a7dd40168f489d705ab54294d9bd570228791eeb` | [47112662342](https://github.com/AssayFlux/Molecularis/actions/runs/47112662342) | 1,032 full-suite tests passed, 0 skipped; 162 focused checks passed; 83.34% coverage; 6/6 jobs passed |

The active branch names are `CORE` and `Publication/Software/001`; the old lowercase branch name is obsolete. The CI filters now target both active branches. Both current branch heads passed the strict all-extras evaluation and all six workflow jobs.

## Current evidence artifact identity

| Branch | Artifact | ID | ZIP SHA-256 | Expiry |
|---|---|---:|---|---|
| CORE | all-optional evidence | 15719773365 | `967bdc79017e1af79c9451b702e11169a3c64bcc8da8d33c4fc6cd765edc6635` | 2027-03-03 |
| CORE | Python environment SBOM | 15718953772 | `ac1a6905fef7bb0be64f57a71f78ca1bce8066c9ea3c2afadbab1c4e223a8245` | 2027-03-03 |
| Publication/Software/001 | all-optional evidence | 15723911143 | `eaed6770363206138ada567ad94da5a71dc211720232637da828704f3e8903d9` | 2027-03-03 |
| Publication/Software/001 | Python environment SBOM | 15721912706 | `a8f7ce4e27d9fc6e893046bde69d7ce30954b746057d2b146d7916b9da95b5ae` | 2027-03-03 |

The latest publication evidence ZIP from run #908 was downloaded and checked: its calculated SHA-256 matched GitHub metadata, all 19 internal `SHA256SUMS` entries passed, seven of seven reference reports passed, and the 14-domain benchmark had zero failures. The separate Python 3.12 run #2 passed its 14-entry checksum manifest. The SBOM parses as SPDX-2.3 (1,310 packages), but every package license field is `NOASSERTION`; license compatibility is therefore not cleared. Evidence metadata sets `scientific_validation: false`. Artifacts expire 2027-03-03 and are not permanent archives.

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
