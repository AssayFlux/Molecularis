# Molecularis: A Modular Foundation for Reproducible Scientific Computing

**Author:** Md Safarujjaman  
**Affiliation:** Independent Researcher, AssayFlux, India (provisional; confirm journal policy)  
**Software:** https://github.com/AssayFlux/Molecularis  
**Version / commit:** To be inserted after the paper release is frozen  
**Manuscript status:** Working draft; not ready for submission

## Abstract

Scientific computing frequently relies on heterogeneous domain-specific tools, each with its own data representations, execution interfaces and records of computational history. This can make it difficult to compose analyses across domains while retaining machine-checkable contracts and traceable evidence. Molecularis is a Python-first scientific-computing workbench designed to address this software-integration problem through a modular set of molecular and life-science services connected by a shared execution and artifact foundation.

The architecture organizes fourteen scientific service areas (A–N) around shared platform components, including typed contracts, capability registration, Rulebook-governed execution and provenance-bearing artifacts. Additional foundations provide structured scientific knowledge representations, deterministic reasoning primitives and a bounded orchestration layer. The implementation is distributed as a public Python repository under the Apache License, Version 2.0, with package metadata, automated tests and continuous integration.

This paper presents the software design, implementation boundaries and reproducible demonstrations of selected workflows. The evaluation will examine clean installation, automated test reproducibility, contract enforcement, artifact lineage and selected calculations against independent references. The current platform is an engineering workbench rather than a scientifically certified or clinical system: domain-level independent validation remains incomplete, and documented platform-acceptance gates remain open. The contribution is therefore the software architecture and its demonstrated computational contracts, not a claim of validated autonomous scientific discovery.

> **Author note:** Replace evaluation sentences with measured results only after running the final tagged release. Do not submit this abstract with unfilled or unverified claims.

## 1. Introduction

Computational research commonly combines tools that were developed for particular scientific domains. Although specialized tools can be effective within their intended scope, combining them into reproducible cross-domain workflows requires explicit data conversion, validation, execution control and records of computational provenance.

Molecularis is being developed as a Python-first workbench for molecular and life-science computation. Its design goal is to provide a shared software foundation without erasing the domain-specific assumptions and validation rules of individual services. The system separates scientific domain operations from the common mechanisms used to register capabilities, validate inputs and outputs, execute declared workflows and preserve computational artifacts.

The paper focuses on the implemented software architecture and its reproducible engineering evidence. It does not treat a successful software execution as proof that a scientific conclusion is correct. Scientific claims require domain-appropriate reference data, independent evaluation and, where relevant, experimental or institutional review.

## 2. Design goals

- **Modularity:** scientific domains remain separately represented and can evolve independently.
- **Typed boundaries:** service inputs, outputs and workflow contracts are explicit and machine-checkable.
- **Traceability:** computational outputs retain identity and links to their inputs and parent artifacts.
- **Governed execution:** capabilities are registered and invoked through declared contracts and Rulebook controls.
- **Reproducibility:** software versions, inputs, schemas and workflow evidence can be recorded.
- **Scientific caution:** implementation, engineering tests, demonstrations and independent scientific validation are reported as different evidence levels.

## 3. System architecture

### 3.1 Domain services

Molecularis defines fourteen service areas: Molecular, Sequence, Structure, Chemistry, Protein, Genomics, DNA/RNA, Simulation, Kinetics, Omics, Phylogeny, Pharmacogenomics, Cohorts and Workflows. Each service has its own domain responsibilities and engineering materials.

The paper will include a verified service/capability table generated from the exact release commit. A service's presence in the architecture will not be interpreted as proof that every planned capability is implemented or scientifically accepted.

### 3.2 Shared Core/MSDE foundation

The shared platform provides a common local runtime and artifact-oriented foundation. Repository documentation describes content-addressed artifacts, catalog metadata, parent lineage, capability registration and bounded query/execution facilities. A final paper demonstration will show the actual artifact lifecycle and integrity checks using a small reproducible workflow.

