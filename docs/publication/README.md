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

Latest verified branch-head CI: [47094888146](https://github.com/AssayFlux/Molecularis/actions/runs/47083456503) on tested commit `dc19ee124035751c0a5e59fa2fb7965b44912f9d`; the all-extras full repository suite reported 1,030 passed, 0 skipped, the focused A–N plus analytic reference gate reported 162 passed / 0 skipped, and package coverage was 83.34%. All 6 CI jobs passed. This is engineering evidence only; the runner explicitly records `scientific_validation: false`. The run is tied to the listed commit; rerun CI after any subsequent commit before treating that newer head as verified.


## Evaluation runner update (2026-12-03)

The runner supports two profiles: the default focused A–N service matrix and `--profile repository` for the full `tests/` suite. It records Git commit/branch/dirty state, environment, pytest preflight, commands, exit codes, per-suite output and durations, and prints the generated JSON report SHA-256. Use `--expected-commit SHA` to pin a run. These are engineering tests only; extended domain mapping, category-labelled shared-platform reporting, benchmarks, cross-domain semantic validation and independent scientific validation remain separate work. No new test results are claimed by this documentation update.


## Latest Stage 3–7 verification (2026-12-03)

- **[CORE CI run 47094867288](https://github.com/AssayFlux/Molecularis/actions/runs/47091267027):** 1,033 all-extras tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.35%; all six jobs successful.
- **[Publication CI run 47094888146](https://github.com/AssayFlux/Molecularis/actions/runs/47091286742):** 1,030 all-extras tests passed, zero skipped; 162 focused A–N/reference checks passed; coverage 83.34%; all six jobs successful.
- Both runs include clean-checkout demonstrations, two cross-domain artifact handoffs, seven independent reference runners and a repeated 14-domain synthetic scaling profile (three sizes and three timed repetitions per domain).
- The all-optional evidence artifacts contain raw JSON, demos, reference reports, benchmark SVG/JSON, environment freeze, run metadata and SHA-256 manifest. GitHub retains them until 2027-03-03.
- Stage 5 is limited to two PDB protein SEQRES records; the other A–N domains are not claimed as biologically validated. Stage 6 does not support a speed-superiority claim.
- Stage 7 reproducibility evidence is recorded for these commits, but Stage 7 remains partial: no immutable tag/release or DOI archive exists, post-tag verification is pending, and a separate second-environment rerun is not evidenced. Actions artifacts expire 2027-03-03.

Detailed scope and evidence map: [Stage 3–7 completion evidence](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md).