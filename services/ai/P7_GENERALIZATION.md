# P7 — Generalization and scientific reasoning

## Scope

P7 adds a deterministic reasoning substrate that connects approved SKE knowledge across domains, makes explicit analogical transfers, derives quantities from approved equations, exposes contradictory evidence and evaluates predictors on held-out in-domain and out-of-domain cases.

It is not a trained general intelligence, an autonomous scientific discovery engine, or proof that an analogy is valid.

## Implemented contracts

### Explicit cross-domain transfer

`CrossDomainMapping` requires:
- Distinct source and target domains.
- A source concept, reviewed/approved equation, or reviewed/approved mechanism.
- At least two one-to-one structural correspondences.
- Explicit invariants and target context.
- Target-specific assumptions, testable predictions and falsifiers.
- Reviewer identity and source evidence references.

The engine checks that referenced evidence is active, in an accepted evidence class, applicable to the source domain, tied to the selected principle and backed by sources whose permission is explicit (research-only, redistribution-allowed or training-allowed). Unknown/prohibited sources fail closed.

Output is a `ScientificHypothesis` with epistemic status `hypothesized` and scientific validation `not_validated`. The system does not convert analogy into fact or silently transfer a law across domains.

### Equation derivation

Only approved SKE equations with explicit permitted source records are evaluated. The expression uses the existing restricted `SymbolicExpression` parser; no eval/exec is used. Inputs must be typed quantities matching declared variable dimensions, and the expression's inferred result dimension must match the declared output variable and optional caller expectation. Results retain assumptions, applicability, equation version, sources, evidence and input quantities.

This is a deterministic equation evaluator, not a general theorem prover. It does not prove the equation itself, causal validity or applicability beyond the declared domain.

### Contradiction inventory

The engine reports active/disputed evidence pairs that explicitly contradict each other. It preserves both claims and statuses and never chooses a winner or averages conflicting evidence.

### Held-out generalization evaluation

`evaluate_generalization` requires unique reference cases from both `in_domain` and `out_of_domain` splits. A predictor callback receives only case ID, domain and input payload—not expected outputs or reference evidence. It reports per-case, per-domain and per-split absolute error, MAE, RMSE, maximum error and a caller-declared threshold. Case evidence references are preserved.

Evaluation reports can be persisted in Core ArtifactStore with caller-supplied parent lineage and a SHA-256 report digest.

The evaluator is intentionally model-agnostic. It does not train a model, establish a leakage-resistant split, certify the benchmark set, or establish scientific validity. Split construction and reference provenance remain the benchmark owner's responsibility.

## Bounds and non-claims

- Maximum 128 knowledge packages, 128 mapping requests, 256 generated hypotheses and 1,000 evaluation cases per call.
- No network access, training, generated-code execution, external provider call, publication, wet-lab or clinical action.
- Source permission checks are based on SKE metadata and do not replace legal review.
- A reviewer string is provenance, not institutional identity proof.
- Distinct proposer/verifier process isolation and university review remain P0/institutional gates.
- Analogy quality, model calibration, robustness under distribution shift, scaling and domain-level scientific acceptance require independent benchmarks and expert replication.

## Files

- `python/molecularis/generalization.py` — contracts, engine, evaluation and persistence.
- `tests/test_generalization.py` — deterministic reference, negative, permission, dimensional, contradiction, OOD and lineage tests.
- `services/ai/schemas/scientific-hypothesis-v1.schema.json`
- `services/ai/schemas/p7-generalization-evaluation-v1.schema.json`

## Acceptance

Engineering implementation is considered complete only after all CI profiles pass on the exact PR commit. Scientific/institutional acceptance remains blocked until independent reference suites, cross-domain expert review, leakage audits, calibration/uncertainty studies, scale/recovery testing and P0 institutional controls are accepted.
