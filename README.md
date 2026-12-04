# Molecularis

> **Software-only release scope.** Molecularis is a Python scientific-computing workbench. Passing software tests does not establish scientific validity. This project does not claim general biological or clinical validation, diagnostic capability, medical readiness, security certification or performance superiority. Engineering evidence records `scientific_validation: false`.

<p align="center">
  <img src="Assets/Molecularis%20Guilloche%20Logo.svg" alt="Molecularis — AssayFlux" width="340">
</p>

<p align="center">
  <a href="https://github.com/AssayFlux/Molecularis/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/AssayFlux/Molecularis/ci.yml?branch=Publication%2FSoftware%2F001&style=flat-square&label=CI" alt="CI"></a>
  <a href="https://github.com/AssayFlux/Molecularis/blob/Publication%2FSoftware%2F001/LICENSE"><img src="https://img.shields.io/github/license/AssayFlux/Molecularis?style=flat-square" alt="License"></a>
  <a href="https://github.com/AssayFlux/Molecularis/commits/Publication%2FSoftware%2F001"><img src="https://img.shields.io/github/last-commit/AssayFlux/Molecularis/Publication%2FSoftware%2F001?style=flat-square" alt="Last commit"></a>
  <a href="https://github.com/AssayFlux/Molecularis/issues"><img src="https://img.shields.io/github/issues/AssayFlux/Molecularis?style=flat-square" alt="Issues"></a>
</p>

## Overview

**Molecularis** is a modular Python workbench for computational biology and molecular-science workflows. It brings domain services together through shared typed contracts, capability registration, a Rulebook-governed local execution runtime and provenance-bearing artifacts.

The repository organizes fourteen service areas (A–N):

| Service | Focus |
|---|---|
| A · Molecular | Molecular representations and graph operations |
| B · Sequence | Sequence parsing, transformation and alignment |
| C · Structure | Structural representations and analysis |
| D · Chemistry | Chemical representations and chemistry adapters |
| E · Protein | Protein sequence and protein-science operations |
| F · Genomics | Read, alignment and variant-oriented workflows |
| G · DNA/RNA | Nucleic-acid sequence operations |
| H · Simulation | Simulation-oriented execution contracts |
| I · Kinetics | Reaction networks and numerical integration |
| J · Omics | Feature matrices and exploratory analysis |
| K · Phylogeny | Distance and tree-building workflows |
| L · Pharmacogenomics | Conservative allele-resource matching |
| M · Cohorts | Synthetic cohort operations and summaries |
| N · Workflows | DAG orchestration and reproducible execution |

These are software service areas, not fourteen scientifically accepted or clinically validated capabilities. Some operations require optional Python packages, local executables or user-supplied reference data.

## Requirements and installation

- Python **3.10 or newer**.
- Core installation declares **no mandatory runtime dependencies**.
- Optional scientific integrations are installed separately through extras.

