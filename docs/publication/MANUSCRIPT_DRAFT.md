# Molecularis: A Modular Foundation for Reproducible Scientific Computing

> **DEFERRED — not part of the current software-only publication.** The author intends to release the software first. This manuscript is retained as a working research-paper draft for a later stage, after additional scientific validation and claim-specific review. It is not being submitted with the software release and must not be described as published or peer-reviewed.

> **Latest verification update (2026-12-04):** The documentation branch head `df56ef54bb8ee1abb99c8489b4326fac82d76df8` passed publication CI [#960](https://github.com/AssayFlux/Molecularis/actions/runs/47254144957) (6/6 jobs) and independent Ubuntu 24.04 / Python 3.12 reproduction [#51](https://github.com/AssayFlux/Molecularis/actions/runs/47254145071). CI #960 passed 1,032 repository tests with no skips, 162 focused A–N/reference checks, and 83.3414% coverage. Independent #51 passed 1,032 tests, 15/15 focused suites, seven reference checks and three demonstrations. Both evidence archives were downloaded; their GitHub SHA-256 digests and internal manifests verified (19/19 and 14/14). These are engineering/reproducibility checks only; evidence metadata continues to state `scientific_validation: false`. This newer documentation checkpoint does not replace the pinned code-evidence candidate `26a0768a303bb5a1e0d95712b8eee294294124b7` or complete the outstanding scientific, rights, manuscript, release and DOI gates.

**Author:** Md Safarujjaman  
**ORCID:** https://orcid.org/0009-0003-0132-332X  
**Affiliation:** Independent Researcher  
**Software:** https://github.com/AssayFlux/Molecularis  
**Latest code-evidence candidate:** commit `26a0768a303bb5a1e0d95712b8eee294294124b7`; the documentation-updated publication branch head `7fb2594431c7a13cbd867e36211cf6e9af3e0760` passed publication CI [#955](https://github.com/AssayFlux/Molecularis/actions/runs/47148649237) (6/6 jobs) and independent Ubuntu 24.04 / Python 3.12 reproduction [#46](https://github.com/AssayFlux/Molecularis/actions/runs/47148649076). The latest publication evidence and independent reproduction ZIPs were downloaded and verified against GitHub SHA-256 digests; their internal manifests verified 19/19 and 14/14 entries. These later runs include documentation/metadata changes and do not replace the pinned code-evidence candidate. CI [run #943](https://github.com/AssayFlux/Molecularis/actions/runs/47133629792) passed all 6 jobs and independent Ubuntu 24.04 / Python 3.12 reproduction [run #34](https://github.com/AssayFlux/Molecularis/actions/runs/47133629751) passed. The later publication-branch head `8b2cd15007029493dceedbbc999f7da80cc3fb6a` contains documentation/metadata changes only relative to that code-evidence candidate (5 commits; 4 files changed) and independently passed CI [run #948](https://github.com/AssayFlux/Molecularis/actions/runs/47136712577) and Ubuntu 24.04 / Python 3.12 reproduction [run #39](https://github.com/AssayFlux/Molecularis/actions/runs/47136712593). Run #948 passed all 6 jobs; run #39 passed its clean-runner job. Both new artifacts identify the exact `8b2cd15007029493dceedbbc999f7da80cc3fb6a` commit; their ZIP SHA-256 digests and internal manifests were verified (19/19 and 14/14 entries). CI [run #943](https://github.com/AssayFlux/Molecularis/actions/runs/47133629792) passed all 6 jobs and independent Ubuntu 24.04 / Python 3.12 reproduction [run #34](https://github.com/AssayFlux/Molecularis/actions/runs/47133629751) passed. The strict all-extras evaluator passed 1,032 tests with zero skips; 162 focused checks passed; coverage was 83.34%. CORE remains separate at commit `5853bb322f1cc5f0087e0799e8d932afc790a3c8`, CI [run #925](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657), 1,035 strict-evaluator tests, 162 focused checks and 83.35% coverage. Latest publication evidence and independent-runner ZIP digests and internal manifests were verified: 19/19 and 14/14 entries. No immutable release tag, GitHub Release or DOI archive has been created.  
**Manuscript status:** Working draft; not ready for submission

## Abstract

Scientific computing frequently relies on heterogeneous domain-specific tools, each with its own data representations, execution interfaces and records of computational history. Molecularis is a Python-first scientific-computing workbench designed to address this software-integration problem through modular molecular and life-science services connected by a shared execution and artifact foundation.

The architecture organizes fourteen scientific service areas (A–N) around shared platform components, including typed contracts, capability registration, Rulebook-governed execution and provenance-bearing artifacts. The implementation is distributed as a public Python repository under the Apache License, Version 2.0. At code-evidence candidate commit `26a0768a303bb5a1e0d95712b8eee294294124b7`, CI run #943 passed all six jobs; the strict all-extras evaluator passed 1,032 tests with zero skips; 162 focused A–N plus analytic/reference checks passed; and package coverage was 83.34%. An independent Ubuntu 24.04 / Python 3.12 reproduction (run #34) passed at the same commit. CORE remains a separate branch and passed 1,035 strict-evaluator tests, 162 focused checks and 83.35% coverage in run #925. Three synthetic demonstrations exercised Sequence, first-order Kinetics and two cross-domain artifact handoffs. Seven additional independent reference runners passed for the specific genetic-code, structure, phylogeny, kinetics-fitting, NB2 omics, PK/PD and molecular-graph checks described below, using Biopython [9], SciPy [10], Biotite [11] and RDKit [12] as reference software. A repeated synthetic scaling profile covered all fourteen services at three input sizes.

The evaluation is engineering evidence, not general scientific validation. Biological truth-set evidence is restricted to two public PDB protein sequences and their length/molecular-mass sub-scope. In the tested global-alignment microbenchmark, Molecularis remained approximately 57–87 times slower than Biopython. The contribution is therefore the software architecture and its demonstrated computational contracts, not a claim of validated autonomous scientific discovery, clinical utility or performance superiority. The code-evidence candidate remains `26a0768a303bb5a1e0d95712b8eee294124b7`; the later documentation/metadata branch head `8b2cd15007029493dceedbbc999f7da80cc3fb6a` also passed CI and independent reproduction. An immutable release tag and DOI archive remain pending.

> **Author note:** This remains a working draft, not a submission-ready manuscript. The initial software and method references are included. The latest captured all-extras environment (CI #960, Python 3.11.18) records Biopython 1.88, SciPy 1.17.1, NumPy 2.4.6, Biotite 1.6.0 and RDKit 2026.9.3; the final line-by-line algorithm-to-implementation mapping, dataset/PDB provenance and NB2/Michaelis–Menten formulation review still require completion. Add the approved release tag/DOI, target-journal formatting and submission-policy checks before submission; the author-approved affiliation is Independent Researcher.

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

Publication candidate commit `26a0768a303bb5a1e0d95712b8eee294294124b7` passed CI [#943](https://github.com/AssayFlux/Molecularis/actions/runs/47133629792): all six jobs succeeded; the strict all-extras evaluator passed 1,032 tests with zero skips; 162 focused checks passed; coverage was 83.34%. Independent Ubuntu 24.04 / Python 3.12 reproduction [#34](https://github.com/AssayFlux/Molecularis/actions/runs/47133629751) also passed at the same commit. CORE remains separate and passed 1,035 strict-evaluator tests, 162 focused checks and 83.35% coverage in run [#925](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657). These are engineering results on separate branches; no merge was performed. The baseline Python-engine job separately reports one skip when PyTorch is absent from that baseline job; the full optional-adapter integration installs the model profile and the strict all-extras evaluator passes without skips.

Latest verified evidence: publication evidence ZIP SHA-256 `6028e77e8a430c433e1d136f11541899d158610fb0207054f681aa0e3ea49c83`; independent-runner evidence ZIP SHA-256 `3ddba3ccf260b528d700aa3ac2600a613a33256d0a51e7166e87b8d00ba72a1e`. The downloaded independent-runner ZIP digest matched GitHub and its internal manifest passed 14/14 entries. The publication evidence ZIP digest matched GitHub and its internal manifest passed 19/19 entries. The ZIP digests match GitHub's published SHA-256 digests; internal manifests passed 19/19 and 14/14 entries, respectively. Both run-metadata files identify the exact publication commit and set `scientific_validation: false`. Artifacts expire 2027-03-03 and remain temporary, not a permanent archive. The runtime SBOM lists 1,310 packages, all with `NOASSERTION` for declared and concluded licenses; this is not a license-compatibility determination.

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

Source code is publicly available at https://github.com/AssayFlux/Molecularis under the Apache License, Version 2.0. Code-evidence candidate `26a0768a303bb5a1e0d95712b8eee294294124b7` passed CI #943 and independent reproduction #34. Later documentation/metadata head `8b2cd15007029493dceedbbc999f7da80cc3fb6a` passed CI #948 and independent reproduction #39; these runs do not replace the pinned code-evidence candidate. CORE remains independently maintained at `5853bb322f1cc5f0087e0799e8d932afc790a3c8`. Neither branch head is an immutable tagged release. The repository now includes Zenodo metadata in `.zenodo.json`; the GitHub-to-Zenodo archive has not been deposited, so no DOI is assigned. The final article must cite the exact tagged release and DOI after archive publication. CI artifacts are temporary and are not a permanent research archive.

## 10. Conclusion

Molecularis provides a modular software foundation for connecting molecular and life-science computational services through shared contracts, artifact provenance and governed workflow execution. This draft reports a bounded set of reproducible workflows and engineering properties while distinguishing those results from independent scientific validation. Future work includes stronger domain benchmarks, broader independent review and closure of the documented platform-acceptance gates.

## References

1. Köster J, Rahmann S. Snakemake—a scalable bioinformatics workflow engine. *Bioinformatics*. 2012;28(19):2520–2522. https://doi.org/10.1093/bioinformatics/bts480.
2. Di Tommaso P, Chatzou M, Floden EW, et al. Nextflow enables reproducible computational workflows. *Nature Biotechnology*. 2017;35:316–319. https://doi.org/10.1038/nbt.3820.
3. Afgan E, Baker D, Batut B, et al. The Galaxy platform for accessible, reproducible and collaborative biomedical analyses: 2018 update. *Nucleic Acids Research*. 2018;46(W1):W537–W544. https://doi.org/10.1093/nar/gky379.
4. Crusoe MR, Abeln S, Iosup A, et al. Methods Included: Standardizing Computational Reuse and Portability with the Common Workflow Language. *Communications of the ACM*. 2022;65(6):54–63. https://doi.org/10.1145/3486897.
5. Moreau L, Missier P, eds. PROV-DM: The PROV Data Model. W3C Recommendation, 30 April 2013. https://www.w3.org/TR/prov-dm/.
6. Soiland-Reyes S, Sefton P, Crosas M, et al. Packaging research artefacts with RO-Crate. *Data Science*. 2022;5(2):97–138. https://doi.org/10.3233/DS-210053.

References [7–18] add the named primary algorithm, software and PDB-record sources used by the bounded evaluation. The CI #948 all-extras environment freeze records Biopython 1.88, SciPy 1.17.1, NumPy 2.4.6, Biotite 1.6.0 and RDKit 2026.9.3 (Python 3.11.18); the independent reproduction #39 used Python 3.12.16. Before submission, complete a line-by-line citation-to-implementation audit, record the reference package versions from the independent runner if required, verify the exact NB2 and Michaelis–Menten model formulations against the validation scripts, verify PDB fixture provenance and apply the selected journal's reference style.

7. Needleman SB, Wunsch CD. A general method applicable to the search for similarities in the amino acid sequence of two proteins. *Journal of Molecular Biology*. 1970;48(3):443–453. https://doi.org/10.1016/0022-2836(70)90057-4.
8. Berman HM, Westbrook J, Feng Z, et al. The Protein Data Bank. *Nucleic Acids Research*. 2000;28(1):235–242. https://doi.org/10.1093/nar/28.1.235.
9. Cock PJA, Antao T, Chang JT, et al. Biopython: freely available Python tools for computational molecular biology and bioinformatics. *Bioinformatics*. 2009;25(11):1422–1423. https://doi.org/10.1093/bioinformatics/btp163.
10. Virtanen P, Gommers R, Oliphant TE, et al. SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*. 2020;17:261–272. https://doi.org/10.1038/s41592-019-0686-2.
11. Kunzmann P, Hamacher K. Biotite: a unifying open source computational biology framework in Python. *BMC Bioinformatics*. 2018;19:346. https://doi.org/10.1186/s12859-018-2367-z.
12. Landrum G, Tosco P, Kelly B, et al. RDKit: Open-source cheminformatics. Software, Zenodo. 2015. https://doi.org/10.5281/zenodo.591637.
13. Teeter MM. Water structure of a hydrophobic protein at atomic resolution: Pentagon rings of water molecules in crystals of crambin. *Proceedings of the National Academy of Sciences*. 1984;81(19):6014–6018. https://doi.org/10.1073/pnas.81.19.6014. PDB entry 1CRN: https://doi.org/10.2210/pdb1CRN/pdb.
14. Vijay-Kumar S, Bugg CE, Cook WJ. Structure of ubiquitin refined at 1.8 Å resolution. *Journal of Molecular Biology*. 1987;194:531–544. https://doi.org/10.1016/0022-2836(87)90679-6. PDB entry 1UBQ: https://doi.org/10.2210/pdb1UBQ/pdb.
15. Kabsch W. A solution for the best rotation to relate two sets of vectors. *Acta Crystallographica Section A*. 1976;32(5):922–923. https://doi.org/10.1107/S0567739476001873.
16. Saitou N, Nei M. The neighbor-joining method: a new method for reconstructing phylogenetic trees. *Molecular Biology and Evolution*. 1987;4(4):406–425. https://doi.org/10.1093/oxfordjournals.molbev.a040454.
17. Robinson MD, Smyth GK. Small-sample estimation of negative binomial dispersion, with applications to SAGE data. *Biostatistics*. 2008;9(2):321–332. https://doi.org/10.1093/biostatistics/kxm030.
18. Michaelis L, Menten ML. Die Kinetik der Invertinwirkung. *Biochemische Zeitschrift*. 1913;49:333–369.