### 3.3 Contracts and Rulebook execution

Capabilities expose declared input/output contracts. Rulebook-driven execution is intended to validate operations against those contracts and retain evidence about the workflow. The final evaluation will include valid and invalid fixtures to show successful execution and rejection behaviour.

### 3.4 Scientific Knowledge Engine

The Scientific Knowledge Engine represents typed scientific concepts, entities, relations, equations, mechanisms and evidence/provenance metadata. It is a software representation and retrieval foundation; its existence does not establish that its knowledge content is complete or scientifically authoritative. The paper will use a small, source-attributed example only after its permissions and scientific correctness have been checked.

### 3.5 Reasoning and Agentics

Molecularis includes deterministic mathematical and statistical reasoning primitives, construction/proposer-verifier contracts and a provider-neutral orchestration foundation. The documented Agentics implementation uses bounded capability shortlists, schema-validated plans, approval-gated execution and artifact-grounded traces. It does not include a production LLM provider in the described foundation, and the answer composer does not independently establish scientific entailment.

## 4. Implementation

The canonical implementation is a Python package under python/molecularis/. The project metadata declares Python >=3.10 and setuptools packaging. Optional dependency groups support selected integrations, while development dependencies include testing, schema validation, linting and type-checking tools. The repository includes an Apache-2.0 license, a citation metadata file and GitHub Actions CI.

The paper will state the exact release version, commit, Python versions and dependency set used for all demonstrations. Optional external tools and model packages will be identified separately from the core installation.

## 5. Reproducible demonstrations

**Not yet populated.** Add two or three demonstrations after the source audit. Each demonstration must contain:
- a short scientific/computational question;
- a synthetic or explicitly public input with source and permission information;
- exact commands and environment;
- expected and observed outputs;
- schema validation results;
- artifact identifiers, hashes and lineage;
- independent reference values where numerical correctness is assessed.

Do not include restricted, confidential, patient or unreviewed data.

## 6. Evaluation

**Results pending.** The final evaluation will report clean installation, complete test results on the immutable paper commit, contract validation, artifact integrity/lineage, selected independent reference comparisons and bounded performance measurements. All performance experiments will disclose hardware, operating system, software versions, repetitions and summary statistics.

Existing CI evidence will be cited only when the run's commit SHA matches the paper release or when the difference is explicitly explained. Historical test counts must not be presented as results for a newer commit.

## 7. Limitations and responsible-use boundaries

The repository's P0 acceptance report records platform acceptance as NOT ACCEPTED / OPEN. The platform audit describes remaining limitations, including target-host runtime isolation, identity and network-egress controls, backup/recovery assurance and institutional gates. Execution handlers remain trusted in-process Python rather than a general OS-level sandbox.

Scientific validation is also incomplete. The P5 learning foundation explicitly states that no dataset bytes have been acquired or ingested and no training run has been conducted; its bounded reference trainer is not a general scientific model-training system. Domain-specific independent reference comparisons and expert review remain necessary.

Accordingly, Molecularis should not be described as a production clinical platform, a certified secure multi-tenant environment, or an autonomously validated scientific-discovery system. No clinical, diagnostic, therapeutic or autonomous wet-lab use is claimed.

## 8. Availability

Source code is publicly available at https://github.com/AssayFlux/Molecularis under the Apache License, Version 2.0. The final article will cite an immutable versioned release and its archive DOI. Installation and reproduction instructions will be linked to the exact release.

## 9. Conclusion

Molecularis provides a modular software foundation for connecting molecular and life-science computational services through shared contracts, artifact provenance and governed workflow execution. The first paper will evaluate a bounded set of reproducible workflows and engineering properties while clearly distinguishing those results from independent scientific validation. Future work includes stronger domain benchmarks, broader independent review and closure of the documented platform-acceptance gates.

## References

**To be completed.** Add primary sources for related workflow systems, provenance standards, domain algorithms and every external scientific method used in the demonstrations. Cite original method/software papers rather than relying only on secondary summaries.
