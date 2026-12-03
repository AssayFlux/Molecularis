# Molecularis: A Modular Foundation for Reproducible Scientific Computing

**Author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Affiliation:** Independent Researcher (confirm final affiliation and journal wording before submission)  
**Software:** https://github.com/AssayFlux/Molecularis  
**Latest completed code/evidence CI:** publication branch [run 47115718762](https://github.com/AssayFlux/Molecularis/actions/runs/47115718762), commit `145900fb49d894b0bdea89630349546fb3e347e1`; CORE [run 47115400657](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657), commit `5853bb322f1cc5f0087e0799e8d932afc790a3c8`. Both passed all 6 CI jobs. The strict all-extras evaluators passed 1,032 tests on the publication branch and 1,035 on CORE, with 162 focused A–N/reference checks on each; coverage was 83.34% and 83.35%, respectively. Independent Ubuntu 24.04 / Python 3.12 reproduction run [47115718768](https://github.com/AssayFlux/Molecularis/actions/runs/47115718768) completed successfully on the publication commit. The current documentation-only branch head is `cf5846e3f727dc0af7740dd71cad0b4d4a9daa87`; its CI and independent reproduction are pending. No immutable release tag, GitHub Release or DOI archive exists.  
**Manuscript status:** Working draft; not ready for submission

## Abstract

Scientific computing frequently relies on heterogeneous domain-specific tools, each with its own data representations, execution interfaces and records of computational history. Molecularis is a Python-first scientific-computing workbench designed to address this software-integration problem through modular molecular and life-science services connected by a shared execution and artifact foundation.

The architecture organizes fourteen scientific service areas (A–N) around shared platform components, including typed contracts, capability registration, Rulebook-governed execution and provenance-bearing artifacts. The implementation is distributed as a public Python repository under the Apache License, Version 2.0. In the current publication-branch all-extras run (GitHub Actions run 47115718762 at commit `145900fb49d894b0bdea89630349546fb3e347e1`), the strict repository evaluator passed 1,032 tests with no skips; 162 focused A–N plus analytic/reference checks passed; package coverage was 83.34%; and all six CI jobs passed. CORE independently passed 1,035 strict-evaluator tests, 162 focused checks and 83.35% coverage at run 47115400657. A separate Ubuntu 24.04 / Python 3.12 reproduction completed successfully at run 47115718768 on the publication commit. The baseline Python-engine job's separate pytest invocation reported one skip because PyTorch was absent from that baseline job; the full optional-adapter integration installed the model profile and the strict all-extras evaluator passed without skips. Three synthetic demonstrations exercised Sequence, first-order Kinetics and two cross-domain artifact handoffs. Seven additional independent reference runners passed for the specific genetic-code, structure, phylogeny, kinetics-fitting, NB2 omics, PK/PD and molecular-graph checks described below, using Biopython [9], SciPy [10], Biotite [11] and RDKit [12] as reference software. A repeated synthetic scaling profile covered all fourteen services at three input sizes.

The evaluation is engineering evidence, not general scientific validation. Biological truth-set evidence is restricted to two public PDB protein sequences and their length/molecular-mass sub-scope. In the tested global-alignment microbenchmark, Molecularis remained approximately 57–87 times slower than Biopython. The contribution is therefore the software architecture and its demonstrated computational contracts, not a claim of validated autonomous scientific discovery, clinical utility or performance superiority. The exact tested commit and evidence bundle are recorded in the repository; an immutable release tag and DOI archive remain pending.

> **Author note:** This remains a working draft, not a submission-ready manuscript. The initial software and method references are included, but each algorithm, dataset, PDB entry and exact dependency version still needs a final citation audit. Add the approved release tag/DOI, final affiliation, target-journal formatting and submission-policy checks before submission.

## 1. Introduction

Computational research commonly combines tools that were developed for particular scientific domains. Although specialized tools can be effective within their intended scope, combining them into reproducible cross-domain workflows requires explicit data conversion, validation, execution control and records of computational provenance.

Molecularis is being developed as a Python-first workbench for molecular and life-science computation. Its design goal is to provide a shared software foundation without erasing the domain-specific assumptions and validation rules of individual services. The system separates scientific domain operations from the common mechanisms used to register capabilities, validate inputs and outputs, execute declared workflows and preserve computational artifacts.

The paper focuses on the implemented software architecture and its reproducible engineering evidence. It does not treat a successful software execution as proof that a scientific conclusion is correct. Scientific claims require domain-appropriate reference data, independent evaluation and, where relevant, experimental or institutional review.

## 2. Related work

Scientific workflow systems already address important parts of reproducible computational research. Snakemake provides a Python-based workflow definition and execution engine [1], while Nextflow emphasizes portable, container-aware workflow execution across computing environments [2]. Galaxy offers an accessible, collaborative environment for biomedical analyses [3], and the Common Workflow Language (CWL) specifies portable descriptions of command-line tools and workflows [4]. Molecularis is not presented as a replacement for these mature systems. Its narrower contribution is an integrated Python-first workbench that combines fourteen domain service areas with shared typed contracts, a local Rulebook execution path and artifact lineage. This manuscript does not provide a head-to-head feature or performance comparison with these systems.

For provenance, the W3C PROV Data Model describes entities, activities, agents and derivations in a domain-agnostic model [5]. RO-Crate provides a machine-readable packaging approach for research artifacts and their contextual metadata [6]. Molecularis currently records content-addressed artifacts, parent lineage and run evidence in its own repository contracts. This paper does not claim formal PROV-DM or RO-Crate conformance; an explicit interoperability mapping and conformance evaluation remain future work.

## 3. Design goals

- **Modularity:** scientific domains remain separately represented and can evolve independently.
- **Typed boundaries:** service inputs, outputs and workflow contracts are explicit and machine-checkable.
- **Traceability:** computational outputs retain identity and links to their inputs and parent artifacts.
- **Governed execution:** capabilities are registered and invoked through declared contracts and Rulebook controls.
- **Reproducibility:** software versions, inputs, schemas and workflow evidence can be recorded.
- **Scientific caution:** implementation, engineering tests, demonstrations and independent scientific validation are reported as different evidence levels.

## 4. System architecture

### 4.1 Domain services

Molecularis defines fourteen service areas: Molecular, Sequence, Structure, Chemistry, Protein, Genomics, DNA/RNA, Simulation, Kinetics, Omics, Phylogeny, Pharmacogenomics, Cohorts and Workflows. Each service has its own domain responsibilities and engineering materials. The evaluated service suites cover Molecular, Sequence, Structure, Chemistry, Protein, Genomics, DNA/RNA, Simulation, Kinetics, Omics, Phylogeny, Pharmacogenomics, Cohorts and Workflows. The paper's empirical claim set is restricted to the explicit test, reference and demonstration results in Section 7; a service's presence in the architecture is not proof that every planned capability is implemented or scientifically accepted.

### 4.2 Shared Core/MSDE foundation

The shared platform provides a common local runtime and artifact-oriented foundation. Repository documentation describes content-addressed artifacts, catalog metadata, parent lineage, capability registration and bounded query/execution facilities. The clean-checkout Sequence and Kinetics demonstrations exercise artifact round-trip and digest integrity; the cross-domain demonstration records parent lineage for two typed handoffs.

### 4.3 Contracts and Rulebook execution

Capabilities expose declared input/output contracts. Rulebook-driven execution validates operations against those contracts and retains workflow evidence. The clean-checkout demonstrations and service tests include accepted and rejected inputs; the precise test scope and reports are included in the commit-pinned evidence.

### 4.4 Scientific Knowledge Engine

The Scientific Knowledge Engine represents typed scientific concepts, entities, relations, equations, mechanisms and evidence/provenance metadata. It is a software representation and retrieval foundation; its existence does not establish that its knowledge content is complete or scientifically authoritative. No curated authoritative SKE corpus or expert-reviewed SKE content is evaluated in this paper, so SKE content accuracy is excluded from the empirical claims.

### 4.5 Reasoning and Agentics

Molecularis includes deterministic mathematical and statistical reasoning primitives, construction/proposer-verifier contracts and a provider-neutral orchestration foundation. The documented Agentics implementation uses bounded capability shortlists, schema-validated plans, approval-gated execution and artifact-grounded traces. It does not include a production LLM provider in the described foundation, and the answer composer does not independently establish scientific entailment.

## 5. Implementation

The canonical implementation is a Python package under python/molecularis/. The project metadata declares Python >=3.10 and setuptools packaging. Optional dependency groups support selected integrations, while development dependencies include testing, schema validation, linting and type-checking tools. The repository includes an Apache-2.0 license, a citation metadata file and GitHub Actions CI.

The paper will state the exact release version, commit, Python versions and dependency set used for all demonstrations. Optional external tools and model packages will be identified separately from the core installation.

## 6. Reproducible demonstrations

Three synthetic demonstrations were executed from clean GitHub Actions checkouts on the exact publication evidence commit `089d47cca37aec72e58d1da505c1ddd1df28e03a` (run [47091286742](https://github.com/AssayFlux/Molecularis/actions/runs/47091286742)). The raw JSON outputs, SHA-256 manifest and run metadata are included in the all-optional evidence artifact.

### 6.1 Sequence artifact and Rulebook demonstration

The synthetic DNA input was `ATGGCTTAA` (9 bases). The run verified artifact round-trip and digest integrity, DNA validation, sequence statistics (GC fraction 1/3), reverse complement (`TTAAGCCAT`), transcription (`AUGGCUUAA`), standard-table translation (`MA*`) and explicit CDS translation (`MA`). A negative test rejected the invalid symbol `Z`. All three declared assertions passed. The input is synthetic; no gene boundary, strand, organism or biological function was inferred.

- Artifact SHA-256: `fd561d5b0ccf5cb077c6b82d88219f5217e88c2975498d488c598ca3862045dc`
- Scientific-result SHA-256: `a55b351688100b0867b66a38ac345405a0195f6fb2c8381a16cabf77f7513d1a`
- Evidence file SHA-256: `dfe67dc625339d3a57bf0364cbd16375b8a9b6550ee93878b6c8ddd56a2829f3`

### 6.2 First-order kinetics demonstration

The synthetic reaction was A → B with A(0)=1 mol/L, B(0)=0 mol/L, k=0.7 s⁻¹ and duration 2 s. The analytical reference is A(2)=exp(-1.4)=0.2465969639416065 and B(2)=1-exp(-1.4)=0.7534030360583935.

| RK4 step h (s) | Steps | Absolute error A (mol/L) | Absolute error B (mol/L) | Mass-balance residual (mol/L) |
|---:|---:|---:|---:|---:|
| 0.01 | 200 | 6.94799773271 × 10⁻¹² | 6.94866386652 × 10⁻¹² | 6.66133814775 × 10⁻¹⁶ |
| 0.005 | 400 | 4.32709423848 × 10⁻¹³ | 4.34208224931 × 10⁻¹³ | 1.44328993201 × 10⁻¹⁵ |
| 0.001 | 2000 | 3.05311331772 × 10⁻¹⁶ | 6.66133814775 × 10⁻¹⁶ | 3.33066907388 × 10⁻¹⁶ |

The maximum of the A/B absolute errors decreased at each refinement, consistent with fourth-order RK4 convergence for this smooth synthetic system. Mass-balance residuals remained below 1.5 × 10⁻¹⁵ mol/L. The demonstration also verified artifact round-trip, all Rulebook runs and rejection of a duration/step-size pair that was not an integer multiple.

- Artifact SHA-256: `02b0f0da4c6c16a28504325bbbd907bbcb5a5d13986c441e2f382f1175d01e67`
- Scientific-result SHA-256: `5075248fff92e4797627b9cacab25c693904ef54e834175266ae03ac4098c4bb`
- Evidence file SHA-256: `ae5dac083ca6e8716f60ef7122f708b74bf61f5c82880a23e15e27b6a95753f6`

This analytic comparison is a narrow mathematical reference check, not experimental biochemical validation. The solver remains fixed-step classical RK4 without adaptive error control or stiffness detection.

### 6.3 Cross-domain artifact handoffs

The clean-checkout cross-domain demonstration registered all fourteen services and executed two typed handoffs:

1. DNA/RNA (G) → Sequence (B), using exact normalized-sequence equality.
2. Sequence (B) → Protein (E), using a caller-supplied synthetic protein payload and explicit verification metadata.

Both target artifacts passed round-trip checks; source and verification artifacts remained in parent lineage; the handoff metadata retained the caller-owned semantic-conversion boundary. The demonstration explicitly does not perform or validate translation in the B→E step and sets `scientific_validation: false`.

Evidence file SHA-256: `602b0982adfd1bb3e6dd0f178f5e8cd7bc5f7ea7765f3522f742118ecc8b9dce`.

## 7. Evaluation

### 7.1 Engineering integration and reproducibility

The publication branch run [47115718762](https://github.com/AssayFlux/Molecularis/actions/runs/47115718762) at commit `145900fb49d894b0bdea89630349546fb3e347e1` passed 1,032 tests in the strict all-extras repository evaluator with zero skips, 162 focused checks, 83.34% coverage and all six jobs. CORE run [47115400657](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657) at `5853bb322f1cc5f0087e0799e8d932afc790a3c8` passed 1,035 strict-evaluator tests with zero skips, 162 focused checks, 83.35% coverage and all six jobs. These are engineering results on separate branches; the branches remain separate and were not merged. The baseline Python-engine job on the publication run also invokes pytest without the optional model profile and reports one skip for the unavailable PyTorch import; the full optional-adapter job installs the model profile and the strict all-extras evaluator passes without skips.

A separate clean-runner workflow [47115718768](https://github.com/AssayFlux/Molecularis/actions/runs/47115718768) on Ubuntu 24.04 / Python 3.12 completed successfully at the same publication commit. The latest publication evidence artifacts are GitHub Actions artifacts with IDs 15725942239 (all-optional evidence), 15726056833 (environment SBOM) and 15726896817 (independent runner). The ZIP digests matched GitHub's published SHA-256 digests; the all-optional evidence manifest passed 19/19 entries and the independent-runner manifest passed 14/14. Both run-metadata files identify the exact publication commit. These artifacts expire 2027-03-03 and remain temporary, not a permanent archive. The runtime SBOM lists 1,310 packages but leaves every declared and concluded license as `NOASSERTION`; package metadata hints are not a license compatibility determination.

### 7.2 Independent algorithmic references

In addition to the 17 analytic/invariant checks, seven independent reference runners returned `overall_pass: true`:
- Genetic-code translation tables against Biopython `CodonTable`.
- Structure parsing and contact pairs against Bio.PDB; rigid-body RMSD uses the Kabsch least-squares rotation [15].
- Neighbor-joining and patristic distances against Biopython, with the original neighbor-joining method as the algorithmic reference [16].
- Michaelis–Menten parameter fitting against SciPy `curve_fit`, using the classical enzyme-kinetics model [18].
- NB2 omics likelihood optimization against SciPy `optimize.minimize`, with negative-binomial count-model context [17].
- One-compartment oral PK ODE against SciPy `solve_ivp`.
- Molecular graph/SDF comparison against RDKit.

These results apply only to the specific fixtures, definitions, parameters and tolerances in the corresponding validation scripts. Several inputs are synthetic mathematical fixtures; they are not seven independent biological datasets.

### 7.3 Biological truth-set scope

The only public biological truth-set claim is restricted to two pinned Protein Data Bank (PDB) SEQRES records [8,13,14]: 1CRN chain A (46 residues) and 1UBQ chain A (76 residues). Exact sequence and fixture-hash checks pass; protein sequence length and molecular mass agree with Biopython ProteinAnalysis within the predeclared 0.05 Da tolerance. This does not validate all Protein capabilities or any other A–N domain. No general biological-accuracy or clinical claim is made.

### 7.4 Performance and scaling

The A–N synthetic scaling suite ran all fourteen services at three workload sizes each, with one warm-up and three timed fresh-process repetitions per size (42 workload points and 126 timed measurements per branch). The raw JSON records median, Q1, Q3, IQR, standard deviation, minimum/maximum, per-child-process `ru_maxrss`, environment and workload-spec hash. An SVG chart presents each domain on an independent axis with Q1–Q3 error bars. The process RSS figure includes interpreter/import baseline and is not incremental memory attributable solely to the operation.

For the Needleman–Wunsch global DNA pairwise alignment [7], the measured Molecularis/Biopython median-runtime ratios were 57.49×, 87.32×, 80.24× and 73.15× at lengths 64, 128, 256 and 512, respectively, on the publication branch. CORE ratios were 56.99×, 58.97×, 74.02× and 69.04×. Thus the storage optimization does not establish runtime competitiveness. The A–N synthetic workloads are not comparable to one another and must not be combined into a cross-domain leaderboard or product-wide speed claim.

### 7.5 Evidence package

The historical successful publication CI run uploaded test reports, coverage, demonstration JSON, seven independent-reference reports, raw benchmark JSON/SVG, environment freeze, run metadata and SHA-256 checksums; a separate SBOM artifact was also retained. GitHub Actions artifact retention is temporary (through 2027-03-03). The evidence report is `docs/publication/STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md`.

## 8. Limitations and responsible-use boundaries

The repository's P0 acceptance report records platform acceptance as NOT ACCEPTED / OPEN. The platform audit describes remaining limitations, including target-host runtime isolation, identity and network-egress controls, backup/recovery assurance and institutional gates. Execution handlers remain trusted in-process Python rather than a general OS-level sandbox.

Scientific validation is bounded. The public biological truth-set evidence covers only two protein sequences and the stated length/molecular-mass descriptors. The other A–N domains are not independently biologically validated. The independent algorithmic references support only the listed calculations and synthetic fixtures; they do not validate every advertised algorithm, all model assumptions, biological function or experimental outcomes.

The P5 learning foundation explicitly states that no dataset bytes have been acquired or ingested and no training run has been conducted; its bounded reference trainer is not a general scientific model-training system. P0 remains open, and P5 learning-performance claims are excluded.

Accordingly, Molecularis should not be described as a production clinical platform, a certified secure multi-tenant environment, or an autonomously validated scientific-discovery system. No clinical, diagnostic, therapeutic or autonomous wet-lab use is claimed. The alignment benchmark is a negative performance result; no speed superiority is claimed.

## 9. Availability

Source code is publicly available at https://github.com/AssayFlux/Molecularis under the Apache License, Version 2.0. The latest completed publication-branch code/evidence commit is `145900fb49d894b0bdea89630349546fb3e347e1`; the separate Python 3.12 reproducibility run used the same commit. A later documentation-only head `cf5846e3f727dc0af7740dd71cad0b4d4a9daa87` is awaiting CI and independent reproduction. CORE is independently tested at `5853bb322f1cc5f0087e0799e8d932afc790a3c8`. Neither is a tagged release. The final article must cite an immutable versioned release and its archive DOI; both the release tag and DOI archive remain pending. The CI evidence artifacts are temporary and should not be treated as a permanent research archive.

## 10. Conclusion

Molecularis provides a modular software foundation for connecting molecular and life-science computational services through shared contracts, artifact provenance and governed workflow execution. This draft reports a bounded set of reproducible workflows and engineering properties while distinguishing those results from independent scientific validation. Future work includes stronger domain benchmarks, broader independent review and closure of the documented platform-acceptance gates.

## References

1. Köster J, Rahmann S. Snakemake—a scalable bioinformatics workflow engine. *Bioinformatics*. 2012;28(19):2520–2522. https://doi.org/10.1093/bioinformatics/bts480.
2. Di Tommaso P, Chatzou M, Floden EW, et al. Nextflow enables reproducible computational workflows. *Nature Biotechnology*. 2017;35:316–319. https://doi.org/10.1038/nbt.3820.
3. Afgan E, Baker D, Batut B, et al. The Galaxy platform for accessible, reproducible and collaborative biomedical analyses: 2018 update. *Nucleic Acids Research*. 2018;46(W1):W537–W544. https://doi.org/10.1093/nar/gky379.
4. Crusoe MR, Abeln S, Iosup A, et al. Methods Included: Standardizing Computational Reuse and Portability with the Common Workflow Language. *Communications of the ACM*. 2022;65(6):54–63. https://doi.org/10.1145/3486897.
5. Moreau L, Missier P, eds. PROV-DM: The PROV Data Model. W3C Recommendation, 30 April 2013. https://www.w3.org/TR/prov-dm/.
6. Soiland-Reyes S, Sefton P, Crosas M, et al. Packaging research artefacts with RO-Crate. *Data Science*. 2022;5(2):97–138. https://doi.org/10.3233/DS-210053.

This is an initial related-work bibliography, not a complete method bibliography. Add primary citations for each scientific algorithm, reference implementation and dataset used in the final paper, then verify every in-text citation against the target journal's style.
