# Molecularis software publication package

**Immediate scope (author decision, 2026-12-04): software-only release.** The first publication is the versioned Molecularis software itself, not a research paper or preprint. Scientific validation and domain-specific manuscripts are deferred to later, separate steps. This directory contains software release evidence, contribution/evidence mapping, reproducible demonstrations, seven-stage verification strategy, a deferred manuscript working draft and release checklist.

**Software release status:** preparation only; no immutable software release or DOI archive exists. No manuscript/preprint submission is planned in this step.

## Author and citation metadata

- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Repository citation metadata: [CITATION.cff](../../CITATION.cff)
- Software project: AssayFlux / Molecularis

## Current branch and CI status

The active branches currently listed in GitHub are `CORE` and `Publication/Software/001`. The former documentation name `publication/software-paper-prep` is not the active branch name. The CI workflow branch filters have been corrected on both branches to target `CORE` and `Publication/Software/001`.

The latest current-head all-extras runs both passed:

- [CORE run 47114222039](https://github.com/AssayFlux/Molecularis/actions/runs/47114222039), commit `fa0862a2cf7d0597cc3ed271308a718df4092e73`: 1,035 tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.35%; 6/6 jobs passed.
- [Publication/Software/001 run 47114147036](https://github.com/AssayFlux/Molecularis/actions/runs/47114147036), commit `4d89e35f10a7490029e89c6d8c23dc1a8d622877`: 1,032 tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.34%; 6/6 jobs passed.
- [Independent Ubuntu 24.04 / Python 3.12.16 reproduction run 47114147044](https://github.com/AssayFlux/Molecularis/actions/runs/47114147044): 1,032 tests, 15/15 focused suites, seven references and three demonstrations passed.

**Latest verified status:** CORE run #924 and publication run #922 both passed 6/6 jobs; CORE passed 1,035 tests, publication passed 1,032 tests, both with zero skips and 162 focused checks. Independent Ubuntu 24.04 / Python 3.12.16 run #16 also passed. No merge has been performed.

## Scientific claim boundaries

- Stage 3: A–N engineering integration, clean-checkout demos and typed artifact handoffs are tested within the recorded evidence scope.
- Stage 4: 17 analytic/reference checks and seven independent runners support only their declared algorithms, fixtures, semantics and tolerances.
- Stage 5: biological truth-set evidence is limited to two PDB SEQRES protein records (1CRN chain A, 46 aa; 1UBQ chain A, 76 aa) and sequence/length/mass checks.
- Stage 6: bounded synthetic scaling measurements exist; sequence alignment is substantially slower than Biopython in the tested workloads. No performance-superiority claim is supported.
- Stage 7: **PARTIAL**. All-extras CI and independent Python 3.12 reproduction passed; immutable tag/release, persistent archive/DOI, license clearance and post-tag CI remain outstanding.

The CI evidence metadata explicitly sets `scientific_validation: false`. Engineering success is not general biological validation, clinical validation, security certification or journal acceptance.

## Key documents

1. [Deep repository and publication audit](DEEP_AUDIT_2026-12-03.md)
2. [Seven-stage verification strategy](SEVEN_STAGE_TEST_STRATEGY.md)
3. [Stage 3–7 completion evidence](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md)
4. [Stage 7 release-freeze audit](STAGE_7_RELEASE_FREEZE_AUDIT_2026-12-03.md)
5. [Scientific validation matrix](SCIENTIFIC_VALIDATION_MATRIX.md)
6. [Contribution-to-evidence matrix](CONTRIBUTION_MATRIX.md)
7. [Manuscript working draft](MANUSCRIPT_DRAFT.md)
8. [Release and preprint checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
9. [Zenodo DOI deposit procedure](ZENODO_DOI_DEPOSIT_GUIDE.md)
10. [Preliminary third-party dependency license inventory](DEPENDENCY_LICENSE_REVIEW.md)

## Software-only release gate

Do not describe Molecularis as released or archived until an approved immutable version tag, GitHub release, persistent DOI archive, verified archive checksum, third-party license/data review, clean-install check and post-tag CI evidence are all recorded. The independent Python 3.12 reproduction is complete on checkpoint `df56ef5`; the later documentation commits must pass their own checks before release freeze. The manuscript is deferred and is not a gate for this software-only release. P0 acceptance and broader scientific validation are also deferred, but the software release must clearly state `scientific_validation: false` and make no unsupported biological/clinical claims. The author-approved affiliation is Independent Researcher.


## Documentation refresh verification note

The publication manuscript, checklist and Zenodo deposit procedure were refreshed after CI #948 and independent reproduction #39. The CI #948 / #39 results apply to commit `8b2cd15007029493dceedbbc999f7da80cc3fb6a`, not to subsequent documentation commits. Re-run the publication CI and independent reproduction on the current branch head before freezing a release candidate.


The preliminary dependency inventory is not a legal clearance; third-party license, data, model and bundled-asset review remains a release gate.


## Latest consolidated verification — 2026-12-04

Publication branch checkpoint `df56ef54bb8ee1abb99c8489b4326fac82d76df8` passed [Engine CI #960](https://github.com/AssayFlux/Molecularis/actions/runs/47254144957) (6/6 jobs) and [independent Ubuntu 24.04 / Python 3.12 reproduction #51](https://github.com/AssayFlux/Molecularis/actions/runs/47254145071). CI passed 1,032 tests with no skips, 162 focused A–N/reference checks and 83.3414% coverage. Independent reproduction passed 1,032 tests, 15/15 focused suites, seven reference checks and three demonstrations. The downloaded all-extras and independent ZIPs passed GitHub SHA-256 verification and internal manifests (19/19 and 14/14). The environment SPDX contains 1,310 packages, all license fields `NOASSERTION`; it is not legal clearance. These checks apply to the stated checkpoint only; the next documentation commit must be retested.

**Still blocked:** third-party dependency/data/model/asset rights review; P0 acceptance and broader scientific validation; final manuscript citation-to-code and model-formulation review; target journal/preprint checks; immutable release tag/GitHub Release; Zenodo archive and DOI. No release or DOI has been created. See [release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md).


## Publication sequence

1. **Now:** publish the software as a versioned, licensed, reproducible software release after closing software-specific rights, packaging, installation, archive and post-tag CI gates.
2. **Later:** complete additional scientific validation in bounded stages, with each dataset/domain and claim independently documented.
3. **Later papers:** prepare and submit separate manuscripts for the corresponding validated research contributions. Do not treat the software release as peer-reviewed scientific validation.
