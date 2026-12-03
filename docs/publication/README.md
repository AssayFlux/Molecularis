# Molecularis publication package

This directory contains the first software-paper scope, manuscript draft, contribution/evidence matrix, demonstration protocol, A–N domain evaluation plan, standalone demo plan and release/preprint checklist.

**Status:** preparation only. No manuscript has been submitted, peer-reviewed or published; no immutable software archive/DOI has been created.

Start with [the repository implementation audit](../REPOSITORY_IMPLEMENTATION_AUDIT.md), then review [paper scope](PAPER_SCOPE.md), [contribution matrix](CONTRIBUTION_MATRIX.md), [A–N domain evaluation plan](DOMAIN_EVALUATION_PLAN.md), [demonstration protocol](DEMONSTRATION_PROTOCOL.md), [standalone demo plan](STANDALONE_DEMO_SCRIPT_PLAN.md), [manuscript draft](MANUSCRIPT_DRAFT.md) and [release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md).

Plans, repository size, CI success and synthetic mathematical examples are not independent scientific validation.

## Executable demonstration scripts

- [Sequence service demo](../../scripts/publication/demo_sequence.py) — implemented; the repository owner reported a successful Termux run on 2026-12-03.
- [First-order Kinetics demo](../../scripts/publication/demo_kinetics.py) — implemented; the repository owner reported a successful Termux run with a numerical convergence table on 2026-12-03.

## A–N engineering evaluation

- [Focused A–N evaluation runner](../../scripts/publication/run_domain_evaluation.py) — runs the fourteen service-level pytest modules independently and writes a JSON report with per-domain counts, exit codes, environment and commit metadata.
- [Evaluation protocol and test matrix](DOMAIN_EVALUATION_PLAN.md) — defines the focused pass, extended tests, integration checks, scientific-reference evaluation and evidence rules.

Run from the repository root on a clean checkout of `publication/software-paper-prep` after installing `.[dev]`:

```bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py
```

Latest verified branch-head CI: [47083456503](https://github.com/AssayFlux/Molecularis/actions/runs/47083456503) on tested commit `82320e31681d47d8a8f2f05ff6d310125e18c925`; the all-extras full repository suite reported 1,030 passed, 0 skipped, the focused A–N plus analytic reference gate reported 162 passed / 0 skipped, and package coverage was 83.34%. All 6 CI jobs passed. This is engineering evidence only; the runner explicitly records `scientific_validation: false`. The run is tied to the listed commit; rerun CI after any subsequent commit before treating that newer head as verified.


## Evaluation runner update (2026-12-03)

The runner supports two profiles: the default focused A–N service matrix and `--profile repository` for the full `tests/` suite. It records Git commit/branch/dirty state, environment, pytest preflight, commands, exit codes, per-suite output and durations, and prints the generated JSON report SHA-256. Use `--expected-commit SHA` to pin a run. These are engineering tests only; extended domain mapping, category-labelled shared-platform reporting, benchmarks, cross-domain semantic validation and independent scientific validation remain separate work. No new test results are claimed by this documentation update.
