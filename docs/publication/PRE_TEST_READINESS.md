> **Historical / deferred research note.** This document is retained for context and is not authoritative for the current software-only release. No manuscript, preprint or journal submission is in scope now. Use [the current software release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md) and [release preparation index](README.md) for current status.

# A–N evaluation pre-test readiness report

**Date:** 2026-12-03  
**Branch:** \`publication/software-paper-prep\`  
**Runner implementation commit:** \`789e15d075e42cea8f23ebfde938c043861d2cfc\`  
**Scope:** readiness of the automated engineering test runner, not test outcomes.

## Readiness checklist

| Item | Status | Evidence / boundary |
|---|---|---|
| A–N focused test mapping | Implemented | Fourteen canonical service test modules mapped in runner |
| Focused runner profile | Implemented | Default profile; one pytest process per domain |
| Full repository test profile | Implemented | \`--profile repository\` runs \`pytest -q tests/\` |
| Domain selection | Implemented | Repeat \`--domain LETTER\` in focused profile |
| Fail-fast | Implemented | \`--fail-fast\` |
| Commit pinning | Implemented | \`--expected-commit SHA\` |
| Environment and Git metadata | Implemented | Python/platform, commit, branch and dirty state |
| Failure/preflight report | Implemented | JSON emitted for pytest/preflight failure |
| Per-suite output and exit status | Implemented | stdout/stderr, parsed counts, duration and exit code |
| Report integrity digest | Implemented | SHA-256 printed after report write |
| Extended per-domain test inventory | Not yet implemented | Requires verified test-to-domain mapping |
| Shared-platform category-specific report | Not yet implemented | Full suite runs all tests but does not classify categories |
| Separate cross-domain integration profile | Not yet implemented | Must map exact integration tests and semantic boundaries |
| Benchmark execution/reporting | Not implemented in this runner | Existing benchmarks need a separate controlled protocol |
| Scientific reference validation | Not implemented | Independent references and specialist review required |
| Test execution on this runner commit | Not tested | Must be run from Termux after pulling latest branch |
| Exact-commit CI evidence | Pending | Workflow must execute against frozen publication commit |

## Pre-test commands

From the existing checkout:

\`\`\`bash
cd ~/projects/Molecularis
git fetch origin
git switch publication/software-paper-prep
git pull --ff-only origin publication/software-paper-prep
git rev-parse HEAD
git status --short
python -m pip install -e ".[dev]"
\`\`\`

Run focused A–N:

\`\`\`bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py
\`\`\`

Run the full repository suite afterward (separate report path recommended):

\`\`\`bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py --profile repository --output artifacts/publication-evaluation/repository-tests.json
\`\`\`

Do not run both simultaneously. Preserve each JSON report and its printed SHA-256.

## Decision

The runner is ready for an initial focused A–N engineering test and a separate full repository test run. The entire evaluation programme is not complete: extended domain coverage, labelled shared-platform/integration analysis, benchmarks, exact-commit CI and independent scientific validation remain open. No test pass is asserted here.
