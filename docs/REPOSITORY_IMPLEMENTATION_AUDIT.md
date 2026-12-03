# Molecularis repository implementation audit

**Audit date:** 2026-12-03  
**CORE documentation-updated snapshot:** `c2d208c495d2c9de58dbcdd86645761dc6a44f86` (code baseline unchanged from the previously audited `0c2ed29849c8c78efafc76742e7affdc6c52ebec`)  
**Publication documentation-updated snapshot:** `5f0f950b956747659da380452483969469edc572` (Kinetics script added at `1aab0b10e85158882843676510b045fe121b2e3b`)  
**Method:** recursive Git tree inventories and review of repository/service status documents, service acceptance records, selected source modules, tests, schemas, benchmarks and CI workflow configuration. This is an engineering repository audit, not a line-by-line formal code review, security certification or scientific peer review.

## Executive result

Molecularis is a substantial implemented Python scientific-computing repository. It is not just a proposal or a collection of empty service folders. Both audited branches contain fourteen scientific service areas (A–N), plus an AI/Agentics service area, with source modules, acceptance documents, schemas, tests and benchmark smoke programs.

The implementation footprint is broad, but a service directory, capability declaration, schema, test or benchmark file does not mean every planned capability is implemented or scientifically validated. Platform-wide P0 remains **NOT ACCEPTED**. Independent domain validation, institutional review and production operational gates remain open or deferred.

## Branch comparison

| Inventory | CORE snapshot | Publication snapshot |
|---|---:|---:|
| Commit | `0c2ed29849c8c78efafc76742e7affdc6c52ebec` | `dbe7ad21768224993bc96c345d795ab4c16d4424` |
| Tracked blobs | 523 | 527 |
| Recursive tree entries including directories | 595 | 600 |
| Python test files matching `tests/test_*.py` | 101 | 101 |
| Python modules under `python/molecularis/` | 96 | 96 |
| Domain service areas A–N | 14 | 14 |
| Additional AI/Agentics service area | 1 | 1 |
| Service acceptance records | 15 | 15 |
| Domain benchmark programs | 14 | 14 |
| GitHub Actions workflows | 2 | 2 |
| Publication-specific docs | 7 | 7 |
| Publication standalone scripts | 0 | 2 (Sequence and Kinetics) |

The publication branch contains four additional tracked blobs relative to the documentation-updated CORE snapshot: `CHANGELOG.md`, `CONTRIBUTING.md`, and the Sequence and Kinetics standalone demonstration scripts. Both branches now contain the seven publication documents. No tracked paths were removed in that comparison.

## CI and branch policy