Create an environment and install the core package:

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install --upgrade pip
python -m pip install .
molecularis doctor
```

For development and tests:

```bash
python -m pip install -e ".[dev]"
pytest -ra
ruff check --select E9,F python scripts tests
```

### Optional integrations

Install only the profiles needed by your workflow:

| Extra | Main integration |
|---|---|
| `agentics` | JSON Schema validation |
| `model` | PyTorch |
| `docking` | AutoDock Vina |
| `md` | OpenMM |
| `sequence` | Biopython, Biotite and Parasail |
| `genomics` | pysam / HTSlib interface |
| `chemistry` | RDKit |

Example:

```bash
python -m pip install ".[sequence]"
python -m pip install ".[chemistry]"
```

To install every declared optional profile for broad integration testing:

```bash
python -m pip install -e ".[dev,agentics,model,docking,md,sequence,genomics,chemistry]"
```

Optional packages retain their own licenses and notices. Molecularis does not relicense them under Apache-2.0. Some integrations also depend on platform-specific native components or external executables; installing a Python extra alone does not guarantee that every external tool is configured.

## Molecularis Terminal

The `molecularis` command starts the local workbench.

```bash
molecularis doctor
molecularis services
molecularis list
molecularis testlab
molecularis shell
```

Use `molecularis list --service sequence` to inspect a service's registered capabilities and `molecularis show <capability-id>` to inspect one contract. A capability can be executed with a JSON input object:

```bash
molecularis run <capability-id> --input '{"input_name": "value"}'
```

The required input fields are capability-specific; inspect the capability contract before running it. The default workspace is `.molecularis-workspace` and the default per-operation wall-time budget is 30 seconds. See [Molecularis Terminal documentation](docs/MOLECULARIS_TERMINAL.md).

## Architecture and documentation

- [Repository implementation audit](docs/REPOSITORY_IMPLEMENTATION_AUDIT.md)
- [Service status](docs/SERVICE_STATUS.md)
- [Core/MSDE architecture](CORE/data-engine/README.md)
- [Agentics engine](services/ai/ENGINE.md)
- [Scientific validation standard](docs/SCIENTIFIC_VALIDATION_STANDARD.md)
- [Testing and CI strategy](docs/TEST_AND_CI_STRATEGY.md)
- [Operations and recovery](docs/OPERATIONS_AND_RECOVERY.md)
- [Security policy](SECURITY.md)
- [SBOM generation and limits](sbom/README.md)
- [Changelog](CHANGELOG.md)
- [Contribution guide](CONTRIBUTING.md)

## Engineering verification

The documentation-frozen publication candidate is commit `0a244a6ffbe458f2fe9a8481037fb58162fb11c3` on `Publication/Software/001`:

- [Engine CI run #47276975942](https://github.com/AssayFlux/Molecularis/actions/runs/47276975942): **14/14 jobs passed**, including package build, seven optional profiles, Python 3.10–3.12 compatibility and Node 22 worker tests.
- [Independent Ubuntu 24.04 / Python 3.12 reproduction #47276975981](https://github.com/AssayFlux/Molecularis/actions/runs/47276975981): passed on the same commit.
- The code-level evaluation at checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`: 1,032 repository tests passed, zero skipped; 162 focused A–N/reference checks passed; measured coverage 83.34%.
- All seven optional-profile installation/test jobs and strict vulnerability-audit steps passed on the documentation-frozen commit.
- Core install and CLI smoke checks passed on Python 3.10, 3.11 and 3.12; Node 22 remote worker contract tests passed.
- The latest CI run built the wheel, sdist and curated software-only archive. Its archive is retained as a temporary Actions artifact, not yet an immutable release attachment.
- The declared-dependency SPDX artifact contains 27 package records; license fields are `NOASSERTION`, not legal clearance.

The latest documentation-frozen commit reran CI and independent reproduction after the branch-policy edits. Earlier code-level test counts and coverage are explicitly tied to their tested code checkpoint; do not present them as newly measured at the documentation-only commit.

These results are engineering evidence, not broad scientific validation. The independent runner and synthetic/reference tests establish only their stated software behaviours, fixtures and tolerances. CI metadata records `scientific_validation: false`. GitHub Actions artifacts are temporary evidence, not a persistent DOI archive.

## Performance and limitations

A documented synthetic DNA global-alignment comparison found Molecularis slower than Biopython PairwiseAligner on the tested workload. The benchmark is deliberately retained as a limitation, not a speed claim. See the [benchmark protocol](docs/publication/COMPARATIVE_BENCHMARK_PROTOCOL.md) and [measured chart](docs/publication/sequence-alignment-baseline-2026-12-03.svg).

Successful execution, a passing test, a generated candidate or a service registration does not establish that a biological interpretation is correct, a molecule is stable, a prediction is experimentally reproducible or a workflow is suitable for medical use. P0 platform/security acceptance and broad scientific validation remain separate future work.

## Software release preparation

This branch is being prepared for a **software-only** release. No manuscript, preprint or journal submission is part of this release. The repository default remains `CORE`; this publication branch is intentionally separate and will not be merged as part of this release preparation. See:

- [Software release preparation index](docs/publication/README.md)
- [Deep audit — 2026-12-04](docs/publication/DEEP_AUDIT_2026-12-04.md)
- [Release checklist](docs/publication/RELEASE_AND_PREPRINT_CHECKLIST.md)
- [Dependency and third-party license review](docs/publication/DEPENDENCY_LICENSE_REVIEW.md)
- [Zenodo software archive guide](docs/publication/ZENODO_DOI_DEPOSIT_GUIDE.md)
- [Fixture provenance](validation/fixtures/README.md)

No immutable `v0.1.0` tag, GitHub Release, Zenodo deposit or DOI is claimed until those steps are completed and independently verified.

## Citation

Please cite the software using [CITATION.cff](CITATION.cff). Cite the upstream methods, libraries and reference datasets used by your particular workflow as well.

## License

Project-authored Molecularis source is offered under [Apache License 2.0](LICENSE). Third-party software, datasets, model weights, reference data, trademarks and other external material may have separate terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the [dependency review](docs/publication/DEPENDENCY_LICENSE_REVIEW.md).
