# Molecularis repository implementation audit

**Audit date:** 2026-12-03  
**Audited source ref:** `CORE` at `0c2ed29849c8c78efafc76742e7affdc6c52ebec`  
**Scope:** tracked repository inventory, service implementation evidence, test/CI configuration, platform acceptance, Agentics foundations, publication preparation and documentation drift.  
**Method:** GitHub recursive tree plus source, test, service-acceptance, platform and workflow-document inspection. This is a repository-level engineering audit, not a line-by-line formal code review, security certification or scientific peer review.

## Executive result

Molecularis is a substantial, actively implemented Python scientific-computing repository. It is not merely a proposal or a collection of empty service folders. The audited `CORE` tree contains **515 tracked files** (586 tree entries including directories), **101 test modules/files matching `tests/test_*.py`**, **96 Python modules under `python/molecularis/`**, **14 domain benchmark programs**, and **15 service areas**: fourteen scientific domains (A–N) plus Agentics/AI.

The evidence supports a broad engineering implementation across A–N, but it does **not** support saying that all capabilities are fully implemented, all tests pass on every branch, or all science is independently validated. Service-specific acceptance records describe narrow v1 scopes and explicit exclusions. Platform-wide P0 remains **NOT ACCEPTED**. Scientific review, external reference concordance, institutional review and production operational gates remain open or deferred.

## Audited branch and reproducibility snapshot

