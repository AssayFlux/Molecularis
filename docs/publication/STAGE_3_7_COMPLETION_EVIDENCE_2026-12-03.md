# Stage 3–7 completion evidence — 2026-12-03

## Scope

This report records the clean-checkout verification performed independently on the two maintained branches. It does not claim that all fourteen domains have been biologically validated, that Molecularis is clinically useful, or that it is faster than established implementations.

## Exact branch-head runs

| Branch | Tested commit | GitHub Actions | Full all-extras repository tests | Focused A–N + analytic checks | Coverage |
|---|---|---|---:|---:|---:|
| CORE | `4d7c33dc1fae14eea959804380161a40c8d75fa1` | [Run 47091267027](https://github.com/AssayFlux/Molecularis/actions/runs/47091267027) | 1,033 passed, 0 skipped | 162 passed, 0 skipped | 83.35% |
| publication/software-paper-prep | `089d47cca37aec72e58d1da505c1ddd1df28e03a` | [Run 47091286742](https://github.com/AssayFlux/Molecularis/actions/runs/47091286742) | 1,030 passed, 0 skipped | 162 passed, 0 skipped | 83.34% |

All six jobs passed on each branch. The focused result comprises 145 A–N service checks plus 17 analytic/reference checks. The full suite was run with the strict all-extras zero-skip policy.

## Stage 3 — A–N integration and workflows

**Implemented and passed on both branch heads.**

- All fourteen A–N service suites passed.
- The complete all-extras repository suite passed with zero skips.
- Clean-checkout Sequence and first-order Kinetics demonstrations completed and wrote hash-identified JSON reports.
- The cross-domain demonstration completed two typed, provenance-preserving handoffs: DNA/RNA (G) → Sequence (B), and Sequence (B) → Protein (E).
- Both handoffs verified target artifact round-trips, source/verification lineage, and caller-owned semantic conversion.
- The cross-domain demonstration uses synthetic records. Its B→E protein payload is caller-supplied; it does not claim to perform or validate translation.

Executable evidence:
- `scripts/publication/demo_sequence.py`
- `scripts/publication/demo_kinetics.py`
- `scripts/publication/demo_domain_handoffs.py`
- `tests/test_domain_integration.py`

## Stage 4 — Independent mathematical and algorithmic references

**Implemented and passed for the algorithms explicitly covered by the paper's claim scope.**

The 17 analytic/reference tests passed. Seven additional independent reference runners returned `overall_pass: true` in both branch runs:

| Algorithm / check | Independent reference |
|---|---|
| Genetic-code translation tables | Biopython `CodonTable` |
| Structure parsing, contacts and rigid-body RMSD | Biopython Bio.PDB + NumPy |
| Neighbor-joining / patristic distances | Biopython |
| Michaelis–Menten parameter fitting | SciPy `curve_fit` |
| NB2 omics likelihood fitting | SciPy `optimize.minimize` |
| One-compartment oral PK ODE | SciPy `solve_ivp` |
| Molecular graph / SDF comparison | RDKit |

These comparisons validate only the stated algorithms, semantics, fixtures and tolerances. Synthetic reference inputs are not independent biological truth sets. Claims outside this table and the analytic test inventory must not be described as independently validated.

## Stage 5 — Biological truth-set validation

**Complete for the declared paper claim scope only.**

The paper's biological truth-set claim is restricted to the protein sequence/length/molecular-mass sub-scope using two pinned public PDB SEQRES records:
- 1CRN chain A — 46 residues
- 1UBQ chain A — 76 residues

Exact sequence and SHA-256 checks pass; molecular masses agree with the independent Biopython reference within the predeclared 0.05 Da tolerance. The manifest records source, license, provenance, checksums, method, metrics and limitations.

This does **not** validate all Protein features or the full A–N workbench. No biological-accuracy claim is made for the other thirteen domains; their truth-set status remains unvalidated/pending.

## Stage 6 — Performance, memory and scalability

**Implemented and passed as a bounded synthetic engineering-scaling profile.**

`scripts/publication/benchmark_domain_suite.py` ran on all 14 A–N services:
- three deterministic synthetic workload sizes per domain (42 workload points);
- one warm-up and three timed fresh-process repetitions per point (126 timed measurements per branch);
- median, Q1, Q3, IQR, standard deviation, minimum and maximum;
- per-child-process `ru_maxrss` high-water mark, recorded separately from Python `tracemalloc`;
- environment, commit and workload-spec hash;
- raw JSON and an SVG scaling chart with independent per-domain axes and Q1–Q3 error bars.

The sequence-alignment comparison remains a negative performance result: Molecularis was approximately **57–74× slower** than Biopython on the tested CORE inputs and **57–87× slower** on the publication branch inputs. The rolling-row/compact-traceback change reduces storage architecture but does not establish competitive runtime. No product-wide speed or superiority claim is supported.

## Stage 7 — Reproducibility, provenance and release freeze

**Reproducibility evidence implemented; immutable release freeze remains pending.**

Each successful all-extras run uploaded:
- focused and full repository JSON reports;
- coverage XML/JSON;
- all three demonstration reports;
- seven independent-reference JSON reports;
- raw 14-domain benchmark JSON and SVG;
- environment freeze, run metadata and SHA-256 manifest;
- a separate environment SBOM artifact.

The metadata pins repository, branch, exact commit, workflow run ID, Python/platform, tracked-source-tree cleanliness, command inventory and output hashes. GitHub Actions artifacts are retained until **2027-03-03**.

Remaining release-freeze items:
1. Create and test an immutable version tag after the release candidate is approved.
2. Archive the source and evidence bundle persistently (for example, a DOI repository).
3. Record the final release archive identifier and verify the archived files against the SHA-256 manifest.

The available GitHub integration can create commits and branches but does not expose a tag/release creation action or DOI-archive connection. Those final external release actions cannot be honestly marked complete here.

## Artifact locations

The all-optional evidence artifact for each run contains:
- `publication-evaluation/domain-evaluation-all-extras.json`
- `publication-evaluation/repository-tests-all-extras.json`
- `publication-evaluation/demos/`
- `publication-evaluation/references/`
- `publication-evaluation/run-metadata.json`
- `publication-evaluation/SHA256SUMS`
- `publication-benchmarks/domain-suite/domain-benchmark-suite.json`
- `publication-benchmarks/domain-suite/domain-benchmark-scaling.svg`

The artifact is available from the linked Actions run until the retention date above. It is not a DOI archive.
