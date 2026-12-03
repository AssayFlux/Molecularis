# Molecularis software paper — contribution and evidence matrix

**Working baseline:** CORE at the time this preparation branch was created.  
**Preparation branch:** publication/software-paper-prep  
**Purpose:** distinguish implemented software from tested engineering behaviour and independently validated scientific claims. This is a publication-planning record, not a certification.

## Proposed central contribution

Molecularis is a Python-first, modular scientific-computing workbench that brings multiple scientific domain services together through shared typed contracts, a local artifact/provenance foundation, capability registration, Rulebook-governed workflow execution and an extensible scientific knowledge/Agentics layer.

The paper must demonstrate the integrated software contribution with reproducible workflows. The existence of fourteen service directories alone is not sufficient evidence of novelty or research utility.

## Contribution-to-evidence matrix

| Proposed contribution | Repository evidence | What can currently be said | Missing evidence / paper action |
|---|---|---|---|
| A–N modular domain architecture | README.md; docs/SERVICE_STATUS.md; docs/REPOSITORY_IMPLEMENTATION_AUDIT.md; python/molecularis/; services/; [DOMAIN_EVALUATION_PLAN.md](DOMAIN_EVALUATION_PLAN.md); [run_domain_evaluation.py](../../scripts/publication/run_domain_evaluation.py) | Fourteen domain areas have a concrete engineering implementation footprint; one focused service-level pytest module is mapped to each domain for a new commit-pinned evaluation pass | Execute all 14 suites on the frozen paper commit, archive the JSON report and CI evidence, then extend coverage; do not equate focused suite passes with complete capability coverage or independent validation |
| Shared Core/MSDE runtime and artifact provenance | Core platform modules; docs/SERVICE_STATUS.md; P0 acceptance report; Sequence and Kinetics demo reports | Owner-run Sequence and Kinetics examples report artifact round-trip/integrity checks and Rulebook execution; both returned passed in Termux | Archive the actual JSON reports; repeat from a clean frozen release and verify hashes independently |
| Capability registry and Rulebook execution | python/molecularis/platform/; service manifests and Rulebooks; CI | Registered capabilities and typed contracts form a shared execution model | Document exact contract lifecycle and show one complete workflow; quantify validation/error handling |
| Scientific Knowledge Engine | services/ai/KNOWLEDGE_ENGINE.md; SKE schemas; P1 acceptance evidence | Typed concepts, entities, relations, equations/mechanisms, evidence/provenance and artifact persistence are described as implemented | Add a small curated example package with source citations and permission metadata; obtain domain review before scientific claims |
| Scientific reasoning and construction contracts | python/molecularis/reasoning.py; reasoning schemas and tests; README P2 section | Deterministic mathematical/statistical/geometry primitives and proposer/verifier contracts are present | Select a defensible subset for demonstration; compare outputs against independent reference calculations |
| Agentics orchestration | services/ai/P4_FOUNDATION.md; Agentics tests and schemas | Local provider-neutral planning, request-scoped capabilities, schema validation, approval-gated execution and artifact-grounded trace/report contracts are described | Demonstrate a complete deterministic workflow; do not imply production LLM integration, semantic accuracy, autonomous science or hard cancellation |
| A–N integrated workflows | python/molecularis/domain_integration.py; docs/SERVICE_STATUS.md; per-service tests | A–N service integration is present in the engineering architecture | Pick 2–3 reproducible workflows only; report optional dependencies and exact test evidence |
| Governed learning foundation | services/ai/P5_LEARNING_FOUNDATION.md; learning module and tests | Permission-gated snapshots, grouped splits, experiment contracts and a bounded binary tabular reference trainer are described | P5 states no dataset bytes or real training run are present and CI was pending; exclude learning-performance claims from Paper 01 |
| Software quality and reproducibility | pyproject.toml; .github/workflows/ci.yml; tests; CITATION.cff; LICENSE; publication demo reports | Sequence and Kinetics standalone demos have owner-reported successful Termux runs; Kinetics analytic-reference errors and mass-balance residuals are recorded in the manuscript draft | Archive actual JSON outputs, independently reproduce, run full CI on the immutable paper commit, and provide clean install/test instructions, versioned release and archive DOI |
| Platform security / operational readiness | docs/P0_ACCEPTANCE_REPORT.md; docs/P0_PLATFORM_AUDIT.md | P0 is explicitly NOT ACCEPTED / OPEN; execution isolation and recovery controls remain partial | Report as limitations; do not present Molecularis as a certified, multi-tenant, clinical or production-secure platform |

## Claim discipline

Use these labels consistently:

- **Implemented:** code exists in the cited commit.
- **Engineering-tested:** a named automated test or CI run passed on the cited commit.
- **Demonstrated:** a reproducible example has been run and its inputs/outputs are archived.
- **Independently validated:** a domain-appropriate external reference or expert review supports the scientific result.
- **Accepted:** a named acceptance authority has formally accepted it.

Never use one label as a substitute for another. A passing CI run is not scientific validation. A specification, scaffold, manifest or service directory is not proof that a capability is operational.

## Required paper evidence package

1. Immutable Git commit and release tag.
2. Exact environment and installation instructions.
3. Clean-install and full test logs from the paper commit.
4. At least two end-to-end workflows with synthetic or explicitly public data.
5. Inputs, outputs, schemas, artifact hashes and provenance records for each workflow.
6. A small independent reference comparison appropriate to the demonstrated domain.
7. Benchmark scripts, hardware/software environment, repetitions and raw results; no invented speedup claims.
8. Dependency and third-party data/model license inventory.
9. Explicit limitations matching P0, P4 and P5 status.
10. Archived source release and manuscript version.

## Publication gate

Rows marked as missing evidence must be closed or explicitly excluded from the paper before submission. The manuscript must not claim all A–N services are scientifically validated.
