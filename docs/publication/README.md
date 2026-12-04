# Molecularis software release preparation

**Scope:** software-only release. The deliverable is a versioned Python software package, installation/user documentation, provenance and reproducibility evidence, and an immutable software archive. No research paper, preprint or journal submission is included. Scientific validation and papers will be handled separately.

## Identity

- Project: Molecularis
- Repository: https://github.com/AssayFlux/Molecularis
- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Affiliation: Independent Researcher
- Package version metadata: 0.1.0
- Python requirement: >=3.10
- Core runtime dependencies: none declared
- Optional extras: agentics, model, docking, md, sequence, genomics and chemistry

## Latest engineering verification

<badge color="success">Engineering checks passed</badge>

The current verified branch checkpoint is `ed091785edc4fd2c39e92ba581fceac8f9fb5d17`.

- Engine CI [#47262221823](https://github.com/AssayFlux/Molecularis/actions/runs/47262221823): 13/13 jobs passed.
- Independent Ubuntu 24.04 / Python 3.12 reproduction [#47262221872](https://github.com/AssayFlux/Molecularis/actions/runs/47262221872): passed on the same commit.
- Strict all-extras evaluator: 1,032 repository tests, zero skips; 162 focused A–N/reference checks; 83% reported coverage.
- Independent reproduction: 1,032 tests, 17 analytic/reference checks, seven independent reference scripts and three clean-checkout demonstrations.
- All seven optional-extra profiles passed, including vulnerability audit; no known vulnerabilities were reported.
- Core install and CLI smoke checks passed on Python 3.10, 3.11 and 3.12.
- Wheel and sdist built; isolated wheel installation, import and CLI help passed. LICENSE and THIRD_PARTY_NOTICES are included in both distributions.
- Per-extra environment inventory artifacts were generated. Their SPDX license conclusions remain NOASSERTION and are not legal clearance.

## Release status

**NOT RELEASE-READY.** No immutable tag, GitHub Release, Zenodo deposit or DOI has been created. Remaining blockers are the full-repository artwork/asset rights review, correction of the GitHub repository description, immutable release creation and manual Zenodo deposit/DOI verification.

## Evidence boundaries

The biological truth-set evidence remains limited to two public PDB protein records and narrow sequence/length/mass comparisons. Synthetic workloads and benchmark measurements are not biological validation. CI evidence explicitly records `scientific_validation: false`.

Do not claim general biological validity, clinical readiness, medical use, security certification, journal acceptance or performance superiority. Service registration and successful execution do not establish scientific correctness.

## Dependency and license policy

The core package declares no mandatory runtime dependencies. Scientific libraries are installed through optional extras and are not bundled into the core wheel/sdist. Each third-party package retains its own license and notices; Molecularis does not relicense those components under Apache-2.0.

See [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) and the [dependency license review](DEPENDENCY_LICENSE_REVIEW.md). Per-extra inventories record exact environment closures but use `NOASSERTION` license conclusions; they are not legal opinions.

## Key documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
3. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
4. [Seven-stage engineering verification strategy](SEVEN_STAGE_TEST_STRATEGY.md)
5. [Stage 3–7 evidence and limitations](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md)
6. [Deferred research manuscript draft](MANUSCRIPT_DRAFT.md)
7. [Curated software-only release bundle builder](../../scripts/publication/build_software_release_bundle.py)

## Publication sequence

1. **Now:** freeze the reviewed software release, correct repository-facing metadata and complete full-repository rights review.
2. **Then:** create the immutable tag/GitHub Release, run post-tag CI and manually deposit the curated software archive in Zenodo.
3. **Later:** complete scientific validation in explicit stages and prepare separate papers for validated contributions. The software release itself is not peer-reviewed scientific validation.
