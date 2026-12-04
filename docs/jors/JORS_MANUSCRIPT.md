# Molecularis: A Modular Foundation for Reproducible Scientific Computing

**Article type:** Software Metapaper  
**Paper Authors:** Md Safarujjaman ([ORCID: 0009-0003-0132-332X](https://orcid.org/0009-0003-0132-332X))  
**Paper Author Roles and Affiliations:** Software development, project maintenance and documentation — AssayFlux, India.  
**Corresponding author:** Md Safarujjaman (contact email to be supplied in the journal submission system)

## Abstract

Research software in molecular and life-science computing is commonly assembled from specialised tools that use different data representations, execution interfaces and records of computational history. Molecularis is an open-source Python workbench intended to make such workflows easier to compose, inspect and reproduce. It organises fourteen molecular- and life-science service areas around shared typed contracts, capability registration, a local Rulebook-governed execution runtime and provenance-bearing artifacts. The software is distributed under the Apache License 2.0, requires Python 3.10 or newer, and has no mandatory runtime dependencies in its core installation. Optional integrations provide selected connections to established scientific packages and external tools. The public software release is version 0.1.0 and is archived on Zenodo (https://doi.org/10.5281/zenodo.24818428). Engineering verification includes a multi-job continuous-integration workflow, an independent clean-runner reproduction, domain tests and synthetic demonstrations. These checks support claims about software behaviour and reproducibility mechanisms only; they do not establish broad biological, clinical, security or scientific validation. Molecularis is intended as an extensible software foundation for researchers who need explicit interfaces, traceable computational artifacts and bounded, inspectable workflows.

**Keywords:** research software; reproducible computing; computational biology; scientific workflows; software provenance; Python; modular architecture

## Overview

### Introduction

Computational research often combines tools developed for distinct scientific domains. Each tool may expose its own data structures, command-line conventions, dependency requirements and logging practices. Connecting these tools can create fragile scripts in which assumptions about input types, execution order and provenance are implicit. Reproducible computational research therefore depends not only on preserving source code, but also on documenting computational environments, inputs, outputs and the transformations linking them [1,2].

Molecularis addresses this software-engineering problem for molecular and life-science workflows. It is explicitly designed to support reproducible research; it is not presented as a validated scientific model, a replacement for specialist domain packages or an autonomous discovery system. Its contribution is a common execution and artifact framework through which bounded domain operations can be registered, invoked and inspected.

The project contains fourteen service areas: Molecular, Sequence, Structure, Chemistry, Protein, Genomics, DNA/RNA, Simulation, Kinetics, Omics, Phylogeny, Pharmacogenomics, Cohorts and Workflows. These areas have differing levels of implementation and external integration. Their inclusion in the architecture does not mean that every planned capability is complete or independently validated.

Molecularis complements specialised software rather than attempting to reproduce all of its functionality. For example, its optional Sequence integrations can use Biopython, an established toolkit for computational molecular biology [3], while selected numerical workflows can use SciPy [4]. Molecularis supplies shared contracts, execution governance and artifact lineage around selected operations; the scientific algorithms and reference methods remain attributable to their original implementations and literature.

### Implementation and Architecture

Molecularis is implemented in Python and packaged as `molecularis-workbench`. The supported core installation requires Python 3.10 or newer and declares no mandatory runtime dependencies. The command-line entry point is `molecularis`. Users can install a tagged source checkout with:

```bash
python -m venv .venv
# Activate the environment
python -m pip install --upgrade pip
python -m pip install "git+https://github.com/AssayFlux/Molecularis.git@Software-v0.1.0"
molecularis doctor
molecularis services
```

Development installation and tests are documented in the repository README. Optional extras are provided for Agentics/schema validation, machine-learning integration, docking, molecular dynamics, sequence analysis, genomics and chemistry. These extras are installed separately; they are not mandatory components of the core package. External executables, reference datasets and model weights may require separate installation and licensing.

The architecture has four principal elements. First, domain services expose typed input and output contracts and register named capabilities. Second, a capability registry provides a discoverable catalogue of available operations and their requirements. Third, a local execution runtime applies Rulebook checks around operations, including input validation and bounded execution policies. Fourth, an artifact store records content-addressed outputs and associated metadata, including hashes and parent-artifact lineage. The design aims to make data movement and execution history inspectable instead of relying exclusively on transient in-memory objects or informal script conventions.

A Rulebook is an executable set of checks associated with an operation. It is not a substitute for scientific peer review or domain-expert judgement. Similarly, an artifact digest establishes byte-level identity, not the scientific correctness of the artifact's interpretation. The runtime is a local Python reference implementation; Molecularis does not claim a production-grade distributed execution service or complete operating-system sandbox.

The fourteen service areas cover a deliberately bounded range of tasks. Examples include molecular graph representation; sequence parsing, transformation and alignment; structure parsing and geometric analysis; explicit chemical graph operations; genomic and omics data handling; reaction-network simulation; phylogenetic distance and tree operations; pharmacogenomic resource matching; synthetic cohort summaries; and workflow DAG execution. Some services connect to optional external packages or executables. The detailed service documentation identifies each supported operation, dependencies and exclusions.

### Quality Control

Quality control combines automated tests, schema and registry checks, static checks, package-build tests, optional-dependency jobs and clean-runner demonstrations. On the immutable `Software-v0.1.0` release commit (`7451ef55952a44852fda24bd7cc43568948c7b7f`), the Engine CI workflow completed 14 of 14 jobs successfully and the independent Ubuntu 24.04 / Python 3.12 clean-runner reproduction completed successfully. During preparation of this metapaper, the JORS branch also passed its Engine CI workflow (14 of 14 jobs; run 1098) and independent clean-runner reproduction (run 156) on preparation commit `3f9f8cc1a783747b3fac0bfed98d62d8c27717e6`. The branch-specific runs provide a current check of the prepared source state; the Zenodo DOI continues to identify the separately versioned 0.1.0 software archive. These records support engineering reproducibility claims only and should not be interpreted as scientific validation.

The demonstration protocol includes a synthetic DNA sequence workflow that exercises artifact round-tripping and registered Sequence operations; an idealised first-order reaction A → B evaluated with a fixed-step fourth-order Runge–Kutta method and compared with its closed-form solution; and two synthetic cross-service artifact handoffs. The kinetics example checks numerical error and mass balance for the stated model. The cross-service examples check typed artifact contracts and provenance continuity. They do not establish biological validity, gene function, experimental kinetic accuracy or the correctness of caller-supplied scientific interpretations.

The repository also includes unit and integration tests, schema validation, benchmark smoke programs and optional integration tests. The exact test results and environment records are published with the corresponding workflow runs. Historical test counts from other commits are not reported here as if they belonged to the immutable release commit.

Important limitations remain. The service implementations have not all undergone independent domain-expert review or broad comparison against experimental truth sets. Platform-wide P0 security and operational acceptance remains open. In particular, the local runtime should not be treated as an adversarial-code sandbox, and the project does not claim clinical readiness, diagnostic use, patient-data privacy certification or validated biological prediction. Performance is workload-dependent; the project retains a documented sequence-alignment benchmark in which its implementation was slower than the specialised Biopython reference for the tested workload.

## Availability

**Operating system:** Cross-platform Python environment supported by Python 3.10 or newer. The repository's CI currently verifies Linux runners; other operating systems may require additional validation.

**Programming language:** Python 3.10 or newer. The repository also contains a Node.js worker component with its own tests; it is not required for the core Python installation.

**Additional system requirements:** A standard computer capable of running Python. Memory, storage and processor requirements depend on the selected service, input size and optional integrations. GPU acceleration is not required for the core package.

**Dependencies:** No mandatory runtime dependencies for the core package. Optional dependency groups are declared in `pyproject.toml`. External executables, datasets and model weights are not bundled by default.

**Software location**

**Archive**
- Name: Zenodo
- Persistent identifier: https://doi.org/10.5281/zenodo.24818428 [5]
- Licence: Apache License 2.0 for project-authored software; third-party components retain their own licences and notices.
- Publisher: Zenodo
- Version published: 0.1.0
- Date published: 04 December 2026

**Code repository**
- Name: GitHub
- Identifier: https://github.com/AssayFlux/Molecularis
- Licence: Apache License 2.0 for project-authored software; third-party components retain their own licences and notices.
- Versioned release: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0
- Date published: 04 December 2026

**Language:** English.

**Version:** 0.1.0  
**Author:** Md Safarujjaman, ORCID 0009-0003-0132-332X.  
**Contributors:** The release metadata identifies Md Safarujjaman as the software author. Any additional contributors should be credited if the repository history or author records establish contributions before submission.

The software archive is version-specific and citable. The journal article, if accepted, will have its own publication record and DOI; the Zenodo DOI above identifies the software release, not a peer-reviewed article.

## Reuse Potential

Molecularis may be useful to researchers and research-software developers who need to connect heterogeneous molecular and life-science operations while retaining explicit data contracts and computational lineage. The shared capability registry and Rulebook execution model provide a starting point for adding domain operations without requiring every service to invent its own command interface, artifact format or provenance mechanism.

Potential reuse includes teaching and prototyping reproducible computational workflows; composing bounded operations across sequence, chemistry, kinetics and other service areas; testing domain adapters against typed input/output contracts; and studying software provenance and execution governance in a modular scientific workbench. Users can install only the optional integrations needed for a particular workflow, reducing the dependency burden of the core package.

Reuse should be evaluated against the documented service-level scope and dependencies. Users should verify the scientific method, reference data, parameterisation and output interpretation independently for their own application. In particular, pharmacogenomics and cohort-related modules are not clinical decision-support systems, and synthetic demonstrations must not be interpreted as patient or experimental validation. Contributions are welcome through the public repository, where issues, source code, tests and documentation are versioned.

## Acknowledgements

Molecularis integrates with and acknowledges the scientific software ecosystem on which parts of its optional workflows depend, including Biopython and SciPy. Users should cite the relevant upstream software, algorithms, datasets and methods used in each research workflow in addition to citing Molecularis.

## Funding statement

Author confirmation is required before submission. The funding statement must disclose any financial support that contributed to the software or manuscript, including funder names and grant identifiers where applicable. The author's inability to pay the publication charge is addressed separately in the cover letter and does not establish that the research received no funding.

## Competing interests

Author confirmation is required before submission. The author must declare any relevant competing interests or state that none exist.

## References

1. Wilson G, Aruliah DA, Brown CT, Chue Hong NP, Davis M, Guy RT, et al. 2014. Best practices for scientific computing. *PLoS Biology*, 12(1), e1001745. DOI: https://doi.org/10.1371/journal.pbio.1001745
2. Wilkinson MD, Dumontier M, Aalbersberg IJJ, Appleton G, Axton M, Baak A, et al. 2016. The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018. DOI: https://doi.org/10.1038/sdata.2016.18
3. Cock PJA, Antao T, Chang JT, Chapman BA, Cox CJ, Dalke A, et al. 2009. Biopython: freely available Python tools for computational molecular biology and bioinformatics. *Bioinformatics*, 25(11), 1422–1423. DOI: https://doi.org/10.1093/bioinformatics/btp163
4. Virtanen P, Gommers R, Oliphant TE, Haberland M, Reddy T, Cournapeau D, et al. 2020. SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272. DOI: https://doi.org/10.1038/s41592-019-0686-2
5. Safarujjaman, M. 2026. *Molecularis: A Modular Foundation for Reproducible Scientific Computing* (Version 0.1.0) [computer software]. Zenodo. DOI: https://doi.org/10.5281/zenodo.24818428
