# Third-party dependency license review — preliminary inventory

**Review date:** 2026-12-04  
**Scope:** dependency declarations in `pyproject.toml` and the captured publication CI environment.  
**Status:** preliminary technical inventory only; not legal advice and not a release clearance.

## Project dependency structure

The project declares no mandatory core runtime dependencies (`dependencies = []`). Scientific libraries are declared in optional extras, and development/test packages are separate. The CI SBOM is a runner-environment inventory, not a list of files bundled into the Molecularis source archive: it contains operating-system packages as well as Python distributions. A dependency being installed in CI does not mean its code is copied into or redistributed with Molecularis.

## Direct optional dependencies

| Package | Declared extra | Version in CI #960 freeze | Preliminary upstream license evidence | Follow-up |
|---|---|---:|---|---|
| PyTorch (`torch`) | model | 2.15.0 | PyPI reports a multi-license expression including Apache-2.0, BSD-2-Clause, BSD-3-Clause, BSL-1.0, ISC, MIT and Zlib. | Inspect exact wheel/source distribution license files and bundled third-party notices for the selected platform. |
| jsonschema (+ format extras) | agentics, dev | 4.26.0 | CI metadata indicates MIT; verify the tagged upstream source and the extra-format dependencies. | Record all transitive packages introduced by `[format]`. |
| AutoDock Vina (`vina`) | docking | Not present in CI #955 freeze | Official Vina documentation and its LICENSE identify Apache License 2.0. | Test/install the pinned 1.2.7 package in an isolated environment and capture its actual dependency closure and notices. |
| OpenMM (`openmm`) | md | Not present in CI #955 freeze | Upstream documents multiple licenses: API/reference/CPU portions under MIT; CUDA/OpenCL platform portions under LGPL, with additional component-specific terms. | Review the exact 8.6.1 wheel/source package, platform selected and included license files; do not summarize the whole package as MIT-only. |
| Biopython | sequence | 1.88 | Upstream uses the Biopython License Agreement; some files are dual-licensed under that agreement or BSD-3-Clause. | Review the exact modules used, their file headers and required copyright/permission notices. |
| Biotite | sequence | 1.6.0 | Upstream repository identifies BSD-3-Clause. | Preserve upstream copyright and license notices if redistributed. |
| Parasail | sequence | 1.3.4 | CI distribution metadata says BSD, but the SBOM does not express a normalized SPDX identifier. | Verify exact upstream LICENSE and normalize the correct SPDX expression. |
| pysam | genomics | 0.24.1 | PyPI identifies MIT for 0.24.1. | Review bundled HTSlib/samtools-related components and their notices in the actual wheel/sdist. |
| RDKit | chemistry | 2026.9.3 | PyPI identifies BSD-3-Clause for this distribution version. | Review the exact distribution's third-party notices and bundled native components. |

## Evidence and limitations

- The current project metadata declares `dependencies = []`; all listed scientific dependencies are optional extras, with development/test tools in `dev`.
- The CI #955 all-extras freeze records PyTorch 2.15.0, jsonschema 4.26.0, Biopython 1.88, Biotite 1.6.0, Parasail 1.3.4, pysam 0.24.1 and RDKit 2026.9.3. Vina 1.2.7 and OpenMM 8.6.1 are declared but were not present in that captured freeze.
- The latest downloaded environment SPDX document from CI #960 contains 1,310 package records. All records have `licenseDeclared: NOASSERTION` and `licenseConcluded: NOASSERTION`. Some package `sourceInfo` fields contain unverified distribution metadata; they are not SPDX conclusions and must not be treated as legal clearance.
- The separate checked-in source SBOM has 29 entries, 28 `NOASSERTION` and one Biopython-specific `LicenseRef`.
- The publication CI environment includes system packages and build/test tools that are not necessarily distributed with Molecularis. A release-specific SBOM must be generated from the actual release archive and each supported installation profile, not inferred from the whole runner image.
- The author confirmed ownership or permission for Molecularis-authored source contributions and included materials under the intended Apache-2.0 terms on 2026-12-04. This does not grant rights to third-party software, datasets, models, examples, logos, trademarks or other external materials.

## Required closure actions

1. Generate separate SBOMs for the source archive, core install, each optional extra and any distributable binary/wheel.
2. Pin and install each optional extra in a clean environment; Vina and OpenMM need explicit runs because they were absent from CI #955's captured freeze.
3. Verify each direct and transitive dependency against its exact version's upstream license file, package contents, bundled native libraries and notices. Normalize SPDX identifiers only after source verification.
4. Review the Biopython License Agreement and module-level dual-license exceptions; review OpenMM's MIT/LGPL component boundaries and platform-specific terms.
5. Audit datasets, model weights, examples, PDB fixtures, external adapters and any copied snippets independently, including source, attribution, redistribution and usage restrictions.
6. Produce a release NOTICE/third-party attribution bundle where required and verify that the actual release archive contains the required texts.
7. Obtain qualified legal review if there is uncertainty about compatibility or obligations before declaring the Apache-2.0 release cleared.

