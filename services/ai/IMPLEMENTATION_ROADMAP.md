# Agentics Molecularis — Scientific Foundation Implementation Roadmap

**Authority:** Subordinate to [Agentics Molecularis Master Plan](../../docs/AGENTICS_MOLECULARIS_MASTER_PLAN.md).  
**Purpose:** Turn the scientific foundation and tool catalog into a sequenced, testable implementation.

## 1. Target modular architecture

The following is a logical package boundary. Preserve current Core/MSDE, artifact, catalog, workflow and A–N service implementations; do not create parallel infrastructure.

```text
python/molecularis/
├── ai.py                         # Existing planner and approval-gated execution
├── bootstrap.py                  # Existing platform bootstrap
└── scientific/
    ├── contracts/                # Typed scientific artifacts and schemas
    ├── knowledge/                # SKE entities, relations, equations, evidence
    ├── units/                    # Quantities, dimensions, conversions
    ├── math/                     # Symbolic and numerical calculation adapters
    ├── statistics/               # Statistical inference and uncertainty
    ├── physics/                  # Physics model and solver adapters
    ├── chemistry/                # Chemistry model and tool adapters
    ├── biology/                  # Biological knowledge and computation adapters
    ├── geometry/                 # Spatial, graph and topology construction
    ├── optimization/              # Constraints, objectives and search
    ├── simulation/               # Simulation contracts and execution adapters
    ├── construction/             # Reconstruction/generalization/exploration
    ├── verification/             # Independent checks and domain Rulebooks
    ├── tools/                    # Registry, manifests and adapter loading
    ├── provenance/               # Bridges to existing artifact lineage
    └── evaluation/               # Benchmarks, uncertainty and regression suites
```

Create these modules incrementally when their contracts and tests are ready. Do not create empty package directories or placeholder modules merely to match this diagram.

## 2. Shared scientific contracts

Define versioned schemas for:
- Scientific objective and constraints.
- Quantity, unit, dimension and coordinate/reference system.
- Scientific concept, entity, relation and domain package.
- Equation/law/mechanism with variables, assumptions and validity domain.
- Evidence/source record and knowledge version.
- Derivation trace and computation record.
- Candidate, objective, constraint result and uncertainty.
- Simulation configuration and result.
- Verification check, threshold, evidence and decision state.
- Tool manifest, environment and resource declaration.
- Claim-to-artifact report mapping.

Contracts must be domain-extensible and must not erase domain-specific semantics.

## 3. Sequential implementation phases

### SF0 — Repository and dependency audit
- Inventory current scientific libraries, wrappers, service registrars and tests.
- Map existing A–N capabilities to the scientific discipline catalog.
- Identify duplicates, unsupported wrappers, version conflicts and license obligations.
- Record actual installed/optional/external status; do not infer it from documentation.
- Freeze a minimal dependency baseline.

**Gate:** evidence-backed inventory and dependency decision record.

### SF1 — Scientific type system and units
- Implement typed quantities, dimensions, unit conversion and validation.
- Define coordinate/reference conventions and numeric precision policy.
- Define scientific artifact envelopes and epistemic/evidence classes.
- Add schema validation, round-trip and invalid-unit tests.

**Gate:** invalid dimensions/units and malformed artifacts are rejected; provenance survives serialization.

### SF2 — Knowledge and evidence substrate
- Implement typed entities, concepts, relations and domain namespaces.
- Represent equations, laws, mechanisms, assumptions and applicability domains.
- Add source/license/provenance records, versioning and contradictory claims.
- Support deterministic query and package loading.
- Integrate with existing artifact store and lineage.

**Gate:** a versioned scientific knowledge package can be ingested, queried, serialized and traced without losing meaning.

### SF3 — Mathematical computation foundation
- Add symbolic expressions and derivation records.
- Add numerical linear algebra, integration, root finding and optimization adapters.
- Add dimensional analysis and unit-aware calculation.
- Record tolerances, precision, convergence and numerical error.
- Test known analytical solutions and failure/ill-conditioning cases.

**Gate:** reproducible calculations with explicit units, tolerances and error behavior.

### SF4 — Statistics and uncertainty
- Add descriptive/inferential statistics, distributions and estimation.
- Add hypothesis testing, regression and multiple-testing controls.
- Add Bayesian methods only with explicit priors/model assumptions.
- Add uncertainty propagation, calibration and sensitivity analysis.
- Add leakage-resistant benchmark and experiment-design contracts.

