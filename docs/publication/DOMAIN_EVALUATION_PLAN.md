# Paper 01 — A–N domain engineering evaluation plan

**Branch:** `publication/software-paper-prep`  
**Purpose:** evaluate the fourteen implemented A–N service areas using reproducible, commit-pinned engineering tests.  
**Status:** protocol and runner added; no new A–N test run is claimed by this document.

## 1. Evaluation boundary

This evaluation has three separate evidence levels:

1. **Implementation inventory:** source modules, service contracts, schemas, capabilities and acceptance records exist at the evaluated commit.
2. **Engineering verification:** focused tests, repository-wide tests, integration checks and benchmark smoke runs execute and produce recorded results.
3. **Scientific validation:** independent domain references, specialist review, uncertainty analysis and (where appropriate) empirical concordance support specific scientific claims.

A pass at level 1 or 2 does not imply level 3. The runner in this plan performs focused engineering tests only and always records `scientific_validation: false`.

## 2. Focused A–N service test matrix

The initial pass uses the canonical service-level test module for each domain. These are the direct starting points, not a claim that they exhaust every domain-specific test in the repository.

| Letter | Domain | Focused test module | Main engineering evidence to inspect |
|---|---|---|---|
| A | Molecular | `tests/test_molecular_service.py` | Canonical graph model, serialization, structural invariants, artifact integrity, Rulebook and provenance |
| B | Sequence | `tests/test_sequence_service.py` | Alphabet validation, normalization, canonical digest, artifact lifecycle and sequence Rulebook |
| C | Structure | `tests/test_structure_service.py` | Structure document, coordinate/identifier validation, PDB/mmCIF handling, artifact lifecycle |
| D | Chemistry | `tests/test_chemistry_service.py` | Molecular graph document, SDF/JSON round-trip, descriptors/fingerprint and Rulebook capabilities |
| E | Protein | `tests/test_protein_service.py` | Protein sequence artifact, integrity, descriptors, motif capability and Rulebook |
| F | Genomics | `tests/test_genomics_service.py` | Genome artifact, reference/sequence consistency, bounded operations and validation |
| G | DNA/RNA | `tests/test_dna_rna_service.py` | Nucleic-acid type/alphabet rules, canonical artifacts, translation/folding-related operations |
| H | Simulation | `tests/test_simulation_service.py` | NVT/NPT protocol validation, parameter provenance, energy analysis and artifact/Rulebook lifecycle |
| I | Kinetics | `tests/test_kinetics_service.py` | Reaction-network constraints, RK4 analytic fixture, invariants, artifact lifecycle and Rulebook |
| J | Omics | `tests/test_omics_service.py` | Matrix dimensions/values, canonical artifact, normalization/statistical capabilities and Rulebook |
| K | Phylogeny | `tests/test_phylogeny_service.py` | Alignment contract, distance/tree operations, deterministic output, artifact and Rulebook |
| L | Pharmacogenomics | `tests/test_pharmacogenomics_service.py` | Build-aware variant/sample contracts, bounded definition packs, exact-match/no-call handling |
| M | Cohorts | `tests/test_cohorts_service.py` | Synthetic cohort round-trip, aggregate summaries, stratification and small-cell suppression |
| N | Workflows | `tests/test_workflows_service.py` | DAG schema, deterministic topological order, cycle/input rejection, execution and lineage |

The test files contain synthetic fixtures. In particular, the Cohorts fixtures are not patient data; Pharmacogenomics fixtures do not establish clinical concordance; Simulation protocol validation does not establish force-field validity; and passing a workflow test does not validate the scientific correctness of every invoked service.

## 3. Run the focused evaluation

From a clean checkout of the publication branch:

```bash
git switch publication/software-paper-prep
git pull --ff-only
python -m pip install -e ".[dev]"
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py
```

The runner executes each focused service test module in a separate pytest process, in A–N order. It captures the commit and branch where available, Python/platform information, UTC timestamps, per-domain exit code, parsed test counts, elapsed time and complete pytest output.

Default report:

```text
artifacts/publication-evaluation/domain-evaluation.json
```

Run selected domains with repeated flags, for example:

```bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py --domain A --domain B --domain I
```

Stop after the first failing domain:

```bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py --fail-fast
```

A non-zero process exit indicates at least one suite failed or could not be executed. Do not edit the JSON report manually to turn a failure into a pass. Preserve the original report and investigate failures before rerunning.

## 4. Required follow-up passes

The focused matrix is the first pass, not the entire evaluation. After it completes:

1. **Failure triage:** classify failures as code defects, environment/dependency issues, fixture defects or unsupported optional integrations. Record the original failure and the resolution.
2. **Extended domain coverage:** add relevant non-service tests where they exercise distinct functionality (for example, Structure geometry/quality, Genomics parsers/QC, Protein motif/model adapters, Simulation external-engine adapters, Kinetics PK/PD, Omics statistical primitives, Phylogeny utilities, and Workflow connectors). Optional dependencies must be reported as skipped/unavailable, not silently counted as passed.
3. **Shared platform tests:** run artifact-store, contract/schema, capability-registry, Rulebook, provenance, security/governance and domain-integration suites.
4. **Full repository profiles:** run the complete core suite and optional Chemistry, Genomics and Sequence dependency profiles on the same frozen commit. Capture the workflow run IDs and commit SHA.
5. **Cross-domain integration:** test declared end-to-end paths separately from the 182-pair typed-envelope handoff matrix. Typed envelope compatibility is not semantic scientific conversion.
6. **Benchmark evidence:** run existing domain benchmark smoke scripts and, for any performance claim, repeated controlled measurements with hardware, OS, Python/dependency versions, warm-up, repetitions and summary statistics.
7. **Scientific reference evaluation:** define a named independent reference, version, input fixture, metric, tolerance and applicability range for each scientific claim. Obtain specialist review where required. Keep this separate from engineering test counts.

## 5. Evidence and reporting rules

For every evaluation run, archive:

- Exact Git commit SHA and branch/tag.
- Environment and dependency versions.
- Exact commands and exit codes.
- Per-domain and aggregate passed/failed/skipped/error counts.
- Complete machine-readable JSON report and its SHA-256.
- Relevant test logs and CI workflow/run identifiers.
- Known warnings, skips, optional dependency gaps and limitations.

Never combine test counts from different commits into one total. Never infer current-commit status from an older CI run. A GitHub Actions result is attributable only to the commit that the workflow actually tested.

## 6. Interpretation limits

- **Engineering implementation complete** means the documented implementation scope exists; it does not mean every roadmap capability exists.
- **Focused tests passed** means the selected test module passed in the recorded environment; it does not prove all domain functions are covered.
- **Repository CI passed** means the configured checks passed for that commit; it does not prove scientific correctness, security certification or production readiness.
- **Scientific validation** requires independent references and domain-appropriate evidence. It must not be inferred from deterministic synthetic fixtures or self-authored tests.
- The platform's documented isolation, recovery, identity, egress and institutional-review gates remain independent of this A–N service evaluation.

## 7. Current recorded baseline and next action

The repository's service status and acceptance records describe engineering implementation across A–N, with scientific review and formal contract freezes deferred. Those records also contain historical CI evidence from earlier implementation commits. This new runner must be executed on the exact frozen publication commit to produce a comparable, current A–N result.

**Next action:** run the focused matrix from the user's clean Termux checkout, inspect all 14 results, fix genuine failures, and only then update the manuscript's Evaluation section with the measured counts and exact commit. No test results are asserted in this plan.
