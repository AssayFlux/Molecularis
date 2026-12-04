# Molecularis software release preparation

**Scope:** software-only release of the Python workbench. No manuscript, preprint or journal submission is included. Scientific validation, clinical evaluation and domain-specific papers are separate future work.

## Release identity

- Project: Molecularis
- Repository: https://github.com/AssayFlux/Molecularis
- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Affiliation: Independent Researcher
- Package version: 0.1.0
- Python requirement: >=3.10
- Core runtime dependencies: none declared
- Optional extras: agentics, model, docking, md, sequence, genomics and chemistry
- License: Apache-2.0 for project-authored material, with third-party fixture attribution recorded separately

## Latest verified software checkpoint

The latest verified software/code checkpoint is `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`.

- [Engine CI #47270044869](https://github.com/AssayFlux/Molecularis/actions/runs/47270044869): **14/14 jobs successful**.
- [Independent Ubuntu 24.04 / Python 3.12 reproduction #47270044826](https://github.com/AssayFlux/Molecularis/actions/runs/47270044826): successful on the same commit.
- Strict all-extras repository suite: **1,032 passed, zero skipped**.
- Focused A–N and analytic/reference evaluation: **162 passed** (145 domain checks and 17 analytic/reference checks).
- Coverage: **83.34%**.
- All seven optional-profile installation/test jobs and strict vulnerability-audit steps passed.
- Core installation and CLI smoke checks passed on Python 3.10, 3.11 and 3.12.
- Remote Node worker contract tests passed on Node 22.
- Package build produced a wheel, sdist and curated software-only ZIP. The curated ZIP has 13 payload entries and its 13/13 checksum manifest verifies.
- The all-optional evidence archive has 25/25 files covered by its checksum manifest; the independent reproduction archive has 14/14.
- The declared source-dependency SBOM contains 27 package records and no retired Android/Gradle/Kotlin toolchain entries. License fields remain `NOASSERTION`.

These are engineering results only. CI records `scientific_validation: false`.

## Release gates and decisions

**The software artifacts are technically buildable and verified, but no public release has been created.** Remaining actions:

1. Update the GitHub repository description to remove unsupported medical/clinical wording. Recommended text: “A modular Python scientific-computing workbench for reproducible computational biology and molecular-science workflows.” The connected GitHub action set does not expose repository-description editing.
2. Decide whether to change the repository default branch from `CORE` to `Publication/Software/001`. The default branch is still `CORE`; repository visitors currently land on that branch. No merge has been performed.
3. Freeze the final commit and create the immutable `v0.1.0` tag, GitHub Release and post-tag CI run. The available GitHub connector does not expose tag/release creation.
4. Manually deposit the curated software ZIP in Zenodo, verify the public archive and checksum, then record the real DOI. No Zenodo deposit or DOI exists, and no Zenodo integration is available in the connected plugin directory.

The current wheel, sdist and curated ZIP do not bundle optional scientific dependencies; they are declared as pip extras and installed separately. Their exact transitive/native license review remains an advisory follow-up and is required before bundling those dependencies or making a blanket license claim. Do not describe all extras as Apache-2.0.

## Evidence boundaries

The latest test reports establish software behaviour only for the stated tests, fixtures, versions and tolerances. They do not establish broad biological truth, clinical validity, diagnostic performance, security certification or superiority to specialist tools. Synthetic workloads and narrow public reference comparisons must not be described as general scientific validation.

## Dependency and license policy

The core package declares no mandatory runtime dependencies. Optional scientific packages are resolved and installed separately; they are not intentionally bundled in the core wheel/sdist. Each optional package retains its own license. See [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) and [DEPENDENCY_LICENSE_REVIEW.md](DEPENDENCY_LICENSE_REVIEW.md).

## Release documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
3. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
4. [Fixture provenance](../../validation/fixtures/README.md)
5. [Archive README source](SOFTWARE_ARCHIVE_README.md)
6. [Deep audit — 2026-12-04](https://github.com/AssayFlux/Molecularis/blob/Publication/Software/001/docs/publication/DEEP_AUDIT_2026-12-04.md)

## Sequence

1. Confirm repository description and default-branch visibility.
2. Freeze the final software commit and create the immutable version tag.
3. Run Engine CI, all seven optional profiles, independent reproduction and package-build job on the tag.
4. Attach the exact wheel, sdist and curated ZIP from that successful tagged run to the GitHub Release.
5. Manually deposit the curated software archive in Zenodo and verify the real DOI.
6. Update citation metadata only after the DOI resolves.