**Gate:** reference statistical cases reproduce expected results and disclose assumptions/uncertainty.

### SF5 — Physics, chemistry and domain simulation adapters
- Prioritize tools against A–N needs and actual research use cases.
- Implement isolated adapters for selected solvers and packages.
- Validate boundary/initial conditions, units, parameters and supported ranges.
- Preserve input/output files, logs, executable/checkpoint identity and environment.
- Add independent physical/chemical invariants and reference cases.

**Gate:** each enabled adapter passes domain-specific positive, negative, boundary and reproducibility tests.

### SF6 — Construction and optimization
- Implement candidate and construction task contracts.
- Support reconstruction, generalization and bounded exploration.
- Add graph/geometry/sequence-specific construction primitives.
- Define objective functions, hard constraints, search budgets and stopping criteria.
- Keep proposal and verification implementations separate.

**Gate:** at least two distinct domains produce reproducible candidates that pass independent checks appropriate to their declared claims.

### SF7 — A–N integration
- Map each service to shared contracts and its own domain package.
- Preserve service-owned equations, rules, thresholds and acceptance criteria.
- Add cross-service artifact handoff and provenance continuity.
- Exercise real, typed workflows across multiple services.

**Gate:** every service demonstrates its supported lifecycle; cross-service handoffs preserve meaning and lineage.

### SF8 — Learning and model governance
- Implement approved data-source registry and ingestion policy.
- Add dataset manifests, licenses, deduplication and leakage checks.
- Establish baseline model evaluations before any fine-tuning.
- Add model registry, reproducible training manifests, regression tests and rollback.
- Treat retrieval/knowledge updates separately from model-weight updates.

**Gate:** an update is reproducible, permission-cleared, benchmarked and reversible.

### SF9 — Agentics orchestration
- Connect intent interpretation and planner to typed scientific knowledge and tool manifests.
- Build pre-generation auditor and post-generation independent verification coordinator.
- Bind approval to plan, inputs, tool versions, data egress and resource envelope.
- Generate artifact-grounded reports with explicit evidence classes.
- Add adversarial and out-of-domain evaluations.

**Gate:** every scientific workflow is auditable, policy-controlled and evaluated; unsupported claims fail the curated suite.

## 4. Initial priority by scientific return

1. Units, dimensions, typed quantities and reference systems.
2. Numerical and symbolic mathematics.
3. Statistics, uncertainty and experimental design.
4. Knowledge/evidence/provenance representation.
5. Constraint solving and optimization.
6. Graph, geometry and topology primitives.
7. Selected physics and chemistry simulation adapters.
8. Domain-specific A–N integration.
9. Model training and specialized AI.
10. Controlled discovery capabilities.

## 5. Dependency and tool adoption rules

- Scientific tool selection is driven by an identified service requirement and measurable gap.
- Avoid multiple libraries with overlapping responsibilities unless interoperability or performance requires them.
- Optional scientific engines belong in extras or isolated execution environments.
- GPU/HPC and licensed checkpoints require separate deployment and legal review.
- No dependency is added solely because it is popular or appears in this catalog.
- Pin and test versions; record SBOM/license data and security advisories.
- External engine failure must be explicit; do not silently substitute a method with different scientific semantics.

## 6. Required phase report

Every phase report must list exact files, implementation status, dependencies and licenses reviewed, tests and exact results, CI commit/run, benchmark evidence, scientific limitations, unresolved risks and gate state. A planned adapter is not an integrated adapter; an integrated adapter is not a validated scientific method.


## Alignment with the governing P0–P7 plan

This document is a subordinate implementation breakdown, not a second roadmap. The [Agentics Molecularis Master Plan](../../docs/AGENTICS_MOLECULARIS_MASTER_PLAN.md) v2.1 controls phase order and acceptance.

- **SF0** is the first repository/dependency audit task inside governing **P0**; P0 also includes cross-service integration, threat modelling, isolation, failure handling and artifact recovery.
- **SF1–SF2** implement the core of governing **P1** (typed scientific contracts and the Scientific Knowledge Engine).
- **SF3–SF5** provide mathematical, statistical and domain-computation foundations that support governing **P1/P2**.
- **SF6** maps to governing **P2** (shared construction, constraints, optimization and evaluation).
- **SF7** maps to governing **P3** (A–N integration).
- **SF8** maps to governing **P5** (permission-aware data/model governance).
- **SF9** maps to governing **P4** (Agentics orchestration); it must not jump ahead of P0–P3.

