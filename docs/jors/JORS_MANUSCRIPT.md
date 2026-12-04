# Molecularis: A Modular Python Workbench for Molecular and Life-Science Workflows

**Article type:** Software Metapaper  
**Paper Authors:** Md Safarujjaman ([ORCID: 0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X))  
**Paper Author Roles and Affiliations:** Software development, project maintenance and documentation — Independent Researcher.  
**Corresponding author:** Md Safarujjaman (assayflux@gmail.com)

## Abstract

Molecularis is an open-source Python workbench for composing molecular and life-science workflows. Fourteen service areas share typed contracts, a capability registry, a local Rulebook-governed runtime and provenance-bearing artifacts. The core package supports Python 3.10 or newer without mandatory runtime dependencies; optional integrations connect established scientific tools. Version 0.1.0 is available on GitHub and PyPI under Apache-2.0 and archived in Zenodo (DOI: 10.5281/zenodo.24818428). Automated tests and clean-runner demonstrations provide engineering evidence, not broad scientific, biological, clinical or security validation. Molecularis provides a reusable foundation for inspectable computational workflows. It is intended for researchers building transparent, extensible workflows across scientific domains.

**Keywords:** research software; reproducible computing; computational biology; scientific workflows; software provenance; Python; modular architecture

## (1) Overview

### Introduction

Computational research often combines tools developed for distinct scientific domains. Each tool may expose its own data structures, command-line conventions, dependency requirements and logging practices. Connecting these tools can create fragile scripts in which assumptions about input types, execution order and provenance are implicit. Reproducible computational research therefore depends not only on preserving source code, but also on documenting computational environments, inputs, outputs and the transformations linking them (1, 2).

Molecularis addresses this software-engineering problem for molecular and life-science workflows. It is explicitly designed to support reproducible research; it is not presented as a validated scientific model, a replacement for specialist domain packages or an autonomous discovery system. Its contribution is a common execution and artifact framework through which bounded domain operations can be registered, invoked and inspected.

The project contains fourteen service areas: Molecular, Sequence, Structure, Chemistry, Protein, Genomics, DNA/RNA, Simulation, Kinetics, Omics, Phylogeny, Pharmacogenomics, Cohorts and Workflows. These areas have differing levels of implementation and external integration. Their inclusion in the architecture does not mean that every planned capability is complete or independently validated.

Molecularis complements specialised software rather than attempting to reproduce all of its functionality. Biopython provides established data structures and algorithms for computational molecular biology (3), while SciPy provides a broad collection of numerical algorithms (4). Molecularis has a different emphasis: it supplies shared contracts, execution governance and artifact lineage around selected operations, and may call these specialist packages through optional integrations. It is therefore an orchestration and provenance layer for bounded workflows, not a replacement for the underlying scientific libraries; algorithms and reference methods remain attributable to their original implementations and literature.

### Implementation and architecture

Molecularis is implemented in Python. The supported core installation requires Python 3.10 or newer and declares no mandatory runtime dependencies. The Python import package and command-line entry point are both `molecularis`. The distribution is published on the Python Package Index (PyPI) as `Molecularis`, version 0.1.0. It can be installed with:

```bash
python -m pip install Molecularis==0.1.0
molecularis doctor
molecularis services
```

The version-specific source archive is associated with the immutable `Software-v0.1.0` GitHub release and the author-confirmed Zenodo DOI https://doi.org/10.5281/zenodo.24818428. The deposited Zenodo file's byte-level identity relative to the GitHub release ZIP remains a separate archive-integrity check.

Development installation and tests are documented in the repository README. Optional extras are provided for Agentics/schema validation, machine-learning integration, docking, molecular dynamics, sequence analysis, genomics and chemistry. These extras are installed separately; they are not mandatory components of the core package. External executables, reference datasets and model weights may require separate installation and licensing.

The architecture has four principal elements. First, domain services expose typed input and output contracts and register named capabilities. Second, a capability registry provides a discoverable catalogue of available operations and their requirements. Third, a local execution runtime applies Rulebook checks around operations, including input validation and bounded execution policies. Fourth, an artifact store records content-addressed outputs and associated metadata, including hashes and parent-artifact lineage. The design aims to make data movement and execution history inspectable instead of relying exclusively on transient in-memory objects or informal script conventions.

A Rulebook is an executable set of checks associated with an operation. It is not a substitute for scientific peer review or domain-expert judgement. Similarly, an artifact digest establishes byte-level identity, not the scientific correctness of the artifact's interpretation. The runtime is a local Python reference implementation; Molecularis does not claim a production-grade distributed execution service or complete operating-system sandbox.

