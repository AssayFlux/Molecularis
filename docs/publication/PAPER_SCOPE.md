> **Historical / deferred research note.** This document is retained for context and is not authoritative for the current software-only release. No manuscript, preprint or journal submission is in scope now. Use [the current software release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md) and [release preparation index](README.md) for current status.

# Paper 01 — scope and manuscript plan

## Working title

**Molecularis: A Modular Foundation for Reproducible Scientific Computing**

Alternative: **Design and Architecture of Molecularis, a Python-First Scientific Computing Workbench**

## Article type

Research software / software methods paper. The intended first target is a peer-reviewed software journal that accepts substantial research software and public source repositories. Journal eligibility must be checked against the exact release and current author instructions before submission.

## Authors and affiliation

- **Author:** Md Safarujjaman
- **Provisional affiliation:** Independent Researcher, AssayFlux, India

Use this affiliation only if the target journal accepts independent affiliations. AssayFlux should be described as the software/research project identity, not as an incorporated company or institute. Trademark ownership/application does not establish incorporation or institutional research approval.

## Research question

Can a Python-first scientific workbench provide a shared, provenance-aware execution foundation for heterogeneous molecular and life-science services while retaining domain-specific contracts and explicit boundaries between software execution and scientific validity?

## Central contribution

The paper will describe and evaluate the implemented software architecture that connects:
1. Fourteen A–N scientific domain services.
2. Shared Core/MSDE runtime and artifact/provenance facilities.
3. Typed capability contracts and Rulebook-governed execution.
4. Scientific Knowledge Engine representations and evidence metadata.
5. Deterministic scientific reasoning/construction primitives.
6. A bounded, approval-gated Agentics orchestration foundation.

Only components supported by reproducible examples at the frozen paper commit will be included as evaluated contributions. Other architecture may be described as implementation context with clear status labels.

## Explicit exclusions

Paper 01 will not claim:
- Experimental validation of Molecularis-generated discoveries.
- Clinical, diagnostic, therapeutic or patient-facing readiness.
- Scientific validation of all fourteen domains.
- General-purpose autonomous scientific discovery.
- A production LLM provider or model-accuracy results.
- A production-safe multi-tenant sandbox or security certification.
- Completed P5 model training, independent model benchmarks or clinical suitability.
- Institutional/university approval.

P0 is documented as NOT ACCEPTED / OPEN. This is a limitation to disclose, not conceal.

## Proposed structure

1. Abstract — motivation, software contribution, implementation, evaluation and limitations.
2. Introduction — fragmentation across scientific tools; need for composable, traceable workflows.
3. Related work — scientific workflow systems, research software platforms, provenance/artifact systems and domain-specific packages.
4. Design goals — modularity, typed boundaries, provenance, deterministic execution, extensibility and safe defaults.
5. Architecture — A–N services, Core/MSDE, capability registry, Rulebooks, SKE and Agentics.
6. Implementation — Python package structure, optional integrations, schemas and versioning.
7. Demonstrations — two or three fully reproducible end-to-end workflows using synthetic or explicitly public data.
8. Evaluation — installation/test reproducibility, contract validation, artifact integrity/lineage, reference calculations and bounded performance measurements.
9. Limitations — P0 open gates, in-process trusted handlers, scientific validation gaps, optional dependencies and P5 status.
10. Availability and reproducibility — Git repository, immutable release, archive DOI, license and citation instructions.
11. Conclusion — what the software currently enables and what remains future work.

## Demonstration selection

Candidate demonstrations, subject to code-level verification:
- **Workflow A:** sequence input → validated sequence artifact → selected sequence analysis → provenance-bearing result.
- **Workflow B:** chemical graph or reaction/kinetics input → deterministic computation → Rulebook validation → artifact lineage.
- **Workflow C:** cross-service workflow handoff through the typed integration layer, only if an end-to-end runnable example exists.

Choose at most three. Prefer the smallest set that proves the central architecture rather than showcasing every service.

## Evaluation plan

| Evaluation question | Method | Report |
|---|---|---|
| Can a clean environment install the package? | Fresh virtual environment and documented install | Exact Python/platform/dependency versions and result |
| Do tests reproduce on the paper commit? | Full CI and documented test command | Counts, skips, warnings, failures and commit SHA |
| Are contracts enforced? | Valid/invalid schema and capability fixtures | Pass/fail cases and failure messages |
| Is provenance retained? | Run a workflow and inspect artifact parentage/digests | Input/output IDs, hashes, lineage and trace |
| Are numerical results correct? | Compare selected deterministic functions to independent reference values | Absolute/relative error and reference source |
| What is the performance? | Repeat bounded benchmark under declared hardware/software conditions | Raw timings, repetitions, median/spread; no unsupported speedup |

## Deliverables

- docs/publication/CONTRIBUTION_MATRIX.md
- This scope document.
- A full manuscript draft with explicit evidence placeholders.
- Reproducible demo directory and scripts after source-level audit.
- A paper release checklist and archived release instructions.

## Submission strategy

1. Prepare and test an immutable software release.
2. Archive the exact release and obtain a DOI through a supported repository integration.
3. Publish a preprint if the selected server accepts the manuscript and its software content.
4. Submit to a peer-reviewed journal only after confirming eligibility, author rules, fees and evidence requirements.
5. Treat acceptance and review duration as unknown until the journal decides.

A preprint or DOI archive is not peer review and must not be represented as journal acceptance.
