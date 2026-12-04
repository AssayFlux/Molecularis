# Molecularis software release preparation

**Scope:** software-only release. The current deliverable is a versioned Python software package, its installation and user documentation, provenance and reproducibility evidence, and an immutable source archive. No research paper, preprint or journal submission is included. Future scientific validation and papers will be handled separately.

## Identity

- Project: Molecularis
- Repository: https://github.com/AssayFlux/Molecularis
- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Affiliation: Independent Researcher
- Current package version metadata: 0.1.0
- Python requirement: >=3.10
- Core runtime dependencies: none declared
- Optional extras: agentics, model, docking, md, sequence, genomics and chemistry

## Current release status

**NOT RELEASE-READY.** The latest verified pre-remediation documentation commit `f3a4c17f8b7692765baca66f99e30b5b85ea161f` passed Engine CI #968 (6/6 jobs) and independent Ubuntu 24.04 / Python 3.12 reproduction #59. The next changes expanded the optional-extras CI matrix and updated release metadata; those newer changes must pass their own CI before a candidate can be frozen.

No immutable version tag, GitHub Release, Zenodo deposit or DOI has been created.

## Evidence boundaries

The prior verified checkpoint passed engineering tests, bounded analytic/reference checks, synthetic demonstrations and reproducibility checks. The biological truth-set evidence remains limited to two public PDB protein records and narrow sequence/length/mass comparisons. Synthetic workloads and benchmark measurements are not biological validation. CI metadata explicitly retains `scientific_validation: false`.

Do not claim general biological validity, clinical readiness, medical use, security certification, journal acceptance or performance superiority. Service registration and successful execution do not establish scientific correctness.

## Dependency and license policy

The core package declares no mandatory runtime dependencies. Scientific libraries are installed through optional extras and are not intended to be bundled into the core source/wheel distribution. Each third-party package retains its own license and notices; Molecularis does not relicense those components under Apache-2.0.

See [THIRD_PARTY_NOTICES.md](../../THIRD_PARTY_NOTICES.md) and the [dependency license review](DEPENDENCY_LICENSE_REVIEW.md). These are inventories, not legal clearance. Exact distribution contents, transitive dependencies, native libraries, fixtures, datasets, models and attribution obligations still require review.

## Key documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
3. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
4. [Seven-stage engineering verification strategy](SEVEN_STAGE_TEST_STRATEGY.md)
5. [Stage 3–7 evidence and limitations](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md)
6. [Deferred research manuscript draft](MANUSCRIPT_DRAFT.md)
7. [Curated software-only release bundle builder](../../scripts/publication/build_software_release_bundle.py)

## Release gates

A release candidate must pass all seven optional-extra install/test profiles, a clean core installation, sdist/wheel build and archive inspection, source/asset rights review, release-specific SBOM generation, user-facing installation checks, immutable tag CI, GitHub Release inspection and manual Zenodo deposit of the curated software-only bundle.

## Publication sequence

1. **Now:** complete and publish the scoped software release after every software-specific gate passes.
2. **Later:** complete additional scientific validation in explicit stages and preserve its limitations.
3. **Later:** prepare separate research papers for validated contributions. The software release itself is not peer-reviewed scientific validation.
