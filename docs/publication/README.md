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
- License: Apache-2.0 for project-authored material, subject to the rights boundaries documented below

## Latest code verification

The latest verified code checkpoint before this documentation revision is `5c6d0338992b456f98eb6bd79305611ff5e425d3`.

- [Engine CI #47266668512](https://github.com/AssayFlux/Molecularis/actions/runs/47266668512): 13/13 jobs successful.
- [Independent Ubuntu 24.04 / Python 3.12 reproduction #47266668578](https://github.com/AssayFlux/Molecularis/actions/runs/47266668578): successful on the same commit.
- All-extras repository suite: 1,032 passed, zero skipped; four Biotite warnings.
- Focused A–N and analytic/reference evaluation: 162 passed (145 domain checks and 17 analytic/reference checks).
- Coverage: 83.34%.
- Seven optional-profile install/test and strict vulnerability-audit jobs passed.
- Core install and CLI smoke checks passed on Python 3.10, 3.11 and 3.12.
- Wheel, sdist and curated archive were built. The wheel/sdist contain LICENSE and THIRD_PARTY_NOTICES; the archive's 12-entry checksum manifest verified. The previous archive README was found to reference excluded artwork; the builder is being corrected to use a dedicated archive README and to validate its links/checksums.

These are engineering results only. CI records `scientific_validation: false`.

## Release blockers

**NOT RELEASE-READY.** The following are still open:

1. Complete exact-version and transitive dependency notice review. CI environment SPDX records have `NOASSERTION` license conclusions and are not legal clearance.
2. Complete the remaining exact-version dependency-license and full-repository asset review. The 1IEP PDBQT fixtures' byte-for-byte upstream AutoDock Vina v1.2.7 provenance and Apache-2.0 license are now recorded.
3. Update the GitHub repository description to remove unsupported medical/clinical wording. The connected GitHub actions do not expose repository-description editing.
4. Rebuild and inspect the curated archive after the documentation/builder fix.
5. Freeze an exact release commit, create the immutable tag and GitHub Release, and run post-tag CI.
6. Manually create and verify the Zenodo software deposit and DOI.

No tag, GitHub Release, Zenodo deposit or DOI has been created.

## Evidence boundaries

The latest full test report is a software engineering evaluation. It does not establish broad biological truth, clinical validity, diagnostic performance, security certification or superiority to specialist tools. The narrow public PDB comparisons and synthetic fixtures must be described only within their documented methods and limitations.

## Dependency and license policy

The core package declares no mandatory runtime dependencies. Optional scientific packages are installed separately and are not intentionally bundled in the core wheel/sdist. Each optional package retains its own license and notices. Environment inventories and package metadata are technical evidence, not legal opinions.

See [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) and [DEPENDENCY_LICENSE_REVIEW.md](DEPENDENCY_LICENSE_REVIEW.md).

## Release documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
3. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
4. [Fixture provenance](../../validation/fixtures/README.md)
5. [Archive README source](SOFTWARE_ARCHIVE_README.md)

## Sequence

1. Close rights/provenance and dependency-license review.
2. Update the repository description and complete the final README/archive review.
3. Freeze the reviewed software commit and create the immutable version tag.
4. Run post-tag CI; attach the exact wheel, sdist and curated ZIP to the GitHub Release.
5. Manually deposit the curated software archive in Zenodo, verify the public archive and checksum, then record the real DOI.
6. Update citation metadata only after the DOI resolves.