- The original CORE code baseline had a successful push-triggered CI run on exact commit `0c2ed29849c8c78efafc76742e7affdc6c52ebec`: [run #47047224059](https://github.com/AssayFlux/Molecularis/actions/runs/47047224059). After documentation-only updates, CI on CORE head `c2d208c495d2c9de58dbcdd86645761dc6a44f86` was still in progress at audit time: [run #47048990850](https://github.com/AssayFlux/Molecularis/actions/runs/47048990850).
- No push-triggered CI run was found for the publication snapshot.
- The checked-in CI workflow triggers on pushes to `CORE` and pull requests targeting `CORE`; it does not automatically run on pushes to `publication/software-paper-prep`. A pull request into CORE or a manual workflow dispatch is needed to obtain CI evidence for publication changes.
- The Sequence demo was run by the repository owner in Termux on 2026-12-03 and returned `status: passed`; its JSON output SHA-256 was `20d0f151a38097dc74dc0ead9a42306ac48e72fa726f372c19142894e5ef54ba`, and scientific-result SHA-256 was `a55b351688100b0867b66a38ac345405a0195f6fb2c8381a16cabf77f7513d1a`. This is user-provided run evidence; this audit did not independently reproduce the Termux execution.
- The Kinetics standalone script was added in commit `1aab0b10e85158882843676510b045fe121b2e3b` and subsequently executed by the repository owner in Termux using commit argument `fecf79f109aba4b2be78334e68e4cb530e868207`. The numerical convergence output is recorded in `docs/publication/DEMONSTRATION_PROTOCOL.md` and the manuscript draft. It has not yet been independently reproduced or run in CI on a frozen paper release.

## A–N implementation inventory

All fourteen domains have a service directory, acceptance record, domain Python implementation, schemas/contracts, tests and a benchmark smoke program in the audited tree. Thus **14/14 domains have a concrete engineering implementation footprint**. This is not a claim that every planned feature exists, that all tests passed on both branches, or that every service passed independent scientific acceptance.

| ID | Domain | Implemented engineering slice | Important boundary / pending evidence |
|---|---|---|---|
| A | Molecular | Canonical molecular graph v1, validation Rulebook, schemas, artifacts and graph benchmark | Not a complete chemistry engine; valence, aromaticity, stereochemistry, force fields and energies are not inferred |
| B | Sequence | Canonical sequence artifacts and executable operations; parser/alignment/reference/ORF/GFF3 support | Independent IUPAC/translation-table and edge-case review pending |
| C | Structure | Canonical structure service, parsing/geometry and structural operations | Independent PDB/mmCIF/reference concordance and formal review open |
| D | Chemistry | Native explicit-graph v1 and five registered capabilities; optional RDKit adapter | No full sanitization, quantum chemistry, ADMET or clinical prediction claim |
| E | Protein | Canonical protein artifacts and bounded capabilities; optional ESM/HMMER/motif/design workflows | No folding/function-prediction claim; model weights/databases are operator-supplied |
| F | Genomics | Canonical genome artifacts and bounded QC/ORF/GFF3/variant-related operations | Independent normalization/reference/statistical review pending |
| G | DNA/RNA | Canonical artifacts, transcription, translation, oligo screening and bounded Nussinov folding | No tertiary folding, experimental validation or primer-specificity guarantee |
| H | Simulation | Protocol artifacts, energy-series analysis and GROMACS/OpenMM integration points | No force-field validation, equilibration/convergence, free-energy or experimental-agreement claim |
| I | Kinetics | Reaction-network artifacts, fixed-step mass-action RK4, Michaelis–Menten curve/fitting | No stiffness handling, broad kinetic coverage, experimental parameter accuracy or biochemical mechanism validation |
| J | Omics | Canonical matrix artifacts and bounded normalization/statistical/correlation operations | No DESeq2/edgeR parity or biological discovery validation |
| K | Phylogeny | Canonical aligned-nucleotide artifacts, distance/tree algorithms and tests | Limited supported model scope; no broad model-selection or independent-concordance claim |
| L | Pharmacogenomics | Reference-oriented normalization, star-allele definitions and deterministic matching | No phenotype translation or clinical decision support |
| M | Cohorts | Synthetic cohort/visit artifacts, aggregate, stratification and overlap operations | No patient-data, disclosure-risk or privacy certification |
| N | Workflows | DAG validation, Core Rulebook execution, artifact lineage and Galaxy/FASTA/FASTQ integration points | Orchestration success is not scientific acceptance; recovery/retry/replay evidence remains open |

Treat each service's `ACCEPTANCE.md` as the detailed source of truth for its implemented scope, tests, exclusions and deferred reviews. Historical CI counts in those files apply only to the exact historical commits they name.

## Shared platform and Agentics

| Component | Evidence | Status |
|---|---|---|
| Core/MSDE local runtime | `python/molecularis/platform/` lifecycle facade, typed contracts and Rulebook executor | Implemented local reference runtime |
| Artifact store | SHA-256 objects, SQLite WAL catalog, lineage and integrity checks | Implemented local baseline; recovery certification partial |
| Capability registry / Rulebooks | Runtime registry, typed operations, manifests and Rulebooks | Implemented bounded execution model |
| Query/index facilities | Exact/range SQLite indexes and bounded snapshot query paths | Implemented baseline; native sorted-segment engine not implemented |
| Cross-service integration | Domain integration and typed handoff contracts/tests | Representative engineering handoffs; full semantic A–N workflow acceptance open |
| SKE / P1 | Typed knowledge/evidence contracts and deterministic fixtures | Engineering foundation present; curated authoritative content and expert validation separate |
| P2 reasoning | Deterministic math/statistics/geometry and construction/verifier contracts | Bounded reference primitives, not a universal scientific reasoner |
| P4 Agentics | Provider-neutral local planner, capability shortlist, schema-validated workflow, approval gate, trace/provenance and artifact-grounded report path | Engineering foundation present; no production LLM provider or scientific accuracy benchmark |
| P5 learning | Permission-gated metadata, snapshots, grouped splits, experiment records and bounded tabular logistic baseline | Foundation present; no dataset bytes ingested and no real training run evidenced |
| P6 discovery/construction | Disabled-by-default bounded digital candidate workflows and verifier contracts | Engineering foundation; scientific/institutional gate blocked |
| P7 generalization | Hypothesis/evidence mapping, dimensional checks, contradiction and held-out evaluation contracts | Hypotheses remain unvalidated; independent benchmarks/expert replication required |

## Platform-wide blockers and non-claims

P0 is explicitly **NOT ACCEPTED**. The repository is suitable for controlled engineering development with trusted, reviewed handlers and synthetic/public fixtures, not an isolated multi-tenant service or certified clinical/production environment.

Open or partial areas include real rootless OCI runtime and adversarial process/resource testing; enforceable network egress across every path; institutional identity, key and signature services; encrypted/signed off-host backup and restore drills; complete OS/native SBOM and license/vulnerability review; data/model permission and institutional privacy/ethics approvals; general hard cancellation and replay/dependency invalidation; and independent scientific reference comparisons and domain-expert review.

No claim is made of clinical readiness, validated autonomous discovery, comprehensive scientific correctness across A–N, general-purpose safe execution or certified disaster recovery.

## Documentation drift

The prior `docs/SF0_REPOSITORY_TRUTH_AUDIT.md` and `docs/P0_PLATFORM_AUDIT.md` record older repository snapshots (including 464 and 445 tracked blobs). `docs/SERVICE_STATUS.md` says it was last verified on 2026-11-21. Those remain historical records, not current exact-HEAD inventories. This audit supersedes their snapshot counts for the two commits in the branch comparison above.

## Publication readiness

The defensible first paper is **Molecularis: A Modular Foundation for Reproducible Scientific Computing**. Focus on modular architecture, typed service boundaries, artifact integrity/lineage, Rulebook execution and narrow synthetic Sequence and first-order Kinetics demonstrations.

Before submission:
1. Implement and run the standalone Kinetics demo alongside Sequence.
2. Run both scripts from a clean checkout and archive their JSON outputs, commit/environment and SHA-256 checksums.
3. Measure RK4 step-size convergence and analytic-reference errors; do not fill results by hand.
4. Run focused and full tests on the exact paper commit.
5. Obtain CI evidence on that exact commit (PR into CORE or manual workflow dispatch).
6. Update manuscript Results with measured values only and preserve limitations, citation metadata and a versioned source archive.

## Evidence vocabulary

- **Implemented:** code exists at the cited commit.
- **Engineering-tested:** named tests/CI passed at that commit.
- **Demonstrated:** reproducible example ran and outputs are archived.
- **Independently validated:** independent domain reference or expert review supports the scientific result.
- **Accepted:** named authority formally accepted it.

Never substitute one evidence level for another. Maintain this audit from exact branch/commit, recursive-tree, CI and test evidence.
