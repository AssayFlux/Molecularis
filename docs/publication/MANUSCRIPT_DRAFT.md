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

Two standalone synthetic demonstrations have been executed by the repository owner in Termux on 2026-12-03. They exercise artifact round-trip/integrity and Rulebook execution in the Sequence and Kinetics services. The output JSON files remain in the owner's Termux working tree; only their reported hashes and selected measured values are recorded here, so the JSON files still need to be transferred into the paper evidence archive.

### 5.1 Sequence artifact and Rulebook demonstration

The synthetic DNA input was `ATGGCTTAA`. The standalone Sequence script returned `status: passed` and wrote `artifacts/publication-demo/sequence.json`. The reported output JSON SHA-256 was `20d0f151a38097dc74dc0ead9a42306ac48e72fa726f372c19142894e5ef54ba`; the scientific-result SHA-256 was `a55b351688100b0867b66a38ac345405a0195f6fb2c8381a16cabf77f7513d1a`. The script asserts the service operations and artifact round-trip described in the demonstration protocol. This is owner-reported execution evidence, not independent biological validation.

### 5.2 First-order kinetics demonstration

The synthetic reaction was A → B with A(0)=1 mol/L, B(0)=0 mol/L, k=0.7 s⁻¹ and duration 2 s. The analytical reference is A(2)=exp(-1.4) and B(2)=1-exp(-1.4). The standalone Kinetics script returned `status: passed` and wrote `artifacts/publication-demo/kinetics.json`. The reported output JSON SHA-256 was `2bc5d545bb6e8ac5c4428220dda960e1005018a5c87fff841598b781a3968379`; the scientific-result SHA-256 was `5075248fff92e4797627b9cacab25c693904ef54e834175266ae03ac4098c4bb`.

| RK4 step h (s) | Steps | Absolute error A (mol/L) | Absolute error B (mol/L) | Mass-balance residual (mol/L) |
|---:|---:|---:|---:|---:|
| 0.01 | 200 | 6.94799773271 × 10⁻¹² | 6.94866386652 × 10⁻¹² | 6.66133814775 × 10⁻¹⁶ |
| 0.005 | 400 | 4.32709423848 × 10⁻¹³ | 4.34208224931 × 10⁻¹³ | 1.44328993201 × 10⁻¹⁵ |
| 0.001 | 2000 | 3.05311331772 × 10⁻¹⁶ | 6.66133814775 × 10⁻¹⁶ | 3.33066907388 × 10⁻¹⁶ |

The maximum of the A/B absolute errors decreased by factors of approximately 16.003 and 651.833 over the successive refinements. The corresponding pairwise observed orders are approximately 4.000 and 4.026; the latter estimate is affected by floating-point round-off because the finest-step error is close to machine precision. Mass-balance residuals were between 3.33 × 10⁻¹⁶ and 1.44 × 10⁻¹⁵ mol/L. The script also rejected a duration/step-size pair that was not an integer multiple, raising `ValueError` with the expected message.

These measurements support the expected fourth-order convergence trend for this single smooth synthetic first-order problem and verify the reported mass-balance invariant at the tested resolutions. They do not establish solver accuracy for stiff systems, broad kinetic models or experimental biochemical data. The report itself sets `scientific_validation` to `false`.

## 6. Evaluation

The two owner-run Termux demonstrations provide initial reproducible execution evidence and a narrow analytical comparison for the synthetic first-order model. A focused engineering test matrix has now been defined for all fourteen A–N service areas, with one canonical service-level pytest module mapped to each domain and a runner that records per-domain counts, exit codes, environment and commit metadata. This matrix is a test plan, not a test result: it has not yet been executed on the frozen paper commit. The JSON demonstration reports have also not yet been committed to an immutable evidence archive, the clean-install procedure and full test suite have not been rerun on a frozen paper release, and CI has not been confirmed on the exact publication commit. No performance conclusion is drawn from single-run runtime fields. The final evaluation must still report clean installation, focused and complete test results on the exact release commit, contract validation, artifact integrity/lineage, appropriate independent references and bounded performance measurements with environment and repetitions. Engineering test success will be reported separately from independent scientific validation.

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