| Item | Result |
|---|---|
| CORE audited commit | `0c2ed29849c8c78efafc76742e7affdc6c52ebec` |
| Tracked blobs | 515 |
| Python test files (`tests/test_*.py`) | 101 |
| `python/molecularis/*.py` modules (recursive) | 96 |
| A–N service areas | 14 |
| Additional AI/Agentics service area | 1 |
| Service acceptance records | 15 |
| Domain benchmark programs | 14 |
| GitHub Actions workflows | 2 |
| Current CORE push CI | Success, run [#47047224059](https://github.com/AssayFlux/Molecularis/actions/runs/47047224059), exact audited commit |
| Publication-prep branch CI | No push run found; workflow currently targets pushes to `CORE` and pull requests into `CORE` |

The CI result above establishes that the configured workflow completed successfully on the audited CORE commit. It does not establish scientific validity, exhaustive test coverage, production readiness or the state of a different commit.

## A–N implementation inventory

All fourteen domain areas have a service directory, an acceptance record, domain Python implementation, schemas/contracts, tests and a benchmark smoke program in the audited tree. This means **14/14 domains have a concrete engineering implementation footprint**. It does not mean every planned feature within each domain exists or that every service has passed every independent acceptance gate.

| ID | Domain | Engineering implementation evidenced | Important boundary / remaining validation |
|---|---|---|---|
| A | Molecular | Canonical molecular graph v1, validation Rulebook, schemas, artifacts, tests and graph benchmark | Not a complete chemistry engine; valence, aromaticity, stereochemistry, force fields and energetic properties are not inferred; independent scientific approval pending |
| B | Sequence | Canonical sequence artifacts and executable sequence operations, plus parser/alignment/reference/ORF/GFF3 support | Independent IUPAC/translation-table and edge-case review remains pending |
| C | Structure | Canonical structure service, parsing/geometry and structural operations with tests/benchmark | Independent PDB/mmCIF/reference concordance and formal review remain open |
| D | Chemistry | Native explicit-graph v1 and five registered capabilities; optional RDKit adapter | No claim of full chemical sanitization, quantum chemistry, ADMET or clinical prediction; independent review deferred |
| E | Protein | Canonical protein artifacts and bounded service capabilities; optional ESM/HMMER/motif/design workflows | No folding, function-prediction or calibrated-confidence claim; optional weights/databases are operator-supplied; scientific review pending |
| F | Genomics | Canonical genome artifacts and bounded QC/ORF/GFF3/variant-related operations | Independent normalization/reference/statistical review and performance acceptance pending |
| G | DNA/RNA | Canonical DNA/RNA artifacts, transcription, reverse transcription, translation, oligo screening and bounded Nussinov folding | No NUPACK/NUAD parity, tertiary folding, experimental validation or primer-specificity guarantee |
| H | Simulation | Protocol artifacts, energy-series analysis and GROMACS/OpenMM integrations | No force-field validation, equilibration/convergence, free-energy or experimental-agreement claim |
| I | Kinetics | Reaction-network artifacts, mass-action fixed-step RK4, Michaelis–Menten curve and fitting capabilities | No automatic stiffness handling, broad kinetic coverage, experimental parameter accuracy or biochemical mechanism validation |
| J | Omics | Canonical matrix artifacts and bounded CPM/CLR, differential-expression/statistical and correlation operations | No DESeq2/edgeR parity or biological discovery validation; specialist reference comparisons remain required |
| K | Phylogeny | Canonical aligned-nucleotide artifacts, distance/tree algorithms and tests | Supported distance model is limited (JC69); no broad model selection or independent concordance claim |
| L | Pharmacogenomics | Reference-oriented normalization, star-allele definition ingestion and deterministic matching | No phenotype translation or clinical decision support; PharmVar/CPIC/DPWG concordance and clinical review pending |
| M | Cohorts | Synthetic cohort/visit artifacts and bounded aggregate, stratification and overlap operations | No patient-data, disclosure-risk, privacy certification or clinical-use claim |
| N | Workflows | DAG validation, Core Rulebook execution, artifact lineage and Galaxy/FASTA/FASTQ integration points | Orchestration success is not scientific acceptance; live Galaxy, retry/replay/cancellation and end-to-end recovery evidence remain open |

**Interpretation:** the engineering base is broad, but each service has a bounded v1. Treat service-level acceptance records as the authoritative list of supported operations and non-goals. Do not convert the presence of a module, schema, benchmark or roadmap item into an implementation claim.

## Shared platform and Agentics

| Component | Repository evidence | Current status |
|---|---|---|
| Core/MSDE local runtime | `python/molecularis/platform/`, lifecycle facade, contracts and Rulebook executor | Implemented local reference runtime |
| Artifact store | `platform/store.py`, content-addressed SHA-256 objects, SQLite WAL catalogue, lineage and integrity checks | Implemented local baseline; recovery certification remains partial |
| Capability registry / Rulebooks | Runtime registry, typed operations, service manifests and Rulebooks | Implemented bounded execution model |
| Query/index facilities | Exact/range SQLite indexes and bounded snapshot query paths | Implemented bounded baseline; native sorted-segment engine is not implemented |
| Cross-service integration | Domain integration and typed handoff contracts/tests | Representative engineering handoffs exist; complete semantic A–N workflow acceptance remains open |
| SKE / P1 | Typed scientific knowledge/evidence contracts and deterministic fixtures | Engineering foundation present; curated authoritative scientific content and expert validation remain separate |
| P2 reasoning | Deterministic mathematical/statistical/geometry and construction/verifier contracts | Bounded reference primitives present; not a universal scientific reasoner |
| P4 Agentics | Local provider-neutral planner contract, bounded capability shortlist, schema-validated workflow, approval gate, trace/provenance and artifact-grounded report path | Engineering foundation present; no production LLM provider/model weights or scientific accuracy benchmark |
| P5 learning | Permission-gated dataset metadata, immutable snapshots, grouped splits, experiment records and bounded binary tabular logistic baseline | Foundation implemented; no dataset bytes acquired/ingested and no real training run evidenced |
| P6 discovery/construction | Disabled-by-default bounded digital candidate workflows, review callbacks and verifier contracts | Engineering foundation present; domain scientific/institutional gate blocked |
| P7 generalization | Hypothesis/evidence mapping, dimensional checks, contradiction and held-out evaluation contracts | Engineering foundation present; hypotheses remain unvalidated; independent benchmarks and expert replication required |

## Platform-wide blockers and non-claims

The P0 acceptance report explicitly remains **NOT ACCEPTED**. The repository is suitable for controlled engineering work with trusted, reviewed handlers and synthetic/public fixtures, not an isolated multi-tenant service or certified clinical/production environment.

Open or partial areas include:

- Real rootless OCI runtime integration and adversarial process-tree/resource/failure tests. The OCI adapter and restrictive invocation policy are not equivalent to a proven host sandbox.
- Enforceable network-egress controls across every execution path, not only selected adapters.
- Institutional identity, key management and signature verification; an application-level approval flag is not an identity provider.
- Encrypted/signed off-host backup, restore drills and crash-boundary/recovery acceptance.
- Complete OS/native dependency SBOM, package hashes/publisher attestations, vulnerability and license-policy review.
- Dataset/model permission verification and institutional privacy/ethics approvals.
- General hard cancellation, deterministic replay/dependency invalidation and complete end-to-end workflow recovery semantics.
- Independent scientific references, domain-expert review, uncertainty/sensitivity and experimental validation where the claim requires it.

No claim is made of clinical readiness, validated autonomous discovery, comprehensive scientific correctness across A–N, general-purpose safe execution, or a certified disaster-recovery system.

## Test, CI and benchmark interpretation

- The tree contains 101 Python test files; this is an inventory count, **not** a claim that 101 files or every test passed in the same run.
- CORE's configured GitHub Actions workflow succeeded on the exact audited commit (run #47047224059). Consult that run for its actual job logs and counts.
- CI is configured for pushes to `CORE` and pull requests targeting `CORE`; a push to `publication/software-paper-prep` does not automatically receive the same CI run.
- Fourteen domain benchmark smoke programs are present. Smoke execution demonstrates bounded program execution, not a comparative performance study, statistically powered benchmark or speedup.
- Historical CI records in service acceptance documents refer to their recorded historical commit SHAs. Do not report their test counts as results for the current HEAD unless the SHA matches.

## Documentation drift found

The previous repository truth and platform audit documents describe older snapshots (including tracked-file counts of 464 and 445) and `docs/SERVICE_STATUS.md` records a last-verification date of 2026-11-21. Those documents remain useful historical records but are not a current exact-HEAD inventory. This audit supersedes their snapshot counts for the audited CORE commit; it does not erase their historical evidence.

Use this document as the current repository-level implementation map until the next audit. Update it only from a recursive tree and exact-commit CI/test evidence. Update service-specific acceptance records when their actual code/tests/status change.

## Publication readiness

The repository has the foundations for a software-methods/research-software paper, but it is not submission-ready merely because the project is large. The defensible first paper is:

**Molecularis: A Modular Foundation for Reproducible Scientific Computing**

Focus on modular architecture, typed service boundaries, artifact integrity/lineage, Rulebook execution and two narrow reproducible synthetic demonstrations (sequence and first-order kinetics). Do not claim independent validation of all fourteen domains or validated autonomous discovery.

Before submission, the paper branch must have:
1. A reproducible Kinetics demo script alongside the Sequence demo.
2. Clean-install execution of both scripts from a fresh checkout.
3. Archived JSON outputs, exact commit/environment and SHA-256 checksums.
4. A measured RK4 step-size convergence table and analytic reference errors.
5. Focused and full test runs on the exact paper commit.
6. A CI run on that exact commit (e.g. a pull request into CORE or manually dispatched workflow).
7. Updated manuscript Results with measured values only, explicit limitations, citation metadata and a versioned source archive.

The Sequence demo was run by the repository owner in Termux on 2026-12-03 and returned `status: passed`; the reported output and scientific-result hashes are user-provided run evidence. This audit did not independently reproduce that Termux run. At the audited publication branch commit, the Kinetics standalone demo script was not yet present.

## Audit maintenance

Record the branch, exact commit SHA, recursive-tree counts, workflow run IDs, test counts and known limitations on every revision. Never mark an item complete based solely on a plan, README statement, service directory, schema or benchmark file. Separate **implemented**, **engineering-tested**, **demonstrated**, **independently validated** and **formally accepted**.
