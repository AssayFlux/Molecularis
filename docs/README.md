# Engineering Documentation Index

Read in this order:
1. ../MASTER_ENGINEERING_RULEBOOK.md — governing rules.
2. ../SECURITY.md — security reporting, data handling and engineering safeguards.
3. PROJECT_CHARTER.md — mission and ownership.
4. MASTER_DEVELOPMENT_PLAN.md — phased delivery and service order.
5. ../ARCHITECTURE.md — system structure and dependency direction.
6. CONTINUOUS_WORK_PROTOCOL.md — repeatable repository work process.
7. SERVICE_LIFECYCLE.md — service gates and completion definition.
8. CHANGE_CONTROL.md — authorization and protected files.
9. TECHNICAL_STANDARDS.md — languages and implementation standards.
10. SCIENTIFIC_VALIDATION_STANDARD.md — scientific evidence requirements.
11. TEST_AND_CI_STRATEGY.md — verification policy.
12. RESEARCH_AND_DEPENDENCY_POLICY.md — literature, licensing and dependencies.
13. RELEASE_AND_FREEZE_POLICY.md — completion and freeze.
14. DECISION_LOG.md — accepted decisions.
15. SERVICE_STATUS.md — verified current state.
16. WORK_BACKLOG.md — ordered next tasks.
17. A_N_AUDIT.md — repository-wide A–N service inventory and gaps.
18. P0_PLATFORM_AUDIT.md — repository-grounded threat model, dependency baseline, data classification, recovery controls and P0 exit gates.
19. SF0_REPOSITORY_TRUTH_AUDIT.md — exact-HEAD tracked-tree, package, A–N capability, test, dependency, license/data-permission and CI inventory.

Service-specific documents live under services/<service>/. Update status and backlog only from verified commits and test results.


## Observatory

- [Molecularis Observatory](OBSERVATORY.md) — live repository dashboard, run instructions and metric-integrity rules.

## Agentics Molecularis documentation

The single architectural authority is [Agentics Molecularis Master Plan](AGENTICS_MOLECULARIS_MASTER_PLAN.md) (v2.1). It supersedes earlier AI phase drafts. Read its subordinate specifications in this order:
1. [AI Constitution](../services/ai/AI_CONSTITUTION.md) — mandatory rules and enforcement expectations.
2. [Engine](../services/ai/ENGINE.md) — responsibilities, boundaries and target architecture.
3. [Scientific Foundation](../services/ai/SCIENTIFIC_FOUNDATION.md) — required scientific disciplines and A–N alignment.
4. [Scientific Tool Registry](../services/ai/SCIENTIFIC_TOOL_REGISTRY.md) — candidate packages and adapter policy; not an installation claim.
5. [Implementation Roadmap](../services/ai/IMPLEMENTATION_ROADMAP.md) — sequential build phases and gates.
6. [Rulebook](../services/ai/RULEBOOK.md) — mandatory execution and scientific rules.
7. [Acceptance](../services/ai/ACCEPTANCE.md) — evidence required to pass each phase.

\n- [Molecularis Terminal](MOLECULARIS_TERMINAL.md) — local CLI for capability inventory, contract inspection and governed single-capability execution.\n

## Current exact-commit audit

- [Repository Implementation Audit](REPOSITORY_IMPLEMENTATION_AUDIT.md) — branch inventory, implementation footprint, service-by-service limits, current CI scope, platform blockers and publication gates (2026-12-03).
- [Publication package](publication/README.md) — scope, manuscript, evidence matrix, demonstrations and release checklist.

Older snapshot audits remain historical evidence; use the exact branch and commit recorded in the current audit for present status.
