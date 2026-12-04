# Molecularis 0.1.0 — software-only release

Molecularis is a modular Python scientific-computing workbench for computational biology and molecular-science workflows.

## Scope

This is a software-only release. It provides a Python package with a dependency-free core and separately installable optional scientific integrations. It does not claim general biological or clinical validation, diagnostic capability, medical readiness, security certification or performance superiority. The recorded scientific-validation status remains `false`.

## Installation

Python 3.10 or newer:

```bash
python -m pip install ./molecularis_workbench-0.1.0-py3-none-any.whl
molecularis doctor
```

Install optional integrations only as needed:

```bash
python -m pip install "./molecularis_workbench-0.1.0-py3-none-any.whl[sequence]"
```

Available extras: `agentics`, `model`, `docking`, `md`, `sequence`, `genomics`, and `chemistry`. Optional packages retain their own licenses and notices; they are not relicensed by Molecularis.

## Verification

- Engine CI: 14/14 jobs passed on the documentation-frozen publication candidate.
- Independent Ubuntu 24.04 / Python 3.12 reproduction passed on the same candidate.
- Code-level checkpoint: 1,032 tests passed, zero skipped; 162 focused A–N/reference checks passed; measured coverage 83.34%.
- Python 3.10–3.12 core install/CLI checks and Node 22 worker contract tests passed.
- All seven optional-profile installation/test and strict vulnerability-audit jobs passed.

The test counts and coverage are tied to the cited code checkpoint in the repository README; they are not represented as newly measured on a documentation-only commit.

## Known limitations

- Engineering tests and bounded reference checks do not establish broad scientific validity.
- A documented synthetic sequence-alignment comparison found Molecularis slower than Biopython PairwiseAligner on the tested workload.
- Some optional integrations require native libraries, external executables, platform-specific support or user-provided reference data.
- Optional dependency licenses and notices remain applicable.

## Files

The release should attach the wheel, source distribution and curated software-only ZIP produced by the successful CI run for the exact release tag. Verify the ZIP's `SHA256SUMS` before redistribution. Do not attach a bundle built from a different commit.

## Citation and license

See `CITATION.cff`, `LICENSE` and `THIRD_PARTY_NOTICES.md` in the source archive. Cite upstream methods, software and reference datasets used in individual workflows as appropriate.
