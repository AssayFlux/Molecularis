# P6 — Controlled scientific discovery and design

**Engineering scope:** bounded digital candidate exploration, pre-generation controls, external authorization/review callbacks, independent verifier contracts, tamper-evident reports and Core ArtifactStore lineage.  
**Scientific status:** not accepted. P6 does not establish that a candidate is physically realizable, chemically stable, biologically functional, experimentally safe or novel.

## Implemented engine

`python/molecularis/discovery.py` builds on the existing P2 `ConstructionTask`, `ConstructionCandidate`, constraints, objectives and `IndependentVerification` contracts. It does not introduce a second scientific reasoning runtime.

### Fail-closed policy

- Discovery is disabled by default.
- Every enabled policy names one domain and a declared risk tier.
- Only digital-only exploration is supported.
- Human review and domain-safety review are mandatory and cannot be disabled.
- Policy requires separate authorization, human-review and safety-review references.
- Deployment callbacks must verify the references against the institution's actual identity, authorization and safety-review systems. Test callbacks are not institutional approval.
- No wet-lab, clinical, synthesis, procurement, external network or other consequential action is implemented.

### Bounded candidate proposal

The current reference proposer enumerates a deterministic Cartesian grid of finite numeric variables:
- 1–6 dimensions.
- 2–64 points per dimension, subject to a maximum 64-candidate total policy budget and task budget.
- Explicit finite lower/upper bounds.
- Existing hard constraints reject infeasible candidates before verification.
- Existing symbolic objective expressions are evaluated with deterministic lexicographic ordering; no hidden model ranking or objective normalization.
- Candidate representation, assumptions and source/evidence references are retained.

This is a general numerical exploration baseline. It does **not** yet construct molecular graphs, chemical structures, protein sequences, nucleic-acid sequences, reaction mechanisms or physical simulations. Those require domain-owned construction adapters and scientific constraints rather than a generic generator.

### Independent screening

Every hard-constraint-feasible candidate is sent to a separately declared verifier callback. The verifier must return the existing typed `IndependentVerification` contract with a distinct verifier identity and method plus evidence references. Failed checks are recorded as rejected candidates. The coordinator cannot treat proposer/verifier labels as proof of actual process or credential isolation; deployment must enforce that separation.

### Audit and persistence

The versioned `molecularis.discovery-report.v1` records:
- Task, domain and policy identity.
- Authorization, human-review and safety-review references.
- Candidate values, assumptions, source/evidence references and content digest.
- Objective values and hard-constraint status.
- Verifier identity/method, check IDs, outcome and verification evidence.
- Explicit disposition and `publication_state=not_published`.

Reports are validated against their canonical SHA-256 digest and can be persisted through the existing Core ArtifactStore with caller-supplied parent artifact lineage. Persistence does not publish or scientifically certify a candidate.

## Schemas and tests

- `services/ai/schemas/discovery-report-v1.schema.json`
- `tests/test_discovery.py`

Tests cover deterministic enumeration, hard-constraint rejection, disabled-by-default behavior, external authorization and review failures, budget bounds, verifier identity mismatch, verifier rejection, report tampering and ArtifactStore lineage.

## Remaining P6 acceptance work

- Domain-by-domain risk register and reviewed policies for A–N, including separate chemical, biological, clinical, cohort/privacy and simulation risk controls.
- Institutional identity/PKI-backed authorization and human/safety review callbacks; real verifier isolation and audit of reviewer roles.
- Domain-owned candidate constructors and independent validators for molecular graphs, chemistry, sequence, structure, simulation and other selected domains.
- Adversarial screening, out-of-domain handling, uncertainty propagation, candidate diversity/novelty analysis and reference comparisons.
- Qualified chemical/biosecurity/safety review where relevant, and institutional approval before enabling any real research deployment.
- Independent scientific evaluation and university acceptance.

## Operational restrictions

- Leave discovery disabled unless an institutionally approved deployment explicitly enables a reviewed domain policy.
- Use synthetic or explicitly public, permission-cleared inputs only under existing P0/P5 controls.
- Do not use the numeric toy proposer as a substitute for domain science.
- Do not execute generated code, perform synthesis, trigger wet-lab/clinical workflows or take external actions.
- A passed software verifier fixture is not independent scientific validation.
- P0 institutional acceptance remains open and is not waived by P6.

**P6 engineering foundation:** merged into `CORE` in PR #21; CI run [#46844084906](https://github.com/AssayFlux/Molecularis/actions/runs/46844084906) passed all four profiles (core 951 passed / 12 skipped; 78 schemas validated).  
**P6 scientific/institutional gate:** BLOCKED. No domain is approved for autonomous discovery, publication, experimental action or clinical use.
