# Molecularis publication package

This directory contains the first software-paper scope, manuscript draft, contribution/evidence matrix, demonstration protocol, standalone script plan and release/preprint checklist.

**Status:** preparation only. No manuscript has been submitted, peer-reviewed or published; no immutable software archive/DOI has been created.

Start with [the repository implementation audit](../REPOSITORY_IMPLEMENTATION_AUDIT.md), then review [paper scope](PAPER_SCOPE.md), [contribution matrix](CONTRIBUTION_MATRIX.md), [demonstration protocol](DEMONSTRATION_PROTOCOL.md), [standalone demo plan](STANDALONE_DEMO_SCRIPT_PLAN.md), [manuscript draft](MANUSCRIPT_DRAFT.md) and [release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md).

Plans, repository size, CI success and synthetic mathematical examples are not independent scientific validation.

## Executable demonstration scripts

- [Sequence service demo](../../scripts/publication/demo_sequence.py) — implemented; the repository owner reported a successful Termux run on 2026-12-03.
- [First-order Kinetics demo](../../scripts/publication/demo_kinetics.py) — implemented; local execution and measured convergence output are pending.

Run from the repository root with `PYTHONPATH=python`; pass the exact checkout SHA with `--commit`. Do not describe the Kinetics results as measured until the script has been run and its JSON output archived.
