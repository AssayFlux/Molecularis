# P6 — Domain-specific scientific construction

**Engineering scope:** deterministic, bounded, digital-only candidate construction adapters across all fourteen Molecularis service verticals. This extends the P6 generic numeric exploration coordinator; it does not replace P2 scientific reasoning, P3 A–N integration, P4 Agentics orchestration or P5 model governance.

## Implemented construction catalog

| Service | Domain | Construction capability | Verification boundary |
|---|---|---|---|
| A | Molecular | Explicit atom/bond graph using canonical Molecularis molecule models | Topology and identity checks; not full valence/stability |
| B | Sequence | Existing sequence alphabet and representation foundation | Sequence syntax; no function inference |
| C | Structure | Coordinate-bearing graph in right-handed Cartesian Angstrom frame | Finite coordinates, complete coordinates, overlap screen |
| D | Chemistry | Optional RDKit SMILES sanitization, canonicalization and descriptors | Real RDKit backend; unavailable backend fails explicitly |
| E | Protein | Standard amino-acid sequence and descriptors | Sequence validity only; no folding/function |
| F | Genomics | DNA genome-fragment candidate and GC composition | Alphabet and fragment integrity; no annotation/pathogenicity |
| G | DNA/RNA | DNA/RNA candidate and deterministic reverse-complement/transcription | Alphabet and transform consistency |
| H | Physics | Analytic ideal harmonic oscillator model | Positive mass/stiffness and finite closed-form outputs |
| I | Kinetics | Existing mass-action network and bounded RK4 trajectory | Existing network contract and numerical integration; no mechanism proof |
| J | Omics | Rectangular finite sample-by-feature matrix | Shape, identity and finiteness; no normalization/inference |
| K | Phylogeny | Newick topology parse and leaf inventory | Syntax/topology only; no evolutionary model inference |
| L | Pharmacogenomics | Caller-supplied star-allele label pair representation | Label syntax only; no phenotype or dosing |
| M | Cohorts | Explicitly synthetic cohort representation | Synthetic flag, unique IDs, bounded size |
| N | Workflows | Acyclic descriptive DAG and topological order | Graph integrity only; no execution |

The implementation reuses existing service contracts and engines; it does not duplicate their full functionality.

## Candidate envelope

The Python module provides immutable DomainCandidate envelopes with canonical representation, assumptions, source/evidence references, named deterministic checks, claim limitations and SHA-256 integrity validation under schema molecularis.domain-candidate.v1.

The builders do not publish candidates. A caller must connect candidate reports to the existing P6 discovery policy, human/safety review, independent verification and ArtifactStore lineage before any governed workflow. No generated code is executed.

## Safety and scientific limits

- All builders are digital and local. They do not synthesize, procure, prescribe, edit organisms, or run wet-lab/clinical operations.
- Structural checks do not establish chemical stability, physical realizability, biological activity, safety, novelty or experimental validation.
- RDKit is optional and version-dependent; chemistry construction fails explicitly if unavailable.
- OpenMM/GROMACS/Vina remain separately governed adapters and are not run automatically.
- P6 remains not scientifically accepted until university/domain experts validate reference cases, uncertainty, boundary behavior, reproducibility and independent verifier separation.


## Governed candidate review and persistence

The public API also provides a P6 review/persistence path that reuses the existing DiscoveryPolicy rather than creating a second approval model. It validates the candidate digest, requires external authorization plus separate human/safety review callbacks, enforces distinct proposer/verifier identity and method labels, requires an IndependentVerification result with check/evidence records, records failed verification as rejected, and persists the immutable review report through Core ArtifactStore with caller-supplied parent lineage. Publication remains explicitly disabled. Deployment must enforce actual verifier process/credential separation; labels and callbacks alone are not institutional identity proof.

Versioned schemas: domain-candidate-v1 and domain-candidate-review-v1. Deterministic tests cover A-N catalog mapping, candidate construction, negative validation, review gate rejection, independent verification and ArtifactStore lineage.
