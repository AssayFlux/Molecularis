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

The published **0.1.0** software release is available from the [GitHub release page](https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0). Its immutable tag `Software-v0.1.0` points to commit `7451ef55952a44852fda24bd7cc43568948c7b7f`; the release includes the curated ZIP with SHA-256 `bc62f7f738aed72e35f542ea99beb7669aa035e72aa7a31c93db93c1c9d0c01e`.

Engineering evidence for that exact commit:
- [Engine CI #47279275127](https://github.com/AssayFlux/Molecularis/actions/runs/47279275127): **14/14 jobs successful**.
- [Independent Ubuntu 24.04 / Python 3.12 reproduction #47279275075](https://github.com/AssayFlux/Molecularis/actions/runs/47279275075): successful.
- Earlier code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`: 1,032 repository tests passed with zero skips; 162 focused A–N/reference checks passed; measured coverage 83.34%. These metrics belong to that code checkpoint, not the later documentation-only commit.
- All seven optional-profile install/test jobs and strict vulnerability-audit steps passed in the final Engine CI.
- Core install and CLI smoke checks passed on Python 3.10, 3.11 and 3.12; Node 22 remote worker contract tests passed.

A documentation-correction patch release, **0.1.1**, is being prepared on `Publication/Software/001`. It updates post-release status documentation and adds tag-triggered CI; it does not claim new scientific validation. Do not use its archive until the new candidate's CI and checksum checks pass.

These results are engineering evidence, not broad scientific validation. CI metadata records `scientific_validation: false`. The SBOM license fields `NOASSERTION` are not legal clearance.
## Performance and limitations

A documented synthetic DNA global-alignment comparison found Molecularis slower than Biopython PairwiseAligner on the tested workload. The benchmark is deliberately retained as a limitation, not a speed claim. See the [benchmark protocol](docs/publication/COMPARATIVE_BENCHMARK_PROTOCOL.md) and [measured chart](docs/publication/sequence-alignment-baseline-2026-12-03.svg).

Successful execution, a passing test, a generated candidate or a service registration does not establish that a biological interpretation is correct, a molecule is stable, a prediction is experimentally reproducible or a workflow is suitable for medical use. P0 platform/security acceptance and broad scientific validation remain separate future work.

## Software release status

- **Published:** Molecularis 0.1.0 — [GitHub Release](https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0), tag `Software-v0.1.0`, commit `7451ef55952a44852fda24bd7cc43568948c7b7f`.
- **Published asset:** `molecularis-software-release-0.1.0.zip`; SHA-256 `bc62f7f738aed72e35f542ea99beb7669aa035e72aa7a31c93db93c1c9d0c01e`.
- **In preparation:** 0.1.1 documentation-correction patch. It must receive its own successful CI run, immutable `Software-v0.1.1` tag and separate GitHub Release. Do not overwrite or move the 0.1.0 tag.
- **Not yet completed:** Zenodo deposit and DOI. No DOI is claimed.
- **Legacy tag:** `v0.1.0` still points to CORE commit `67cba00051aafbc21d026c20ef90eb681130474d`; it is not the software publication tag.

The repository default remains `CORE`; `Publication/Software/001` remains separate and is not merged into CORE. See the [publication preparation index](docs/publication/README.md), [release checklist](docs/publication/RELEASE_AND_PREPRINT_CHECKLIST.md), [Zenodo deposit guide](docs/publication/ZENODO_DOI_DEPOSIT_GUIDE.md), and [dependency review](docs/publication/DEPENDENCY_LICENSE_REVIEW.md). No manuscript, preprint or journal submission is part of this software-only release.
## Citation

Please cite the software using [CITATION.cff](CITATION.cff). Cite the upstream methods, libraries and reference datasets used by your particular workflow as well.

## License

Project-authored Molecularis source is offered under [Apache License 2.0](LICENSE). Third-party software, datasets, model weights, reference data, trademarks and other external material may have separate terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the [dependency review](docs/publication/DEPENDENCY_LICENSE_REVIEW.md).
