# Molecularis publication package

This directory contains the working software-paper scope, manuscript, contribution/evidence matrix, reproducible demonstration protocol, standalone-demo implementation plan and release/preprint checklist.

**Current status:** preparation only; not submitted, peer-reviewed or released as an immutable software archive.

Start here:
1. [Seven-stage test strategy](SEVEN_STAGE_TEST_STRATEGY.md) and [machine-readable gate matrix](seven-stage-test-strategy.json) — verification stages, acceptance criteria, evidence retention and claim boundaries.
1. [Publication test protocol](PUBLICATION_TEST_PROTOCOL.md) and [scientific validation matrix](SCIENTIFIC_VALIDATION_MATRIX.md) — reproducible commands and domain-level evidence status.
1. [Repository implementation audit](../REPOSITORY_IMPLEMENTATION_AUDIT.md) — exact branch snapshot and implementation/validation boundaries.
1. [Paper scope](PAPER_SCOPE.md) — defensible first-paper claims and exclusions.
1. [Contribution matrix](CONTRIBUTION_MATRIX.md) — evidence required for each claim.
1. [Demonstration protocol](DEMONSTRATION_PROTOCOL.md) — synthetic Sequence and Kinetics examples.
1. [Standalone demo plan](STANDALONE_DEMO_SCRIPT_PLAN.md) — script behaviour and acceptance requirements.
1. [Manuscript draft](MANUSCRIPT_DRAFT.md) — working text; Results remain pending measured evidence.
1. [Release and preprint checklist](RELEASE_AND_PREPRINT_CHECKLIST.md) — release, archive and submission gates.

Do not treat plans, service directories, CI success or synthetic mathematical examples as independent scientific validation.


## Latest verified branch-head CI

Latest verified branch-head CI: [47083448032](https://github.com/AssayFlux/Molecularis/actions/runs/47083448032) on tested commit `6bd6d1393da91b918cbd66c0bc0b3a5c391f2ffe`; the all-extras full repository suite reported 1,033 passed, 0 skipped, the focused A–N plus analytic reference gate reported 162 passed / 0 skipped, and package coverage was 83.35%. All 6 CI jobs passed. This is engineering evidence only; the runner explicitly records `scientific_validation: false`. The run is tied to the listed commit; rerun CI after any subsequent commit before treating that newer head as verified.


## Latest Stage 3–7 verification (2026-12-03)

- **[CORE CI run 47094867288](https://github.com/AssayFlux/Molecularis/actions/runs/47091267027):** 1,033 all-extras tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.35%; all six jobs successful.
- **[Publication CI run 47094888146](https://github.com/AssayFlux/Molecularis/actions/runs/47091286742):** 1,030 all-extras tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.34%; all six jobs successful.
- Both runs include clean-checkout demonstrations, two cross-domain artifact handoffs, seven independent reference runners and a repeated 14-domain synthetic scaling profile (three sizes and three timed repetitions per domain).
- The all-optional evidence artifacts contain raw JSON, demos, reference reports, benchmark SVG/JSON, environment freeze, run metadata and SHA-256 manifest. GitHub retains them until 2027-03-03.
- Stage 5 is limited to two PDB protein SEQRES records; the other A–N domains are not claimed as biologically validated. Stage 6 does not support a speed-superiority claim.
- Stage 7 reproducibility evidence is recorded for these commits, but Stage 7 remains partial: no immutable tag/release or DOI archive exists, post-tag verification is pending, and a separate second-environment rerun is not evidenced. Actions artifacts expire 2027-03-03.

Detailed scope and evidence map: [Stage 3–7 completion evidence](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md).