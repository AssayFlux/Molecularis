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
