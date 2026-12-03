# Molecularis publication package

This directory contains the working software-paper scope, contribution/evidence matrix, reproducible demonstrations, seven-stage verification strategy, manuscript draft and release/preprint checklist.

**Publication status:** preparation only. The manuscript has not been submitted, peer-reviewed or published. No immutable software release or DOI archive exists.

## Author and citation metadata

- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Repository citation metadata: [CITATION.cff](../../CITATION.cff)
- Software project: AssayFlux / Molecularis

## Current branch and CI status

The active branches currently listed in GitHub are `CORE` and `Publication/Software/001`. The former documentation name `publication/software-paper-prep` is not the active branch name. The CI workflow branch filters have been corrected on both branches to target `CORE` and `Publication/Software/001`.

The latest recorded successful all-extras runs are historical snapshots:

- [CORE run 47101409106](https://github.com/AssayFlux/Molecularis/actions/runs/47101409106), commit `40342a3e58444b168650945cfba3b46d75b0c1d4`: 1,033 tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.35%; 6/6 jobs passed.
- [Publication-preparation run 47101546985](https://github.com/AssayFlux/Molecularis/actions/runs/47101546985), commit `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a`: 1,030 tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.34%; 6/6 jobs passed.

**Important:** neither historical run certifies the current branch heads after the later citation/workflow/documentation commits. The current branch-head reruns are still required. A comparison between the historical publication evidence commit `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a` and the then-current `Publication/Software/001` head `6be72c8ac760a35f1203a9369268b3122a50e362` reported divergent histories (130 commits ahead and 153 behind). No merge has been performed or should be inferred.

## Scientific claim boundaries

- Stage 3: A–N engineering integration, clean-checkout demos and typed artifact handoffs are tested within the recorded evidence scope.
- Stage 4: 17 analytic/reference checks and seven independent runners support only their declared algorithms, fixtures, semantics and tolerances.
- Stage 5: biological truth-set evidence is limited to two PDB SEQRES protein records (1CRN chain A, 46 aa; 1UBQ chain A, 76 aa) and sequence/length/mass checks.
- Stage 6: bounded synthetic scaling measurements exist; sequence alignment is substantially slower than Biopython in the tested workloads. No performance-superiority claim is supported.
- Stage 7: **PARTIAL**. Immutable tag/release, persistent archive/DOI, archive verification, independent second-environment rerun and post-tag CI remain outstanding.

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

## Release gate

Do not describe Molecularis as released or archived until an approved immutable version tag, GitHub release, persistent DOI archive, verified archive checksum, independent second-environment run and post-tag CI evidence are all recorded. The manuscript remains a working draft; method-specific algorithm/dataset references, license/data review, final affiliation wording and target-journal eligibility checks are incomplete; an initial workflow/provenance bibliography is now included in the manuscript.
