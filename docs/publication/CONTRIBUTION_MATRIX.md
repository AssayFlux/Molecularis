> **Historical / deferred research note.** This document is retained for context and is not authoritative for the current software-only release. No manuscript, preprint or journal submission is in scope now. Use [the current software release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md) and [release preparation index](README.md) for current status.

# Molecularis software paper — contribution and evidence matrix

**Current measured evidence snapshots:** publication branch `Publication/Software/001` commit `a192455a18e76d993bc11a5c6daba944ad5430ce` (run 47106107763) and CORE commit `b2a28d993154241782827ee5f75ef47e42fc989e` (run 47106095385). Both passed their all-extras suites with zero skips and 162 focused checks.  
**Purpose:** distinguish implemented software from tested engineering behaviour and independently validated scientific claims. This is a publication-planning record, not a certification.

## Proposed central contribution

Molecularis is a Python-first, modular scientific-computing workbench that brings multiple scientific domain services together through shared typed contracts, a local artifact/provenance foundation, capability registration, Rulebook-governed workflow execution and an extensible scientific knowledge/Agentics layer.

The paper must demonstrate the integrated software contribution with reproducible workflows. The existence of fourteen service directories alone is not sufficient evidence of novelty or research utility.

## Contribution-to-evidence matrix

| Proposed contribution | Repository evidence | What can currently be said | Missing evidence / paper action |
|---|---|---|---|
| A–N modular domain architecture | README.md; docs/SERVICE_STATUS.md; docs/REPOSITORY_IMPLEMENTATION_AUDIT.md; python/molecularis/; services/; [DOMAIN_EVALUATION_PLAN.md](DOMAIN_EVALUATION_PLAN.md); [run_domain_evaluation.py](../../scripts/publication/run_domain_evaluation.py) | Fourteen A–N service suites and the full all-extras repository suite passed on both measured branch heads; focused evaluation recorded 145 domain checks plus 17 analytic/reference checks | Exact run reports are archived as CI artifacts; the immutable release/tag remains pending. Do not equate suite passes with complete capability coverage or independent validation |
| Shared Core/MSDE runtime and artifact provenance | Core platform modules; docs/SERVICE_STATUS.md; P0 acceptance report; Sequence and Kinetics demo reports | Clean-checkout Sequence and Kinetics demonstrations passed in CI; a cross-domain demo also completed G→B and B→E artifact handoffs with verified round-trip and parent lineage | Release-tag rerun and persistent DOI archive remain pending; the B→E payload is caller-supplied and not a translation-accuracy claim |
| Capability registry and Rulebook execution | python/molecularis/platform/; service manifests and Rulebooks; CI | All fourteen services registered in the cross-domain clean-checkout demonstration; typed handoff, verification artifact and lineage checks passed | Keep semantic conversions caller-owned; these tests demonstrate software contracts, not scientific equivalence |
| Scientific Knowledge Engine | services/ai/KNOWLEDGE_ENGINE.md; SKE schemas; P1 acceptance evidence | Typed concepts, entities, relations, equations/mechanisms, evidence/provenance and artifact persistence are described as implemented | Add a small curated example package with source citations and permission metadata; obtain domain review before scientific claims |
| Scientific reasoning and construction contracts | python/molecularis/reasoning.py; reasoning schemas and tests; README P2 section | The paper's selected analytic and algorithmic calculations are covered by 17 analytic checks and seven independent reference runners (Biopython, SciPy and RDKit) | Limit correctness claims to the exact algorithms, fixtures and tolerances mapped in `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md` |
| Agentics orchestration | services/ai/P4_FOUNDATION.md; Agentics tests and schemas | Local provider-neutral planning, request-scoped capabilities, schema validation, approval-gated execution and artifact-grounded trace/report contracts are described | Demonstrate a complete deterministic workflow; do not imply production LLM integration, semantic accuracy, autonomous science or hard cancellation |
| A–N integrated workflows | python/molecularis/domain_integration.py; docs/SERVICE_STATUS.md; per-service tests | All A–N service suites pass; clean-checkout Sequence/Kinetics demonstrations and two typed cross-domain artifact handoffs pass on both branches | The cross-domain protein payload is caller-supplied; no biological translation or function claim is made |
| Governed learning foundation | services/ai/P5_LEARNING_FOUNDATION.md; learning module and tests | Permission-gated snapshots, grouped splits, experiment contracts and a bounded binary tabular reference trainer are described | P5 states no dataset bytes or real training run are present and its engineering tests pass in CI; exclude learning-performance claims from Paper 01 |
| Software quality and reproducibility | pyproject.toml; .github/workflows/ci.yml; tests; CITATION.cff; LICENSE; publication demo reports | Publication branch all-extras CI: 1,030 passed, zero skipped; 162 focused A–N/reference checks passed; 83.34% coverage. CORE: 1,033 passed, zero skipped; 162 focused checks; 83.35% coverage. Clean-checkout demos, seven independent reference scripts, 14-domain scaling suite, SBOM and SHA-256 manifest uploaded | Exact evidence is linked to run IDs in the Stage 3–7 evidence report. Immutable release tag, persistent DOI archive and final post-tag verification remain pending |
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

Rows marked as missing evidence must be closed or explicitly excluded from the paper before submission. The manuscript must not claim all A–N services are scientifically validated. The biological truth-set claim is restricted to two PDB protein sequence records; the remaining domains stay explicitly unvalidated. The current tested commit is an evidence snapshot, not a frozen release: immutable tag and DOI archive are still required.
