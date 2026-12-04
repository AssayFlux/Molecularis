# Molecularis software release preparation

**Scope:** software-only release of the Python workbench. No manuscript, preprint or journal submission is included. Scientific validation, clinical evaluation and domain-specific papers are separate future work. CI metadata must continue to record `scientific_validation: false`.

## Release identity

- Project: Molecularis
- Repository: https://github.com/AssayFlux/Molecularis
- Publication branch: `Publication/Software/001`
- Default branch: `CORE` (retain; do not merge this publication branch)
- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Affiliation: Independent Researcher
- Package version: 0.1.0
- Python requirement: >=3.10
- Core runtime dependencies: none declared
- Optional extras: agentics, model, docking, md, sequence, genomics and chemistry
- License: Apache-2.0 for project-authored material, with third-party fixture attribution recorded separately

## Verified publication candidate

The current candidate is the exact publication-branch commit pinned by the linked CI runs:

- [Engine CI #47278957044](https://github.com/AssayFlux/Molecularis/actions/runs/47278957044): pending at the time this document was prepared.
- [Independent Ubuntu 24.04 / Python 3.12 reproduction #47278957011](https://github.com/AssayFlux/Molecularis/actions/runs/47278957011): pending at the time this document was prepared.
- Previous documentation-frozen candidate [Engine CI #47276975942](https://github.com/AssayFlux/Molecularis/actions/runs/47276975942): **14/14 jobs successful**.
- Previous candidate [Independent reproduction #47276975981](https://github.com/AssayFlux/Molecularis/actions/runs/47276975981): successful on the same commit.

Code-level evaluation checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c` recorded 1,032 repository tests passed with zero skips, 162 focused A–N/reference checks passed and 83.34% measured coverage. These figures belong to that tested code checkpoint, not a documentation-only commit.

The current CI is intended to rebuild the wheel, sdist, curated software-only ZIP and evidence artifacts from the final documentation candidate. Do not use an artifact from an older commit for a release.

## Resolved repository settings and branch policy

- Repository description is updated and verified as: “A modular Python scientific-computing workbench for reproducible computational biology and molecular-science workflows.”
- `CORE` remains the repository default branch.
- `Publication/Software/001` remains separate and must not be merged as part of this release.
- No default-branch change is required.

## Existing tag warning

The owner deleted the GitHub Release, but the Git ref `refs/tags/v0.1.0` still exists and resolves to CORE commit `67cba00051aafbc21d026c20ef90eb681130474d`, not the publication branch. Deleting a GitHub Release does not delete its Git tag. Do not recreate a GitHub Release using that stale tag. Before publication, delete the stale tag and recreate it at the approved publication-branch commit, or select a distinct tag under the project's versioning policy. Verify the tag ref SHA before creating the GitHub Release.

## Release gates

1. Wait for the latest Engine CI and independent reproduction on the final documentation candidate; both must pass.
2. Download the curated software-only ZIP, wheel and sdist from that exact successful CI run. Verify the ZIP's SHA256 manifest.
3. Ensure the stale `v0.1.0` tag is removed or choose an approved distinct tag; create the release tag at the exact publication-branch commit. Do not merge into `CORE`.
4. Run/verify CI on the tag, then create the GitHub Release with the exact wheel, sdist and curated ZIP from that tagged run.
5. Manually deposit only the curated software archive in Zenodo, verify the public archive and checksum, then record the actual DOI. No Zenodo deposit or DOI exists yet.

Prepared release text: [GitHub release notes for 0.1.0](GITHUB_RELEASE_NOTES_0.1.0.md).

## Evidence boundaries

The latest test reports establish software behaviour only for the stated tests, fixtures, versions and tolerances. They do not establish broad biological truth, clinical validity, diagnostic performance, security certification or superiority to specialist tools. Synthetic workloads and narrow public reference comparisons must not be described as general scientific validation.

## Dependency and license policy

The core package declares no mandatory runtime dependencies. Optional scientific packages are resolved and installed separately; they are not intentionally bundled in the core wheel/sdist. Each optional package retains its own license. See [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) and [DEPENDENCY_LICENSE_REVIEW.md](DEPENDENCY_LICENSE_REVIEW.md). The SBOM's `NOASSERTION` license fields are not legal clearance.

## Release documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [GitHub release notes](GITHUB_RELEASE_NOTES_0.1.0.md)
3. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
4. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
5. [Fixture provenance](../../validation/fixtures/README.md)
6. [Archive README source](SOFTWARE_ARCHIVE_README.md)
7. [Deep audit — 2026-12-04](DEEP_AUDIT_2026-12-04.md)
