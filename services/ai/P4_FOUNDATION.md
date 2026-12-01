# Agentics Molecularis — P4 integrated runtime

**Engineering status:** Implemented and CI-verified on `agentics/p4-completion` at `3e1d2da34656167453a6a02a7d9c00a8bd508381`. GitHub Actions [run #46663153000](https://github.com/AssayFlux/Molecularis/actions/runs/46663153000): all four jobs passed; core suite 933 passed / 12 skipped; sequence, genomics and chemistry optional profiles passed; dependency audit, schema validation, Ruff, compilation and benchmark smoke steps passed.  
**Scientific acceptance:** Not yet accepted. This is an orchestration implementation, not a scientifically validated autonomous researcher.

## Integrated architecture

`python/molecularis/agentics.py` supplies bounded deterministic intent interpretation, domain hints, clarification questions, registry-only capability ranking and an explicit artifact-field renderer.

`python/molecularis/agentics_runtime.py` connects that foundation to existing Molecularis components:

1. **Intent:** interpret the request into a typed task/domain frame. The parser is lexical and explicitly marks confidence as heuristic. Ambiguous requests stop for clarification.
2. **Knowledge:** retrieve only installed Scientific Knowledge Engine packages relevant to the requested domains. Package digests, source IDs, equation assumptions, mechanism references, evidence class/status, uncertainty and applicability are preserved. Retrieved text is labelled untrusted data, never policy.
3. **Tools:** rank only active registry capabilities and expose only the request-scoped shortlist to the provider. Each tool specification includes the exact input and output JSON Schema documents; each proposed operation must use a shortlisted capability with a bound handler.
4. **Arguments:** validate proposed operation parameters against the registered input JSON Schema and validate outputs against the corresponding output schema after execution. Missing or invalid schemas fail closed.
5. **Workflow:** parse and validate the exact Workflow v1 contract, topological dependencies, input keys, operation budget and registered capabilities. Persist the plan through existing `MolecularisAI` and Core ArtifactStore with input lineage.
6. **Approval and execution:** planning never executes. Execution delegates to the existing externally authenticated, single-use approval envelope bound to the exact plan, input identities, capability catalog, resource budget and execution policy. Atomic replay prevention remains in Core.
7. **Answer:** resolve evidence JSON Pointers from actual Core ArtifactStore artifacts, not caller-supplied data. Reports include artifact digest, schema ID and media type. Labels are headings; the composer does not claim semantic entailment.
8. **Trace and bounds:** emit ordered stage events, persist the trace as a Core ArtifactStore artifact parented to the validated plan, cap trace/context size and operation count, and use cooperative cancellation between orchestration stages. The existing synchronous Core executor cannot be interrupted once a handler is running; this is not represented as hard cancellation.

## Provider contract

The runtime accepts a provider-neutral callable receiving a typed `PlannerRequest` containing the bounded request, intent, request-scoped capability shortlist, retrieved SKE context, input artifact IDs and policy limits. It is local-provider-only; external provider egress is explicitly disabled pending P0 institutional approval. SKE packages with unknown or prohibited source permissions are excluded. `DeterministicMockProvider` supplies a reproducible test/development adapter. No vendor SDK, network client, model weights or automatic provider selection is included. A future provider adapter must be explicitly approved and must not bypass workflow/schema/approval checks.

## Versioned contracts

- `services/ai/schemas/agentics-intent-v1.schema.json`
- `services/ai/schemas/agentics-trace-v1.schema.json`
- `services/ai/schemas/agentics-grounded-report-v1.schema.json`
- `services/ai/schemas/agentics-trace-report-v1.schema.json`

## Regression and evaluation coverage

- `tests/test_agentics_core.py`: deterministic intent, capability ranking and pointer contracts.
- `tests/test_agentics_runtime.py`: SKE retrieval, shortlist restriction, schema-constrained planning, approval-gated execution/replay, cancellation boundary, hostile retrieved text, durable trace lineage, artifact-store answer grounding and schema validation.
- 56 deterministic domain/task interpretation cases plus 8 adversarial request cases. These are software-contract tests, not scientific accuracy or model robustness benchmarks.

## Explicit limitations and next gate

- Intent remains a transparent lexical baseline; semantic entity resolution and robust ambiguity handling require measured evaluation.
- The provider interface is pluggable, but no production LLM provider is shipped.
- Schema documents are supplied by the host integration and must be versioned with each capability.
- Cancellation cannot preempt synchronous in-process handlers.
- The answer composer copies artifact values and provenance; it does not infer or verify scientific entailment.
- Curated, source-attributed knowledge population, domain-expert reference comparisons, semantic claim verification, real provider evaluation and P0 institutional/runtime acceptance remain open.
- No training, restricted data ingestion, arbitrary generated-code execution, clinical interpretation or autonomous wet-lab action is authorized by P4.

**Gate decision:** P4 engineering implementation is present; scientific/institutional acceptance remains **NOT YET ACCEPTED** pending CI and independent evaluation.