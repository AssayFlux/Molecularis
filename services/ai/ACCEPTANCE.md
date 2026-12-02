# Agentics Molecularis — Acceptance and Phase Gates

The governing architecture and detailed scope are in [AGENTICS_MOLECULARIS_MASTER_PLAN.md](../../docs/AGENTICS_MOLECULARIS_MASTER_PLAN.md). This checklist is evidence-driven. A checked item requires a commit and test/CI/benchmark evidence.

## Existing implementation evidence

- [x] Model-agnostic callable planner and active A–N capability catalog.
- [x] Strict Workflow v1 parsing/validation and bounded operation count.
- [x] Exact declared input keys and artifact integrity checks.
- [x] Persisted plan artifact with input parent lineage.
- [x] Explicit approval gate and Core Rulebook execution path.
- [x] Fresh-runtime A–N bootstrap.
- [x] Initial implementation CI: [run #44901363429](https://github.com/AssayFlux/Molecularis/actions/runs/44901363429), commit `2b6eced852fb049a81f6b087bb94e5e946047750`.

This evidence does not prove the new knowledge-to-construction architecture is implemented or scientifically validated.

## P0 — Repository truth, safety and reliability

- [ ] Reconcile docs, code, branch and CI.
- [ ] Threat model, trust boundaries, privacy and enforceable data-egress policy reviewed by the institution.
- [x] Add opt-in OCI sandbox command builder/runner for digest-pinned images with network disabled, read-only root, dropped capabilities, no-new-privileges, non-root UID/GID and bounded CPU/memory/PIDs/tmpfs/time; unit tests validate restrictive invocation.
- [ ] Integrate OCI sandbox into approved tool capabilities; test with real rootless Docker/Podman, enforce output-volume quotas and prove process-tree termination/failure recovery.
- [x] Replace Boolean Agentics approval with a canonical signed-approval envelope bound to principal, one-execution nonce, exact plan/inputs, capability catalog, policy and resource budget; require an external verifier callback.
- [ ] Integrate institutional identity, cryptographic key management, authorization roles and atomic one-use nonce consumption.
- [ ] Artifact backup/restore, corruption and crash-boundary tests.
- [x] Generate and publish an SPDX 2.3 inventory of installed Python distributions and observed dependency edges in CI.\n- [ ] Add package hashes/publisher attestations, OS/native binary inventory, vulnerability scanning and reviewed license-policy report.\n- [ ] Reproducibility and documentation baseline.

**P0 engineering status:** initial backup/restore tests, scope-bound approval contract, opt-in OCI sandbox adapter, recovery runbook and installed-Python SPDX inventory are implemented and CI-tested. **P0 acceptance remains BLOCKED** on real identity/egress/sandbox integration, adversarial runtime tests, crash/recovery drills, package/license/security review and institutional sign-off.

## P1 — Universal Scientific Knowledge Engine

- [x] Typed concepts/entities/relations and versioned domain knowledge packages.
- [x] Quantities, SI dimensions, units, safe compound-unit conversion and coordinate/reference systems.
- [x] Equation/law records with typed variables, assumptions, applicability domains and source references, plus ordered mechanism steps with typed entity/evidence references; equation expressions are inert text.
- [x] Evidence classes/statuses, provenance/source/license metadata, uncertainty and explicit contradictory-evidence links.
- [x] Versioned JSON knowledge/quantity schemas, deterministic query interfaces and Core ArtifactStore persistence with parent lineage.
- [x] A–N domain knowledge boundary map.
- [x] Deterministic fixtures and round-trip/type/unit/provenance tests, including quantity and Core artifact round-trip serialization.

**Gate: ENGINEERING PASSED.** CI #45046306359 on `819eb1fff6785fa49530ab5bf8b30e5280111712`: 769 passed, 12 skipped, 0 failed; 66 JSON Schemas validated; Ruff, compilation, benchmark smoke tests and optional Chemistry/Genomics/Sequence profiles passed. The gate covers the reference implementation only; it does not claim comprehensive knowledge or independent scientific validation. P0 remains open and blocks progression to later phases and model training.

## P2 — Shared reasoning and construction primitives

- [x] Restricted symbolic expressions, safe AST evaluation, derivation traces and dimensional inference.
- [x] Bounded bisection solver, partial-pivot dense linear-system solver and composite Simpson integration with residual/error and convergence diagnostics.
- [x] Descriptive statistics, correlation, Welch hypothesis testing, OLS regression with confidence interval, Benjamini–Hochberg FDR correction, explicit-prior Beta–Binomial Bayesian posterior, deterministic bootstrap, first-order uncertainty propagation and seeded Monte Carlo.
- [x] Local sensitivity, binary probability calibration and two-group power/sample-size planning with explicit assumptions.
- [x] Deterministic graph topology/path operations, unit/reference-frame-safe 3D vector geometry, hard/soft constraints, bounded weighted grid optimization and explicit infeasible/budget-exhausted states.
- [x] Reconstruction/generalization/exploration task and candidate contracts, finite JSON-compatible candidate validation, source/evidence provenance requirements for publication, pre-generation audit and versioned schema.
- [x] Distinct proposer/verifier examples in sequence and chemical formula representation domains, plus an explicit independent-verification contract requiring separate identities, methods, checks and evidence before publication.
- [x] Negative, boundary, determinism, dimensional, linear algebra, integration, graph, geometry, solver, hypothesis-test, regression, FDR, power-analysis, uncertainty, optimization and independent-verification tests.

**Engineering gate: PASSED.** GitHub Actions [run #45049391363](https://github.com/AssayFlux/Molecularis/actions/runs/45049391363), tested commit `4bf332e9b1161d111a047517e5a5212e9e51a2d9`: 804 passed, 12 skipped, 0 failed; 67 JSON schemas validated; Ruff error/F checks, benchmark smoke tests and all Chemistry/Genomics/Sequence optional profiles passed. Domain fixtures demonstrate software contract behavior and verifier separation; they are not independent scientific validation. P0 safety, integration and recovery gates remain open and are not waived.

## P3 — A–N Knowledge-to-Construction integration

- [x] Register all fourteen existing domain-owned services and their native capabilities on one shared Core/MSDE runtime.
- [x] Publish an A–N integration catalog with native Rulebook IDs, artifact schema identities, capability contracts, scope and explicit non-claims.
- [x] Seed fourteen immutable domain framework packages in the P1 Knowledge Engine. These are deliberately assertion-free manifests; no scientific laws or facts are fabricated.
- [x] Add explicit typed cross-domain handoff envelopes. Conversion is caller-owned, schema/media types are checked, source and verifier artifacts remain lineage parents, and assumptions/transformation/version/evidence class are recorded.
- [x] Add positive sequence→protein and DNA/RNA→sequence handoff fixtures, plus failed-verification, schema-mismatch and duplicate-registration tests.
- [x] Add synthetic typed-envelope contract tests for all 182 ordered A–N domain pairs; these validate schema/media ownership and source/verifier/evidence lineage only, not scientific conversion.
- [x] Retain each domain's existing native Rulebook, algorithm, schema, tests and limitations rather than replacing them with generic behavior.
- [ ] Populate each domain knowledge package with curated, source-attributed scientific facts, equations and mechanisms after source/license/permission review.
- [ ] Complete independent university/domain-expert review and reference comparisons for cross-domain scientific transformations.
- [ ] Extend verified handoff coverage to every domain pair required by approved research workflows.

**P3 engineering gate: PASSED.** GitHub Actions [run #45088241792](https://github.com/AssayFlux/Molecularis/actions/runs/45088241792) on exact tested commit `2c9ae812ec7ecf213ca8fbc4303132e5e34b43a3`: core 817 passed/12 skipped; Genomics 818/11; Chemistry 825/4; Sequence 820/9 (4 existing warnings); 69 JSON schemas validated; SPDX 2.3 inventory generated for 43 installed Python distributions; Ruff, compilation and benchmark smoke steps passed. The 182-pair synthetic matrix establishes transport/provenance contracts only, not scientific semantic conversion. Source-backed knowledge population and independent scientific acceptance remain open.


## P4 — Agentics orchestration maturity

**Engineering implementation:** the P4 runtime is implemented on `agentics/p4-completion`. It connects deterministic intent interpretation, permission-aware Scientific Knowledge Engine retrieval, the live A–N capability registry, schema-constrained provider proposals, Workflow v1 validation/persistence and the existing externally authenticated one-use execution approval. The provider interface is model/vendor neutral and local-only; external provider egress is disabled pending P0 institutional approval. A deterministic mock is included. It does not ship a hosted LLM or vendor SDK.

- [x] Deterministic intent/task and clarification contracts; confidence is explicitly heuristic.
- [x] Provider-neutral callable adapter and deterministic mock provider.
- [x] Request-scoped registered capability shortlist; tool arguments and outputs validated against caller-supplied JSON Schemas.
- [x] SKE package/concept/entity/relation/equation/mechanism/source/evidence retrieval with package digests and source IDs; packages with unknown or prohibited source permissions are excluded.
- [x] Workflow v1 plan validation, artifact persistence and input lineage through existing `MolecularisAI`.
- [x] Execution remains bound to exact plan, input artifacts, capability catalog, budget and policy through the existing one-use external approval verifier.
- [x] Artifact-grounded answer renderer resolves JSON Pointers from Core ArtifactStore and emits artifact digest/schema/media provenance; labels are headings, not verified scientific claims.
- [x] Bounded single-pass planning, ordered trace events persisted as a Core ArtifactStore artifact with plan lineage, and cooperative cancellation at orchestration boundaries. It cannot preempt a handler already running.
- [x] 56 deterministic domain/task evaluation cases plus 8 adversarial request cases, alongside integration, schema, approval/replay and evidence-reference tests.
- [x] Adversarial request cases include prompt-injection text in retrieved knowledge, fabricated-law requests, unsupported tools, simulation/observation conflation, uncertainty suppression and unsafe unit-conversion requests. These assert conservative intent/no-claim behavior; they are not a scientific model-robustness benchmark.

**Engineering status: IMPLEMENTED AND CI-VERIFIED.** GitHub Actions [run #46663153000](https://github.com/AssayFlux/Molecularis/actions/runs/46663153000) on exact tested commit `3e1d2da34656167453a6a02a7d9c00a8bd508381`: all four jobs passed; core suite 933 passed / 12 skipped; sequence, genomics and chemistry optional profiles passed; dependency audit, schema validation, Ruff, compilation and benchmark smoke steps passed. The tests are software-contract evaluations, not a scientific accuracy benchmark. No external provider, model weights, curated scientific corpus or training run is included.

**Acceptance boundary remains open:** the current deterministic intent interpreter is lexical, and the provider is an injected interface rather than a deployed LLM. The answer composer deliberately emits artifact values rather than asserting semantic entailment. Independent scientific claim verification, curated reference-based domain evaluations, measured provider performance and institutional approval remain required before describing Agentics as scientifically validated or production-ready.

**P4 gate:** engineering implementation is present; scientific acceptance is **NOT YET ACCEPTED** until the curated domain evaluation and independent verification criteria are completed.
## P5 — Governed scientific learning foundation

- [x] Explicit per-dataset research/training/redistribution permissions; unknown permissions and patient data fail closed.
- [x] Immutable content-addressed dataset snapshot bound to exact bytes, manifest, license, source, version and review evidence.
- [x] Deterministic grouped train/validation/test splitting with group leakage checks and exact duplicate fingerprint reporting.
- [x] Reproducible experiment contract bound to dataset/split digests, seed, code revision, environment and hyperparameters.
- [x] Auditable training-run state contract; completed runs require checkpoint digest and timestamps.
- [x] Deterministic CPU binary logistic-regression baseline; train-only fitting and separate validation/test metrics.
- [x] Classification metrics with Brier score/ECE, regression metrics and model-card contract with explicit non-claims.
- [x] Versioned snapshot, split, experiment and model-card schemas plus focused regression tests.
- [ ] Domain-specific sequence/homology, structural-family, scaffold and subject/time split pipelines with validated clustering.
- [ ] Independent task datasets, reference baselines, confidence intervals, calibration studies and contamination audits.
- [ ] Persistent model registry/checkpoint storage, approved training orchestration, rollback and resource isolation.
- [ ] Data-owner/legal/privacy review and P0 institutional acceptance for every real dataset and training environment.

**Engineering scope:** merged into `CORE` in PR #20; CI validation run [#46837644041](https://github.com/AssayFlux/Molecularis/actions/runs/46837644041) passed all four profiles. Core suite: 943 passed / 12 optional-dependency skips; 77 JSON schemas validated. This is engineering evidence only.  
**Scientific/model gate:** BLOCKED. The tabular baseline is an engineering reference, not evidence of scientific predictive performance. No dataset payloads have been acquired, no production model has been trained and no restricted/clinical data is authorized.

## P6 — Controlled discovery and design

- [x] Disabled-by-default digital-only discovery policy with declared domain/risk tier and mandatory review references.
- [x] External authorization and separate human/domain-safety review callbacks; no approval is inferred from a policy flag.
- [x] Bounded deterministic numeric candidate enumeration (1–6 dimensions, maximum 64 candidates), explicit objectives and stop budget.
- [x] Existing hard-constraint prechecks before independent verification.
- [x] Separate proposer/verifier identities and methods; failed verification is recorded as rejection.
- [x] Candidate values, assumptions, source evidence, verifier outcomes and review references retained in a digest-validated report.
- [x] Core ArtifactStore persistence with caller-supplied parent lineage; report publication remains disabled.
- [x] Versioned discovery report schema, focused tests, P6 documentation and README/roadmap update.
- [ ] Domain-by-domain A–N risk assessment, policy and independent scientific validators.
- [ ] Institutional identity/PKI authorization, reviewer-role enforcement and real verifier process/credential isolation.
- [x] Add domain-specific digital construction adapters across A–N with evidence, assumptions, named checks, limitations, schemas and deterministic tests.
- [ ] Adversarial/domain-shift screening, uncertainty/novelty evaluation and qualified chemical/biosecurity review.
- [ ] University/institutional acceptance and explicit authorization for each deployment domain.

**Engineering scope:** merged into `CORE` in PR #21; CI validation run [#46844084906](https://github.com/AssayFlux/Molecularis/actions/runs/46844084906) passed all four profiles (core 951 passed / 12 skipped; 78 schemas validated).  
**Scientific/institutional gate:** BLOCKED. The included proposer is a generic numeric grid baseline, not a domain-specific scientific generator. It cannot publish candidates or execute generated code, synthesis, wet-lab, clinical or external actions.

## P7 — Generalization and independent research evaluation

- [x] Explicit, reviewer-attributed cross-domain structural mappings with invariants, assumptions, falsifiable predictions and evidence.
- [x] Permission-aware evidence admission; unknown/prohibited source permissions fail closed.
- [x] Hypothesis generation preserves the `hypothesized` epistemic class and `not_validated` scientific status.
- [x] Approved-equation derivation using the restricted symbolic expression evaluator, typed quantities and dimensional checks.
- [x] Contradiction inventory that retains both claims without selecting a winner.
- [x] Held-out evaluation requiring in-domain and out-of-domain cases; predictor cannot access expected outputs or reference evidence.
- [x] Per-case/domain/split MAE, RMSE, maximum error and threshold reporting; digest-protected ArtifactStore persistence with parent lineage.
- [x] Versioned hypothesis and P7 evaluation schemas, deterministic positive/negative tests.
- [ ] Independent university review, reference replication and expert review of cross-domain mappings.
- [ ] Benchmark curation, leakage-resistant split audit, calibration/uncertainty and distribution-shift robustness.
- [ ] Scale, recovery and target-host testing; P0 institutional acceptance.

**P7 engineering status: PASSED.** The merged `CORE` commit `09c4499362e32779dda7bc8a191a5336d93beaf0` passed post-merge GitHub Actions [run #46852602586](https://github.com/AssayFlux/Molecularis/actions/runs/46852602586): all four jobs passed; core 969 passed / 12 skipped; 82 JSON Schemas validated; Ruff, compilation, dependency audit, benchmark smoke steps and Chemistry/Genomics/Sequence optional profiles passed. **Scientific/institutional status: BLOCKED.** The engine is deterministic and explicit-mapping-based, not a trained general intelligence, general theorem prover or autonomous discovery system. Passing software benchmarks does not validate a scientific hypothesis.

## Required phase report

1. Exact files changed and commit SHA.
2. Tests added and executed.
3. CI URL and exact tested commit.
4. Pass/fail/skip/not-tested counts.
5. Benchmark and scientific evidence, kept separate.
6. Open risks and explicit non-claims.
7. Gate state: passed, failed or blocked.
8. Exact next phase (not started until gate passes).

University scientific/privacy review remains separate from engineering CI.


## Scientific foundation and tool ecosystem acceptance

- [ ] Scientific discipline map reviewed and A–N coverage gaps recorded.
- [ ] Existing package/tool inventory completed; exact versions, licenses and optional/external status verified.
- [ ] Tool registry entries are not represented as installed or validated without evidence.
- [ ] Typed quantities, dimensions, units and coordinate/reference conventions have positive and negative tests.
- [ ] Knowledge/evidence artifacts preserve source, license, assumptions, applicability, uncertainty, version and provenance.
- [ ] Symbolic and numerical computation adapters have reference, precision, convergence and failure tests.
- [ ] Statistical methods have reference datasets, assumptions, uncertainty and leakage-resistant evaluation.
- [ ] Every scientific construction passes a pre-generation audit and independent post-generation verification.
- [ ] Tool adapters declare schemas, version, dependencies, resource limits, egress, failure modes and verification strategy.
- [ ] Selected physics/chemistry/biology tools pass domain-specific boundary and reproducibility tests.
- [ ] No optional dependency is silently required by the core runtime.
- [ ] Model training is blocked until permission, baseline, leakage, evaluation and rollback gates pass.

**Scientific foundation gate:** at least one reproducible end-to-end knowledge-to-computation-to-verification example passes in two distinct scientific domains, with provenance and limitations. This is an engineering gate; independent scientific review remains separate.


## P6 — Domain-specific scientific construction (engineering implementation)

- [x] Generic bounded numeric discovery coordinator with disabled-by-default policy, authorization/review callbacks, independent verifier contract and non-publication report.
- [x] A–N domain construction catalog and candidate envelope with evidence, assumptions, named checks, limitations and SHA-256 integrity.
- [x] Molecular graph, sequence, coordinate structure, RDKit SMILES, protein, genome fragment, DNA/RNA, analytic physics, mass-action kinetics, omics matrix, phylogeny, PGx label, synthetic cohort and workflow DAG builders.
- [x] Versioned domain-candidate schema and deterministic positive/negative tests.
- [ ] Independent scientific reference validation for each enabled domain; full chemical valence/stability, protein folding/function, physical/chemical simulation and biological-function verification remain separate work.
- [ ] Institutional identity, isolated verifier deployment, OCI runtime acceptance and signed domain policy approval.

**P6 engineering status:** domain-specific digital construction adapters implemented. **Scientific/institutional acceptance remains BLOCKED** pending independent expert benchmarks, domain reference cases, actual verifier isolation and P0 institutional acceptance. Passing structural tests does not validate a scientific claim.

- [x] Reuse existing DiscoveryPolicy for domain candidate authorization/review, require independent verifier evidence, persist pass/reject reports through Core ArtifactStore with parent lineage, and keep publication disabled.
- [x] Versioned domain-candidate and domain-candidate-review schemas.


## Agentics scientific model foundation — 2026-12-02

- [x] Add a modality-aware shared Transformer encoder with token, modality and positional embeddings.
- [x] Add deterministic train-partition vocabulary contract, masked-token prediction head and pooled regression head.
- [x] Keep PyTorch optional; core Molecularis has no mandatory deep-learning dependency.
- [x] Add bounded masked-token training API with deterministic seeds, gradient clipping, CPU/CUDA auto-selection, finite-loss guard, checkpoint digest and manifest.
- [x] Bind training authorization to an exact dataset snapshot SHA-256 and require a trusted institutional verifier callback; P0 acceptance and dataset training permission must both be explicitly confirmed. Patient data is rejected.
- [x] Add model architecture/training plan documentation and regression tests.

**Engineering implementation:** merged PR [#24](https://github.com/AssayFlux/Molecularis/pull/24) into CORE at merge commit `e0ac10526e482f283bb336a22435a22c00b616a4`. Pull-request CI [run #46858108281](https://github.com/AssayFlux/Molecularis/actions/runs/46858108281) passed all four jobs: core 988 passed/0 skipped (4 warnings); Genomics 977 passed/11 skipped; Sequence 979 passed/9 skipped (4 warnings); Chemistry 984 passed/4 skipped. The optional profile skips reflect dependencies not installed in those isolated profiles. This is software verification, not model training or scientific performance validation.

**Explicit boundary:** no production model weights have been trained; no scientific corpus was ingested; no GPU hardware was discovered; no tokenizer suite for all modalities, graph/equivariant networks, distributed training, model registry/rollback or scientific validation is claimed. Actual training remains BLOCKED until P0 institutional acceptance and dataset-specific permission are independently verified by the trusted host callback. See [MODEL_FOUNDATION](MODEL_FOUNDATION.md) and [MODEL_TRAINING_PLAN](MODEL_TRAINING_PLAN.md).
