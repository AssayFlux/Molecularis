# P4 Agentics Foundation — First Implementation Slice

**Status:** Partial engineering implementation on `agentics/p4-foundation`; not a P4 acceptance claim.

## Implemented in this slice

- Deterministic request interpretation into task kind, A–N domain hints, construction mode, explicit constraints, output hints and clarification questions.
- Capability ranking over the live registered capability catalog only. The ranker cannot invent tools or capability IDs.
- Artifact-field-grounded report rendering using explicit JSON Pointer references. Missing artifacts, invalid pointers and non-finite/non-JSON values fail closed.
- Tests for classification, clarification, bounded input, registered-capability-only selection and evidence pointer validation.

## Deliberate limitations

- The interpreter is lexical and deterministic, not an LLM or a scientific semantic parser. Its confidence is labelled heuristic.
- Capability ranking is a shortlist, not authorization to execute. Existing Workflow v1 validation and externally authenticated one-use approval remain mandatory.
- The report composer copies artifact values; it does not prove semantic entailment between a human-authored label and a field value.
- No scientific facts, laws, datasets, model weights or training permissions are added.
- Provider adapters, schema-constrained tool arguments, durable traces/cancellation and the 50+ adversarial evaluation suite remain open.

## Next implementation slices

1. Add schema-validated structured intent and provider-neutral LLM adapter with deterministic fallback.
2. Add typed capability argument construction from registered JSON schemas and SKE retrieval with source/evidence lineage.
3. Add bounded orchestrator traces, cancellation and policy decisions without bypassing existing Core/MSDE.
4. Add 50+ curated/adversarial evaluations and claim-to-artifact verification.
5. Complete P0 runtime/institutional acceptance independently; no restricted data or model training until approved.