The implementation baseline is Python. Do not create speculative C++, Rust or other-language packages. Candidate scientific tools remain optional until the audit proves a need and license/version/security/verification requirements are satisfied.


## Implementation status — 2026-11-22

### SF1 — Scientific type system and units: engineering complete

Implemented in `python/molecularis/knowledge.py`:
- Canonical SI dimension algebra, finite typed quantities and quantity JSON round-trip serialization.
- Built-in base/common units, safe compound-unit parsing, conversion and incompatible-dimension rejection.
- Coordinate reference metadata.
- Versioned scientific package serialization and JSON Schema contracts.
- Positive/negative unit and round-trip tests.

### SF2 — Knowledge and evidence substrate: engineering complete

Implemented in `python/molecularis/knowledge.py` and integrated with Core ArtifactStore:
- Concepts, entities, relations and domain namespaces.
- Equation and law records with typed variables, assumptions, applicability and source references; ordered mechanism steps with typed entity and evidence references.
- Evidence classes/statuses, uncertainty, source/license/permission metadata and explicit contradiction links.
- Immutable package identity/version and deterministic query interfaces.
- ArtifactStore persistence, caller-supplied parent lineage and verified artifact loading.
- A–N domain ownership map.

**Verification:** GitHub Actions [run #45045807328](https://github.com/AssayFlux/Molecularis/actions/runs/45045807328), tested commit `819eb1fff6785fa49530ab5bf8b30e5280111712`: 769 passed, 12 skipped, 0 failed; schema validation, Ruff, compilation, benchmark smoke tests and optional Chemistry/Genomics/Sequence profiles passed.

**Boundary:** SF1–SF2 establish a knowledge representation substrate, not a symbolic math engine, general reasoning system, comprehensive ontology, scientific truth oracle or trained model. P2 has now implemented reference-level SF3 (symbolic/numerical mathematics), SF4 (statistics and uncertainty), and SF6 (constraints, optimization and construction contracts); see the P2 implementation record below. SF5 domain solver adapters, SF8 learning/model governance and SF9 Agentics orchestration remain future work. SF7/P3 now has an A–N integration implementation; see the P3 integration record below. P0 platform safety/integration/recovery gates remain open and must be addressed before production deployment or progression into P4/model training.


## P2 implementation record — shared reasoning and construction

**Integration record:** initial P2 implementation merged through PR #17; expanded statistical, verification and schema hardening committed to CORE.

Implemented in python/molecularis/reasoning.py and exported from python/molecularis/__init__.py:

- Safe arithmetic expression AST; no Python eval/exec, function calls, attribute access, indexing or arbitrary code execution.
- Deterministic derivation trace construction with explicit variables, assumptions, source references and P1 SI-dimension inference.
- Bisection root solver with bracket checks, a partial-pivot dense linear-system solver, composite Simpson integration with Richardson error estimate, finite values, tolerances, iteration budgets, residuals and termination states.
- Descriptive statistics, Pearson correlation, Welch unequal-variance hypothesis tests, simple OLS regression with classical confidence intervals, Benjamini–Hochberg FDR correction, explicit-prior Beta–Binomial Bayesian posterior with credible interval, seeded percentile bootstrap, first-order independent uncertainty propagation, deterministic-seed Monte Carlo, local sensitivity, binary probability calibration and normal-approximation two-group power/sample-size planning.
- Deterministic graph adjacency/degrees/components/shortest paths/cycle rank; unit and coordinate-frame-safe 3D vector geometry; hard/soft constraints, weighted multi-objective bounded grid search, deterministic enumeration and explicit no-feasible/budget-exhausted states.
- Reconstruction/generalization/exploration task contracts, bounded candidate contracts, pre-publication constraint audit and independent verifier contracts that require a distinct verifier identity/method, explicit checks and evidence references.
- Versioned contract schema at services/ai/schemas/scientific-reasoning-v1.schema.json, including graph, vector and numerical result contracts.
- Two contract-level proposer/verifier fixtures: sequence alphabet checking and chemical-formula element-count consistency.

**Scientific boundary:** the expression language is intentionally small and is not a general CAS; bisection requires a continuous function with a sign-changing bracket; grid search is for bounded low-dimensional reference problems and does not guarantee a global optimum beyond enumerated grid points; uncertainty routines rely on stated independence/distribution/local-linearity assumptions; calibration metrics require representative labelled binary outcomes. The statistical routines document their sampling/model assumptions and are not substitutes for design-specific review; the normal-approximation power method is not appropriate for every endpoint or design; the Beta–Binomial method is limited to exchangeable Bernoulli outcomes and a declared conjugate prior. Verifier identity/method separation is a software contract, not proof of organizational independence. The two domain fixtures establish engineering separation only, not physical/chemical validity or experimental confirmation.

**Gate state: ENGINEERING PASSED.** GitHub Actions [run #45049391363](https://github.com/AssayFlux/Molecularis/actions/runs/45049391363) on tested commit `4bf332e9b1161d111a047517e5a5212e9e51a2d9`: 804 passed, 12 skipped, 0 failed; 67 JSON schemas validated; Ruff error/F checks, benchmark smoke tests and Chemistry/Genomics/Sequence optional profiles passed. P0 remains open; this P2 implementation does not certify platform isolation, full cross-service integration, recovery or production readiness.


## P3 implementation record — A–N domain integration

**Implementation:** `python/molecularis/domain_integration.py` composes the fourteen existing domain registrars on one started Core/MSDE platform, validates the resulting capability inventory, exposes A–N domain profiles, and seeds fourteen immutable assertion-free KnowledgePackage framework manifests. It does not replace native domain algorithms or invent scientific facts.

**Typed handoff:** `create_domain_handoff` requires an existing source artifact owned by an integrated domain, a different target domain, a registered target schema/media type, caller-supplied canonical JSON target representation, explicit transformation ID/version and assumptions, an epistemic evidence class, and a passed verification artifact with verifier/method/evidence references. Source, verifier and cited evidence artifacts are retained as lineage parents. The target service's native metadata is caller-supplied so its own loader can independently validate the resulting artifact. Semantic conversion remains caller-owned.

**Engineering fixtures:** sequence→protein and DNA/RNA→sequence typed handoffs; a synthetic contract-only matrix covers all 182 ordered A–N pairs, preserving registered target schema/media identity and source/verifier/evidence lineage. Negative fixtures cover failed verification, target-schema mismatch and duplicate bootstrap; all fourteen native services register together and seed assertion-free knowledge framework packages. The 182-pair matrix proves transport/provenance contracts only, not scientific semantic conversion. Existing per-service tests remain the domain lifecycle regression baseline.

**Important boundary:** verifier metadata is a traceability/software contract, not proof of independent organizational verification. The framework packages contain zero scientific assertions until licensed, permission-checked and source-attributed knowledge is curated. Cross-domain engineering tests do not establish scientific correctness. P0 platform safety, integration and recovery remain open; independent university/domain review is separate.

**P3 engineering gate: PASSED.** GitHub Actions [run #45086735252](https://github.com/AssayFlux/Molecularis/actions/runs/45086735252) on exact integration commit `c71d05aaec26d93915e03e54d3e8227865fa0ad7`: core 810 passed/12 skipped; Genomics 811/11; Chemistry 818/4; Sequence 813/9 (4 existing warnings); 68 schemas validated; Ruff error/F checks and Python compilation passed. This is an engineering gate only; source-backed knowledge population, independent scientific review and P0 platform safety/integration/recovery remain open.


## P0 follow-on engineering record — 2026-11-23

- Added mandatory externally verified execution approvals bound to approval ID, principal, exact workflow/plan, input artifact identities, active capability catalog, execution policy and resource budget. A Boolean approval flag is no longer accepted.
- Added opt-in OCI sandbox invocation for digest-pinned images with network disabled, read-only root, dropped capabilities, no-new-privileges, non-root UID/GID and CPU/memory/PID/tmpfs/time bounds. Not yet integrated into ordinary capability dispatch.
- Added a synthetic 182 ordered-pair A–N transport/provenance matrix. It does not prove scientific semantic conversion.
- Added SPDX 2.3 inventory of installed Python distributions and declared dependency edges, published as a CI artifact.
- Added operator runbook for audit, backup, restore drills and corruption response.

**Verification:** GitHub Actions [run #45088241792](https://github.com/AssayFlux/Molecularis/actions/runs/45088241792) on exact commit `2c9ae812ec7ecf213ca8fbc4303132e5e34b43a3`: core 817 passed/12 skipped; Genomics 818/11; Chemistry 825/4; Sequence 820/9 (4 existing warnings); 69 JSON schemas validated; installed-environment SPDX 2.3 inventory generated (43 Python distributions); Ruff, compilation and benchmark smoke steps passed. External identity, egress, real container-runtime, recovery and scientific/institutional acceptance remain open.


## P4 implementation update — first foundation slice

Implemented on branch `agentics/p4-foundation`:

- Deterministic request intent frame with task kind, domain hints, construction mode, explicit constraint/output hints and clarification questions.
- Registry-only capability ranking; the ranker cannot invent capability IDs.
- Artifact-field-grounded value report renderer using explicit JSON Pointer references and fail-closed missing-reference handling.
- Focused regression tests in `tests/test_agentics_core.py`.

This is a partial P4 implementation, not a phase pass. The intent parser is lexical/heuristic, capability ranking is not execution authorization, and the report renderer does not prove semantic entailment. Provider integration, SKE retrieval/lineage, schema-derived tool arguments, orchestration traces/cancellation, policy enforcement and the 50+ adversarial evaluation suite remain open. Existing Workflow v1 validation and externally authenticated one-use approval remain mandatory.


## P4 implementation update — integrated Agentics runtime

Implemented on `agentics/p4-completion`:

- Added `python/molecularis/agentics_runtime.py` to connect intent interpretation, the installed Scientific Knowledge Engine, the active A–N capability registry, Workflow v1, Core ArtifactStore and the existing `MolecularisAI` approval/execution path.
- Added a provider-neutral typed request contract and deterministic mock provider. No provider SDK or network access is introduced.
- Restricted provider-visible tools to a request-scoped shortlist of registered capabilities with bound handlers; proposed operation arguments and post-execution outputs are checked against caller-supplied JSON Schemas.
- Retrieved SKE package digests, source IDs, typed concepts/entities/relations, source permission metadata, equation assumptions/applicability, mechanism references and evidence status/uncertainty as untrusted evidence context. Packages with unknown or prohibited source permissions are excluded.
- Persisted plans through Workflow v1 and Core ArtifactStore with input lineage. Execution remains disabled until the existing exact-scope, externally authenticated, atomic one-use approval succeeds.
- Grounded answer values in actual Core ArtifactStore JSON artifacts and emitted artifact digest/schema/media provenance; no semantic entailment is claimed.
- Added bounded single-pass planning, ordered trace events persisted as a Core ArtifactStore trace artifact parented to the plan, and cooperative cancellation at orchestration boundaries. A running synchronous handler cannot be preempted.
- Added versioned Agentics intent, trace-event, trace-report and grounded-report schemas plus 56 deterministic domain/task cases and 8 adversarial request cases.
- Enforced local-only provider mode; external provider egress remains disabled until P0 institutional approval.

**Files:** `python/molecularis/agentics_runtime.py`, `tests/test_agentics_runtime.py`, `services/ai/schemas/agentics-intent-v1.schema.json`, `services/ai/schemas/agentics-trace-v1.schema.json`, `services/ai/schemas/agentics-grounded-report-v1.schema.json`, `services/ai/schemas/agentics-trace-report-v1.schema.json`, `services/ai/P4_FOUNDATION.md`, `services/ai/ACCEPTANCE.md`.

**Validation:** GitHub Actions [run #46663153000](https://github.com/AssayFlux/Molecularis/actions/runs/46663153000) on exact tested commit `3e1d2da34656167453a6a02a7d9c00a8bd508381`: all four jobs passed; core 933 passed/12 skipped; Sequence, Genomics and Chemistry optional profiles passed; dependency audit, schema validation, Ruff, compilation and benchmark smoke steps passed. The evaluation cases validate software contracts and conservative request handling, not scientific accuracy or production LLM robustness. P4 engineering implementation is CI-verified; scientific claim verification, curated domain reference evaluations, real provider integration and P0 institutional acceptance remain open.

## P5 — Governed scientific learning foundation

Implemented on `agentics/p5-scientific-learning`:

1. Extend the existing public-dataset governance boundary with explicit research, training, redistribution and patient-data permissions. Unknown permissions fail closed.
2. Create immutable snapshots by verifying payload SHA-256 against the reviewed manifest and hashing the canonical manifest/snapshot identity.
3. Provide deterministic grouped splitting with whole-group isolation, exact duplicate fingerprint reporting and explicit snapshot binding. Specialized scaffold/homology/structure/subject/time strategies remain domain-specific.
4. Bind experiments to exact dataset and split digests, seeds, code revision, environment and hyperparameters.
5. Record planned/completed/failed training runs; completed runs require a checkpoint digest and timezone-aware timestamps.
6. Include a bounded deterministic binary logistic-regression baseline, validation/test metric separation, classification calibration metrics, regression metrics and model-card contracts.
7. Add versioned schemas, focused tests, README and P5 foundation documentation.

**P5 engineering scope:** merged into CORE in PR #20; CI validation run [#46837644041](https://github.com/AssayFlux/Molecularis/actions/runs/46837644041) passed all four profiles; core 943 passed/12 skipped; 77 schemas validated.  
**P5 scientific gate:** blocked pending real source permissions, curated benchmark datasets, domain-specific leakage controls, external reference evaluation, uncertainty studies and institutional acceptance. No production training is authorized by this milestone.


## P6 — Controlled scientific discovery and design

Implemented on `agentics/p6-scientific-construction`:

1. Reuse the P2 construction tasks, candidate, constraint, objective and independent-verification contracts.
2. Add disabled-by-default digital-only discovery policy with explicit domain/risk tier, authorization reference, separate human-review and domain-safety-review references.
3. Require deployment-supplied external authorization and review callbacks before any candidate enumeration.
4. Add deterministic bounded numeric grid proposal (1–6 dimensions; at most 64 candidates), finite bounds, explicit objective ordering and task/policy budgets.
5. Reject hard-constraint failures before independent verification; bind each feasible candidate to source evidence and a stable digest.
6. Require a distinct verifier identity/method and typed independent verification evidence; failed checks become rejected candidates.
7. Add tamper-evident discovery reports retaining candidate values, assumptions, source references, review references, objective values and verifier outcomes.
8. Persist reports through the existing Core ArtifactStore with caller-supplied parent lineage. Publication state is fixed to `not_published`.
9. Add a versioned report schema, regression tests and P6/README/acceptance documentation.

**P6 engineering scope:** merged into `CORE` in PR #21; CI validation run [#46844084906](https://github.com/AssayFlux/Molecularis/actions/runs/46844084906) passed all four profiles; core 951 passed/12 skipped; 78 schemas validated.  
**P6 scientific/institutional gate:** blocked. Domain-specific digital constructors now exist across A–N, but they are not independently validated scientific generators. Real institutional authorization and verifier isolation, risk assessment, adversarial/domain-shift evaluation and university acceptance remain required. No experimental, clinical or autonomous external action is enabled.


### P6 — Controlled discovery and domain construction

- Generic bounded numeric candidate exploration with explicit objectives, constraints, authorization, human/safety review and independent verifier contracts.
- Domain-owned candidate constructors across A–N; shared candidate envelope preserves source evidence, assumptions, checks, limitations and content digest.
- Domain adapters reuse existing service engines; optional scientific backends fail explicitly when unavailable.
- Candidate construction is digital-only and never implies publication, synthesis, clinical use or scientific validation.

**Engineering gate:** implementation and deterministic CI tests. **Scientific gate:** domain-by-domain reference benchmarks, expert review, calibration/uncertainty, and independently operated verifier; still open.


### P7 — Generalization and scientific reasoning implementation

Implemented as `python/molecularis/generalization.py` and documented in [P7 Generalization](P7_GENERALIZATION.md): explicit cross-domain structural mapping; evidence- and permission-gated hypothesis proposals; dimensional derivation from approved SKE equations; contradiction inventory without automatic adjudication; held-out in-domain/out-of-domain predictor evaluation; and digest-protected Core ArtifactStore report persistence. Versioned hypothesis and evaluation schemas plus deterministic tests are included.

**Engineering gate: PASSED.** Post-merge `CORE` commit `09c4499362e32779dda7bc8a191a5336d93beaf0` passed GitHub Actions [run #46852602586](https://github.com/AssayFlux/Molecularis/actions/runs/46852602586): 4/4 jobs passed; core 969 passed / 12 skipped; 82 schemas validated; Ruff, compilation, dependency audit, benchmark smoke and all three optional scientific profiles passed. **Scientific gate:** blocked pending independently curated cross-domain benchmarks, leakage audits, calibration/uncertainty, domain expert replication, scale/recovery testing and P0 institutional acceptance. This does not constitute a trained general intelligence or autonomous scientific discovery.
