# Optional scientific test profile

## Why 13 tests were skipped locally

The 2026-12-03 Termux repository run reported 981 passed and 13 skipped. The
skip reasons were missing optional packages, not unimplemented core test cases:

| Optional package | Skipped tests | Extra |
|---|---:|---|
| RDKit | 8 | `chemistry` |
| Biopython | 1 | `sequence` |
| Biotite | 1 | `sequence` |
| pysam / htslib | 1 | `genomics` |
| parasail | 1 | `sequence` |
| PyTorch | 1 | `model` |

These libraries are intentionally optional because they include native binaries,
large machine-learning runtimes, or platform-specific components. Making them
mandatory for every installation would harm the offline-first and Android/Termux
deployment goal.

## Supported verification strategy

- Keep the minimal/core installation lightweight.
- Run the complete optional-adapter matrix on a supported Linux x86_64 CI runner.
- Install all relevant extras together in one integration job, then assert every
  optional package imports before running the full test suite.
- Keep separate per-extra CI jobs to identify which adapter introduced a failure.
- On Termux, report unavailable optional engines as skipped/unavailable; do not
  replace real scientific libraries with fake modules or weaken the tests.

The combined CI job installs `.[dev,model,sequence,genomics,chemistry]`, checks
RDKit, Biopython, Biotite, pysam, parasail and PyTorch imports, runs the repository
evaluation, and archives the JSON report and benchmark outputs.

## Remaining limitations

A CI test pass proves that the adapter contracts execute in the pinned CI
environment. It does not mean every optional library is supported on Android,
nor does it constitute independent scientific validation.