**Release gate:** remains OPEN. Do not create or publish the immutable release until these actions are completed and the release-specific inventory is reviewed.


## Latest environment inventory (CI #960)

The CI #960 environment SPDX archive has SHA-256 `aee406b662c498190015dc813963b183a1a1f7c08872b5c7dc1f151e80b9d7ac`. It contains 1,310 package records, all with `licenseDeclared: NOASSERTION` and `licenseConcluded: NOASSERTION`. This confirms the inventory is still not a legal license determination. The runner image includes OS/runtime and Python distributions; release-specific SBOMs and exact package/source/license inspection remain required.


## Upstream source references reviewed (2026-12-04)

- AutoDock Vina upstream license page: https://vina.scripps.edu/license/ — Apache-2.0 terms are published upstream. The exact 1.2.7 distribution and its dependency closure still need inspection.
- OpenMM upstream license inventory: https://github.com/openmm/openmm/blob/master/docs-source/licenses/Licenses.txt — API/reference/CPU portions use MIT; CUDA/OpenCL platform portions use LGPL. The selected wheel/platform and exact included components must be checked.
- Biopython upstream license: https://github.com/biopython/biopython/blob/master/LICENSE.rst — default Biopython License Agreement, with some files dual-licensed under BSD-3-Clause. File-level module review remains necessary.
- PyTorch distribution metadata exposes a multi-license expression; inspect the exact platform wheel's license files and bundled third-party notices rather than assuming a single project-wide license.
- RDKit, pysam, Biotite and Parasail require exact-version archive and native-library notice inspection before any redistribution claim.

## Distribution boundary clarified

The intended Molecularis core source/wheel contains project-authored Python package code and metadata; optional scientific dependencies are declared as install extras and are resolved/installed separately by the package installer. The project does not intentionally vendor those dependencies into the core wheel. This statement must be verified against the actual built sdist and wheel file lists before release. If the archive includes copied fixtures, third-party code, native binaries, model files or datasets, those items need a separate rights decision and appropriate notices.

**Status remains OPEN:** this technical inventory and `THIRD_PARTY_NOTICES.md` do not constitute legal clearance. A release-specific archive/SBOM and exact optional-extra resolution review are still required.


## Public PDB fixture provenance

The repository's 1CRN/1UBQ SEQRES references and prepared 1IEP PDBQT fixtures are documented in [validation/fixtures/README.md](../../validation/fixtures/README.md). RCSB PDB's current usage policy states that PDB archive data files are available under CC0 1.0 Universal and encourages attribution to original structure authors: https://www.rcsb.org/pages/usage-policy. The 1IEP entry identifies the C-Abl kinase domain / STI-571 complex: https://www.rcsb.org/structure/1IEP. The PDBQT conversion/protonation toolchain for the checked-in derived fixtures was not recoverable, so reproducibility of that preparation is not claimed.


## Final optional-profile verification — 2026-12-04

Engine CI [#47262221823](https://github.com/AssayFlux/Molecularis/actions/runs/47262221823) passed all 13 jobs on commit `ed091785edc4fd2c39e92ba581fceac8f9fb5d17`. The independent Ubuntu 24.04 / Python 3.12 reproduction [#47262221872](https://github.com/AssayFlux/Molecularis/actions/runs/47262221872) passed on the same commit.

All seven optional profiles installed and passed their tests and `pip-audit --strict` checks. The per-profile inventories recorded these direct versions:

| Extra | Verified direct package(s) |
|---|---|
| agentics | jsonschema 4.26.0 |
| model | PyTorch 2.15.0 |
| docking | Vina 1.2.7 |
| md | OpenMM 8.6.1 |
| sequence | Biopython 1.88, Biotite 1.6.0, Parasail 1.3.4 |
| genomics | pysam 0.24.1 |
| chemistry | RDKit 2026.9.3 |

The environment SPDX inventories contain 1,293–1,319 package records per profile, including native OS packages. Every record retains `licenseConcluded: NOASSERTION`; package metadata hints are not license determinations. These artifacts establish installed package/version closure and vulnerability-scan results, not legal clearance. The core wheel and sdist contain no optional dependency code; the optional packages are installed separately by users.

The final strict all-extras evaluator passed 1,032 repository tests with zero skips, 162 focused A–N/reference checks and 83% coverage. The independent runner passed 1,032 tests, 17 analytic/reference checks, seven reference scripts and three clean-checkout demonstrations. Core package install/CLI smoke tests passed on Python 3.10, 3.11 and 3.12.