The fourteen service areas cover a deliberately bounded range of tasks. Examples include molecular graph representation; sequence parsing, transformation and alignment; structure parsing and geometric analysis; explicit chemical graph operations; genomic and omics data handling; reaction-network simulation; phylogenetic distance and tree operations; pharmacogenomic resource matching; synthetic cohort summaries; and workflow DAG execution. Some services connect to optional external packages or executables. The detailed service documentation identifies each supported operation, dependencies and exclusions.

### Quality control

Quality control combines automated tests, schema and registry checks, static checks, package-build tests, optional-dependency jobs and clean-runner demonstrations. On the immutable `Software-v0.1.0` release commit (`7451ef55952a44852fda24bd7cc43568948c7b7f`), the Engine CI workflow completed 14 of 14 jobs successfully and the independent Ubuntu 24.04 / Python 3.12 clean-runner reproduction completed successfully. An earlier JORS preparation branch head `fb45f7ed726bf65021190c85f44bcfd1ed6e6e35` was also checked directly: Engine CI run [47334595374](https://github.com/AssayFlux/Molecularis/actions/runs/47334595374) completed successfully with all 14 jobs passing, and independent Ubuntu 24.04 / Python 3.12 reproduction run [47334595359](https://github.com/AssayFlux/Molecularis/actions/runs/47334595359) completed successfully. These runs are tied to that exact earlier JORS branch head; subsequent changes to manuscript and submission documentation require a fresh branch-head CI/reproduction run before submission. The author confirms that the Zenodo DOI https://doi.org/10.5281/zenodo.24818428 is verified. The DOI identifies the software record; byte-for-byte identity of the deposited file and the GitHub release ZIP remains a separate integrity check. These records support engineering reproducibility claims only and should not be interpreted as scientific validation.

The demonstration protocol includes a synthetic DNA sequence workflow that exercises artifact round-tripping and registered Sequence operations; an idealised first-order reaction A → B evaluated with a fixed-step fourth-order Runge–Kutta method and compared with its closed-form solution; and two synthetic cross-service artifact handoffs. The kinetics example checks numerical error and mass balance for the stated model. The cross-service examples check typed artifact contracts and provenance continuity. They do not establish biological validity, gene function, experimental kinetic accuracy or the correctness of caller-supplied scientific interpretations.

The repository also includes unit and integration tests, schema validation, benchmark smoke programs and optional integration tests. The exact test results and environment records are published with the corresponding workflow runs. Historical test counts from other commits are not reported here as if they belonged to the immutable release commit.

Important limitations remain. The service implementations have not all undergone independent domain-expert review or broad comparison against experimental truth sets. Platform-wide P0 security and operational acceptance remains open. In particular, the local runtime should not be treated as an adversarial-code sandbox, and the project does not claim clinical readiness, diagnostic use, patient-data privacy certification or validated biological prediction. Performance is workload-dependent; the project retains a documented sequence-alignment benchmark in which its implementation was slower than the specialised Biopython reference for the tested workload.

## (2) Availability

**Operating system:** Linux is verified in continuous integration (Ubuntu 24.04). Windows and macOS compatibility have not been independently verified for this release.

**Programming language:** Python 3.10 or newer. The repository also contains a separately tested Node.js worker component; Node.js is not required for the core Python installation.

**Additional system requirements:** A standard computer capable of running a supported Python interpreter. No fixed minimum RAM, storage or processor specification has been established. Requirements depend on the selected service, input size and optional integrations. GPU acceleration is not required for the core package.

**Dependencies:** The core package declares no mandatory runtime dependencies. Optional extras and their declared constraints are: `agentics` — `jsonschema[format]>=4.23,<5`; `model` — `torch>=2.4,<3`; `docking` — `vina==1.2.7`; `md` — `openmm==8.6.1`; `sequence` — `biopython>=1.83,<2`, `biotite>=1.0,<2`, `parasail>=1.3.4,<2`; `genomics` — `pysam>=0.22,<1`; and `chemistry` — `rdkit>=2023.9`. Optional packages, native libraries, external executables, datasets and model weights retain their own requirements and licences and are not bundled by default.

**Software location**

**Archive**
- Name: Zenodo
- Persistent identifier: https://doi.org/10.5281/zenodo.24818428
- Licence: Apache License 2.0 for project-authored software; third-party components retain their own licences and notices.
- Publisher: Md Safarujjaman (author-confirmed depositor)
- Version published: 0.1.0
- Date published: 04/12/26 (confirm against the public Zenodo record during final proofing)

**Code repository**
- Name: GitHub
- Identifier: https://github.com/AssayFlux/Molecularis
- Licence: Apache License 2.0 for project-authored software; third-party components retain their own licences and notices.
- Versioned release: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0
- Date published: 04/12/26

**Python Package Index (PyPI)**
- Package: `Molecularis`
- Version: `0.1.0`
- Project page: https://pypi.org/project/Molecularis/0.1.0/
- Installation: `python -m pip install Molecularis==0.1.0`

**Emulation environment:** Not applicable; Molecularis is distributed as a native Python package and does not require an emulator.

**Language:** English (repository, software and supporting documentation).

**Version:** 0.1.0  
**Author:** Md Safarujjaman, ORCID 0009-0003-0132-332X.  
**List of contributors:** Md Safarujjaman — software development, project maintenance and documentation; Independent Researcher. The version 0.1.0 release metadata identifies no additional software contributors. The author should recheck the repository's contributor and attribution records before submission.

The GitHub release and PyPI distribution identify version 0.1.0. The author confirms that the Zenodo record is identified by DOI 10.5281/zenodo.24818428. The deposited archive's checksum should be checked against the immutable GitHub release asset before the archive is described as byte-identical.

## (3) Reuse Potential

Molecularis may be reused by researchers and research-software developers who need to connect heterogeneous molecular and life-science operations while retaining explicit data contracts, execution rules and computational lineage. The shared capability registry and Rulebook execution model provide a common foundation for adding bounded domain operations without requiring every service to invent its own command interface, artifact format or provenance mechanism. This can be useful in computational biology, chemistry, bioinformatics, systems biology, scientific computing and research-software engineering, as well as in interdisciplinary teaching where students need to inspect how a computational result was produced.

Potential use cases include building repeatable sequence-processing pipelines; composing molecular-structure and chemistry operations; prototyping idealised reaction-network or kinetic simulations; preparing and inspecting genomic or omics data; connecting selected specialist tools in a workflow DAG; and recording intermediate artifacts so that later steps can identify their inputs and lineage. The framework may also be reused outside molecular science wherever a project needs a local registry of callable capabilities, typed input/output contracts, policy checks around operations and content-addressed artifacts. These are potential reuse pathways, not claims that every service is complete or validated for every scientific setting.

Researchers can extend the software by implementing a new service or adapter against the documented contracts, registering its capabilities, defining the relevant Rulebook checks, and supplying tests and documentation for its supported inputs, outputs, dependencies and limitations. A new workflow can then compose those registered capabilities and retain artifact metadata across hand-offs. Existing services can be adapted to local datasets, reference resources or institutional workflows, provided that the user documents data provenance and verifies the scientific method and parameterisation independently. Optional integrations can be installed selectively; external executables, datasets and model weights may require separate setup and licensing review. Contributions should include reproducible tests and should avoid implying that an adapter validates the scientific method it invokes.

The v0.1.0 release provides synthetic demonstrations and engineering tests rather than a claim of experimentally validated discoveries or published scientific results generated by Molecularis. Users should validate algorithms, reference data, parameter choices and interpretations against domain standards and appropriate experimental or benchmark evidence before relying on outputs. In particular, pharmacogenomics and cohort-related components are not clinical decision-support systems, and synthetic cohort examples must not be treated as patient data or clinical evidence.

Support is provided through the public GitHub repository at https://github.com/AssayFlux/Molecularis. Users can report reproducible bugs, request features, ask questions and propose changes through the repository issue tracker and pull requests. The repository provides versioned source code, documentation and automated tests that can be used to assess and reproduce reported behaviour. Support is best-effort; no formal response-time, maintenance lifetime or compatibility guarantee is offered. Researchers who adapt the software should retain the applicable licence and notices, cite Molecularis and the upstream methods or packages used, and document any local modifications.

## Acknowledgements

Molecularis integrates with and acknowledges the scientific software ecosystem on which parts of its optional workflows depend, including Biopython and SciPy. Users should cite the relevant upstream software, algorithms, datasets and methods used in each research workflow in addition to citing Molecularis.

## Funding statement

The author received no external funding for the development of Molecularis or preparation of this manuscript.

## Competing interests

The author declares no competing interests.

## References

[1] Wilson G, Aruliah DA, Brown CT, Chue Hong NP, Davis M, Guy RT, et al. Best practices for scientific computing. PLoS Biol. 2014;12(1):e1001745. DOI: https://doi.org/10.1371/journal.pbio.1001745.

[2] Wilkinson MD, Dumontier M, Aalbersberg IJJ, Appleton G, Axton M, Baak A, et al. The FAIR Guiding Principles for scientific data management and stewardship. Sci Data. 2016;3:160018. DOI: https://doi.org/10.1038/sdata.2016.18.

[3] Cock PJA, Antao T, Chang JT, Chapman BA, Cox CJ, Dalke A, et al. Biopython: freely available Python tools for computational molecular biology and bioinformatics. Bioinformatics. 2009;25(11):1422-1423. DOI: https://doi.org/10.1093/bioinformatics/btp163.

[4] Virtanen P, Gommers R, Oliphant TE, Haberland M, Reddy T, Cournapeau D, et al. SciPy 1.0: fundamental algorithms for scientific computing in Python. Nat Methods. 2020;17:261-272. DOI: https://doi.org/10.1038/s41592-019-0686-2.

