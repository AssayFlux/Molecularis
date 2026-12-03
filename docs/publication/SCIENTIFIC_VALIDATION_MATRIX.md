# Scientific validation matrix and publication gates

> Use [SEVEN_STAGE_TEST_STRATEGY.md](SEVEN_STAGE_TEST_STRATEGY.md) as the master protocol for stage-by-stage acceptance criteria, evidence retention and publication claim boundaries. This matrix records domain coverage and pending independent validation.


This matrix separates software correctness from scientific validity. A passing
pytest suite establishes only the properties that its fixtures and assertions
actually exercise.

## Validation layers

| Layer | Evidence | Publication requirement |
|---|---|---|
| L0 — build and static checks | dependency resolution, schema validation, lint, compile | pass on supported CI |
| L1 — unit and invariant tests | edge cases, input validation, mathematical invariants | pass; no unexpected skips |
| L2 — service integration | artifact lifecycle, hashes, provenance, budgets, workflow DAG | pass across A–N |
| L3 — independent reference checks | analytic solutions or independent implementations | report tolerance and reference version |
| L4 — biological truth-set validation | versioned, licensed, checksummed public datasets with expected outputs | required before biological-accuracy claims |
| L5 — performance and resource tests | wall time, peak memory, scaling, timeout and budget behaviour | publish raw measurements and environment |
| L6 — reproducibility | fixed seeds, deterministic outputs, environment and input hashes | repeatable from documented commands |

## Domain evidence map (A–N)

| Domain | Current engineering coverage | Independent scientific evidence still required |
|---|---|---|
| A Molecular | molecule schema, artifact integrity, metadata, lineage | curated molecule fixtures; RDKit graph/descriptor parity where semantics match |
| B Sequence | parsing, validation, operations; Biopython global-alignment comparison | public reference alignments and realistic read workloads |
| C Structure | PDB/mmCIF parsing, geometry, RMSD; analytic rigid-transform check | curated structures with reference coordinates and independent geometry comparison |
| D Chemistry | graph contracts, fingerprints, substructure and similarity | RDKit parity on versioned SDF fixtures; stereochemistry coverage |
| E Protein | canonical sequence, descriptors, motif and design-brief contracts | reference protein sequences and independently calculated descriptor/motif results |
| F Genomics | assembly QC, ORF candidates, GFF3 and VCF contracts | truth-set variant/annotation fixtures; sensitivity, precision and recall |
| G DNA/RNA | alphabets, reverse complement, transcription, translation and folding bounds | ViennaRNA/reference folding datasets with model and parameter parity |
| H Simulation | protocol validation, energy-series statistics and engine contracts | reference trajectories, force-field provenance and OpenMM/GROMACS cross-checks |
| I Kinetics | reaction-network contracts, RK4 and analytic Michaelis–Menten checks | SciPy solve_ivp convergence comparison and published kinetic datasets |
| J Omics | normalization, differential tests, diversity and correlation contracts | independent R/Bioconductor or SciPy reference results on controlled matrices |
| K Phylogeny | distance models, tree building and bootstrap reproducibility | benchmark alignments with known topology and branch-length evaluation |
| L Pharmacogenomics | release-pinned definition packs and phased matching contracts | versioned PharmVar/CPIC test cases; no clinical recommendation claim |
| M Cohorts | synthetic-only aggregates, missingness and small-cell suppression | privacy attack tests and independently specified aggregate fixtures |
| N Workflows | DAG validation, deterministic order, execution and artifact lineage | end-to-end golden workflows with pinned input and output hashes |

## Newly added independent reference tests

The current deterministic suite contains 17 analytic/invariant checks across molecular graphs, sequence, structure, chemistry, protein, genomics, DNA/RNA, simulation, kinetics, omics and phylogeny. These complement—not replace—the existing service integration suites for all 14 domains.

`tests/test_scientific_reference_validation.py` includes:
- molecular graph water formula/connectivity against the H₂O reference;
- DNA reverse-complement involution and k-mer window conservation;
- global-alignment traceback reconstruction and independently recomputed score;
- analytic Michaelis–Menten values;
- rigid-translation-invariant superposed RMSD;
- set-based Tanimoto reference values;
- closed-form Jukes–Cantor distance and saturation rejection;
- hand-calculated Newick patristic distances;
- CPM column totals and scale invariance;
- Shannon entropy for a uniform distribution.

These are deterministic analytic/invariant checks, not a substitute for L4
biological truth sets.

## Stage 4–5 executable additions (2026-12-03)

The all-extras suite now includes `tests/test_biological_truth_sets.py`:
- exhaustive parity of configured genetic-code tables against Biopython (64 codons per table);
- global alignment score parity against Biopython PairwiseAligner with matched linear-gap scoring;
- protein molecular-mass parity against Biopython ProteinAnalysis;
- RDKit bit-vector Tanimoto parity under identical set semantics;
- Biotite rigid-body superposition RMSD parity on a pinned coordinate fixture.

A Stage 5 public protein truth-set fixture is pinned from PDB SEQRES records:
crambin 1CRN chain A (46 residues) and human ubiquitin 1UBQ chain A (76 residues).
Its manifest records CC0 1.0 licensing, source accession, expected sequence hashes,
independent descriptor method, tolerance and exclusions. The test checks exact
sequence, length, SHA-256 and molecular mass (absolute tolerance 0.05 Da).

**Scope:** Stage 5 is complete for the declared paper claim scope only: these two protein sequence records and the molecular-mass descriptor. It is not a truth set for structure coordinates, folding, function, binding, genomics, RNA, chemistry, simulation, omics, phylogeny, pharmacogenomics or clinical outcomes. All other domains remain not independently biologically validated; the full A–N biological truth-set matrix remains partial.

## Truth-set intake contract

Every L4 dataset added to the repository must have a manifest containing:
1. source organization, canonical URL, release/version and retrieval date;
2. license and redistribution permission;
3. SHA-256 for every immutable fixture;
4. genome build, coordinate convention, units and reference sequence where relevant;
5. expected output provenance and independent method/version;
6. metric definitions (for example precision/recall, RMSD, RMSE or topology score);
7. exclusions, ambiguity policy, tolerance and known limitations.

Do not check in patient-identifiable data. Synthetic cohort/PGx fixtures must remain
explicitly synthetic. Do not infer clinical utility from computational agreement.

## Resource and performance protocol

- Record wall time, CPU/platform, Python and dependency versions, input hashes,
  warm-up count, repetitions, median and dispersion.
- Measure Python-managed peak allocations separately from native-library memory;
  do not label tracemalloc output as total process RSS.
- Test just-below, at-limit and over-limit inputs for every declared resource budget.
- Use multiple input sizes and report scaling; never extrapolate from one size.
- Keep benchmark output raw (JSON/CSV) and generate charts from those raw results.
- Compare like-for-like algorithms and semantics; do not create one aggregate
  leaderboard across unlike scientific tasks.

## Publication release gates

A release candidate is eligible for a software-engineering claim only when:
- all A–N service suites and the complete repository suite pass;
- the all-optional Linux integration run has zero skipped tests;
- dependency audit, schema checks, static checks and benchmark smoke tests pass;
- the exact commit, environment, raw reports and SBOM are archived.

A biological-accuracy claim additionally requires relevant L4 datasets and
predeclared metrics. A performance claim additionally requires repeated L5
measurements on disclosed hardware. Unsupported domains must be marked
"not yet independently validated" in the paper rather than silently generalized.
