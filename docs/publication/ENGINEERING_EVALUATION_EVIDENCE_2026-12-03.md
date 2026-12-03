# Engineering evaluation evidence — 2026-12-03

## User-reported Termux run

**Branch:** `publication/software-paper-prep`  
**Evaluated commit:** `eaa695aee892af1419c19266d6b3dc09bddb7079`  
**Evaluation type:** engineering tests only  
**Scientific validation:** not performed

| Profile | Result |
|---|---|
| Focused A–N domains | 14/14 domains passed |
| Full repository suite | 981 passed, 0 failed, 13 skipped |
| Galaxy adapter tests | 13 passed |

Repository report:

- Path: `artifacts/publication-evaluation/repository-tests.json`
- SHA-256: `aa6c1c158014286b9fec85251ed04bfbbba680af10937520bc8e798d72d072fc`

Focused domain report:

- Path: `artifacts/publication-evaluation/domain-evaluation.json`
- SHA-256: `91b34d586987213e74a26e42cf242bd69765cc47c3b793c6198a18bf4dfaaf88`

The run was reported by the user from Termux after pulling the Galaxy download
compatibility fix. The 13 skips were caused by optional scientific packages not
installed in that Termux environment. Preserve the original JSON reports as
primary evidence; this Markdown summary is a human-readable index, not a substitute
for the raw reports.

## Environment metadata still to attach

The exact Python patch version, package lock/freeze, Android build, device model,
CPU details, and dirty-tree status should be captured from the original report or
a rerun. Do not infer them from this summary.

## Claim boundary

These results support engineering test execution on the reported Termux
environment. They do not establish independent scientific validity, clinical
performance, security certification, or production readiness.
