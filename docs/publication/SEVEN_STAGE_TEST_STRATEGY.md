# Molecularis: seven-stage verification and publication evidence strategy

**Status vocabulary:** `implemented` means executable checks already exist; `partial` means some checks exist but acceptance criteria are not all met; `pending` means qualifying evidence is not yet available. A status describes the acceptance criteria in this strategy, not merely the presence of files. A document or CI workflow is not proof that a stage passed.

## Purpose and claim boundary

The machine-readable gate/status companion is [seven-stage-test-strategy.json](seven-stage-test-strategy.json). Keep its stage IDs, status vocabulary and evidence paths synchronized with this document.

This strategy defines verification of Molecularis as a multi-domain scientific software workbench. It separates engineering correctness from scientific agreement, biological validity, clinical utility and performance. A green engineering suite means only that tested contracts passed for the recorded commit and environment. It does not establish that every model, biological inference or clinical interpretation is correct.

Apply the same seven stages independently to `CORE` and `Publication/Software/001`. Run and report each branch separately. Do not merge branches as part of verification.

## Seven stages at a glance

| Stage | Name | Evidence required | Current maturity |
|---|---|---|---|
| 1 | Build, dependencies and static integrity | clean install, registry/schema checks, lint, compile, dependency audit, SBOM | Implemented in CI; verify each run |
| 2 | Unit, boundary and invariant correctness | deterministic tests, invalid-input tests, numerical/property invariants, no unexpected skips | **Implemented for the declared gate**; latest all-extras branch-head CI passed the complete suite with zero skips. Coverage remains descriptive, not a pass threshold |
| 3 | A–N service integration and workflows | 14 domain suites, artifact lifecycle, provenance, workflow execution, full repository suite | **Implemented** — all A–N suites and full all-extras suite pass; clean-checkout Sequence/Kinetics demos and two cross-domain handoffs pass on both branch heads |
| 4 | Independent mathematical and algorithmic references | analytic solutions, hand calculations, independent implementation parity and tolerances | **Implemented for the declared paper claim scope** — 17 analytic checks and seven independent reference runners pass; unsupported claims remain excluded |
| 5 | Biological truth-set validation | licensed, versioned, checksummed public fixtures, predeclared metrics and independent expected results | **Implemented for the declared paper claim scope only** — two PDB protein SEQRES records pass; all other A–N domains remain explicitly not biologically validated |
| 6 | Performance, memory and scale | repeated workloads, scaling curves, peak RSS, resource budgets, comparator parity and raw measurements | **Implemented for bounded synthetic scaling** — 14 domains × 3 sizes × 3 timed runs, dispersion, per-child peak RSS, raw JSON and SVG. Alignment remains ~57–74× (CORE) and ~57–87× (publication) slower than Biopython |
| 7 | Reproducibility, provenance and release freeze | exact commit, clean tree, locked environment, input/output hashes, seeds, raw reports, SBOM and tagged release | Reproducibility evidence is recorded for exact CI commits; **release freeze remains partial** until immutable tag, persistent archive/DOI, post-tag verification and independent second-environment evidence are complete |

A stage may be reported as passed only when every applicable acceptance criterion is satisfied and evidence is attached to the exact commit. Stage 4 and Stage 6 are passed only within their explicitly bounded scopes; Stage 5 is passed only for its two-record protein sub-scope; Stage 7 remains partial. If not applicable, document why; never silently mark it passed.

---

## Stage 1 — Build, dependencies and static integrity

**Question:** Can a clean supported environment install and inspect the software without hidden local state?

Required checks:
- Install from a clean checkout using the documented Python version and declared extras.
- Validate capability registry and all JSON schemas.
- Run configured Ruff fatal/error checks and compile all Python sources.
- Resolve and audit the installed dependency set; preserve audit output and environment inventory/SBOM.
- Run benchmark smoke commands only as execution checks, not performance claims.
- Verify package imports and documented entry points.

Acceptance criteria:
- Clean install succeeds on the declared CI platform.
- Registry, schema, lint and compile checks exit zero.
- Dependency audit has no unaccepted findings. Exceptions must be reviewed, scoped, dated and recorded.
- SBOM matches the exact resolved environment and commit.
- No undocumented dependency is required for the advertised core installation.

Evidence: CI run URL, commit SHA, Python/platform, dependency inventory, audit output, SBOM and static-check logs.

Current evidence locations: `.github/workflows/ci.yml`, `scripts/check_registry.py`, `scripts/validate_schemas.py`, `scripts/generate_environment_sbom.py`.

## Stage 2 — Unit, boundary, invariant and failure-path correctness

**Question:** Do individual components honor their contracts, including invalid and resource-constrained inputs?

Required checks:
- Run the complete `tests/` suite.
- Cover normal, empty/minimal, malformed, wrong-type, out-of-range, missing-file, corrupt-artifact and unavailable-adapter cases.
- Test numerical invariants and conservation properties where applicable.
- Test resource limits below, at and above the limit.
- Test deterministic serialization, stable identifiers and hash verification where promised.
- Keep optional integrations optional in the core install. Do not fake missing scientific packages to turn skips green.
- In the all-extras Linux gate, install every declared supported extra and require zero skips. Android/Termux may report documented platform-unavailable adapters.

Acceptance criteria:
- No failures or errors.
- Zero unexpected skips. All-extras gate uses `--require-no-skips`.
- Every allowed skip has a reason and maps to a declared optional dependency or unsupported platform.
- Assertions validate meaningful outputs, not merely absence of exceptions.
- Every fixed bug receives a regression test.

Evidence: full pytest report, skip reasons, environment, coverage XML/JSON and regression-test references.

Current evidence locations: `tests/`, `scripts/publication/run_domain_evaluation.py`, `docs/publication/OPTIONAL_SCIENTIFIC_TESTS.md`. Coverage is descriptive, not a quality score; do not invent a threshold before measuring and reviewing assertion quality.

## Stage 3 — A–N service integration and end-to-end workflows

**Question:** Do the 14 domain services work through their public interfaces and exchange artifacts correctly?

| ID | Domain | Primary integration focus |
|---|---|---|
| A | Molecular | molecule schema, graph, metadata, artifact integrity and lineage |
| B | Sequence | parsing, validation, transformation, alignment and output reconstruction |
| C | Structure | PDB/mmCIF parsing, geometry, atom correspondence and RMSD contracts |
| D | Chemistry | graph contracts, fingerprints, substructure and similarity semantics |
| E | Protein | sequence validation, descriptors, motifs and design-brief contracts |
| F | Genomics | assembly QC, ORF, GFF3/VCF parsing and coordinate conventions |
| G | DNA/RNA | alphabets, reverse complement, transcription, translation and folding bounds |
| H | Simulation | protocol validation, energy series, engine contracts and artifact provenance |
| I | Kinetics | reaction-network validation, integration, time grids and convergence behaviour |
| J | Omics | matrix validation, normalization, diversity, correlation and missing values |
| K | Phylogeny | distance models, Newick parsing, tree construction and reproducibility |
| L | Pharmacogenomics | release-pinned definitions, allele matching and phase handling |
| M | Cohorts | synthetic aggregates, missingness, disclosure controls and small-cell suppression |
| N | Workflows | DAG validation, execution order, budgets, failure propagation and artifact lineage |

Run each service suite independently, then the full repository suite. Execute at least two documented clean-checkout workflows spanning multiple services. Preserve exact inputs, commands, outputs and hashes.

Acceptance criteria:
- All A–N service suites pass.
- Complete `tests/` suite passes in all-extras environment with zero skips.
- End-to-end workflows complete from clean checkout; output schemas and hashes are verified.
- Workflow failure, cancellation, missing-input and budget-exceeded paths are tested.
- Synthetic cohort/PGx examples are labeled synthetic.

Current evidence locations: `tests/test_*_service.py`, `scripts/publication/run_domain_evaluation.py`, `scripts/publication/demo_sequence.py`, `scripts/publication/demo_kinetics.py`, `scripts/publication/demo_domain_handoffs.py`, and the exact-head Actions artifacts linked in `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md`.

## Stage 4 — Independent mathematical and algorithmic references

**Question:** Do selected calculations agree with truths independent of the implementation under test?

Required checks:
- Use closed-form or hand-computed expected values where possible.
- Pin mature independent implementations and configure equivalent semantics.
- Predeclare absolute/relative tolerances, units, coordinate conventions, gap models, parameters and ambiguous-input handling.
- Compare values and structural properties (e.g. alignment traceback reconstructs both inputs).
- Treat disagreements as failures or documented semantic differences; never silently widen tolerances after seeing results.

Existing analytic suite: `tests/test_scientific_reference_validation.py` contains deterministic analytic/invariant checks for molecular graph connectivity/formula, sequence transformations and alignment, protein residue mass, contig N50/GC, structure rigid-transform RMSD, Tanimoto set similarity, Jukes–Cantor distance, Newick patristic distances, CPM normalization, Shannon entropy, simulation and kinetics calculations.

These are analytic/invariant checks, **not 17 independent external biological datasets**. Selected independent implementation comparisons are additionally recorded in `docs/publication/STAGE_4_5_REFERENCE_VALIDATION.md` (Biopython, RDKit and Biotite). For the declared paper claim scope, the Stage 4 gate is passed: claim-to-reference mappings, semantics, fixtures, tolerances and results are recorded. Broader future manuscript claims require additional references.

Seven additional reference runners passed in the branch-head CI: `validation/genetic_code_biopython_reference.py`, `validation/structure_biopython_reference.py`, `validation/phylo_biopython_reference.py`, `validation/kinetics_scipy_reference.py`, `validation/omics_nb2_scipy_reference.py`, `validation/pkpd_scipy_reference.py`, and `validation/chemistry_reference.py`. The claim-to-reference scope is documented in `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md`. Additional comparisons still needed for any future broader manuscript claims:
- Kinetics: expand the existing SciPy reference check with step-refinement convergence and a documented error norm across representative systems.
- Sequence: add broader alignment cases and document tie-breaking differences beyond the current Biopython score/traceback parity.
- Chemistry: broaden RDKit checks only where representation, aromaticity, stereochemistry and descriptor definitions are identical.
- Structure: extend the pinned Biotite comparison to curated structures and additional geometry contracts.
- RNA folding/simulation and remaining domains: compare only with matching models, parameters, force fields, temperatures and constraints.

Acceptance criteria:
- Each comparison identifies reference source/version, fixture hash, method, parameters, units and tolerance.
- At least one independent reference comparison exists for each algorithmic claim in the manuscript.
- Analytic checks are not described as biological truth-set validation.
- A false scientific-validation flag is investigated, not overridden because lower-level assertions pass.

Current evidence locations: `tests/test_scientific_reference_validation.py`, `docs/publication/SCIENTIFIC_VALIDATION_MATRIX.md`, `docs/publication/COMPARATIVE_BENCHMARK_PROTOCOL.md`.

## Stage 5 — Biological truth-set validation

**Question:** Does the software reproduce independently curated biological results on realistic, versioned public data?

This stage is required before domain-level biological-accuracy claims. Synthetic fixtures or agreement with an adapter called internally do not replace it.

Every dataset must have a manifest containing:
1. Dataset title, source organization, canonical URL/accession, release/version and retrieval date.
2. License and redistribution permission; where redistribution is prohibited, provide a retrieval script and checksum verification rather than copying data.
3. SHA-256 for every fixture and expected-output file.
4. Reference genome/build, coordinate convention, units, sequence/structure identifiers and preprocessing steps where relevant.
5. Independent expected-output source, method and version.
6. Predeclared metric definitions (precision, recall, F1, sensitivity, specificity, RMSD, RMSE, topology score, etc.).
7. Inclusion/exclusion rules, ambiguous cases, missing-value policy, tolerance and known limitations.
8. Dataset card describing intended use and prohibited generalizations.

Never commit patient-identifiable data, private clinical records, credentials or restricted datasets. Synthetic cohort and pharmacogenomics fixtures must remain clearly labeled synthetic.

Domain metrics:
- Sequence/genomics: exact-match rate, precision/recall/F1 for calls or annotations, coordinate correctness and ambiguity handling.
- Structure: atom correspondence, RMSD protocol, geometry outliers and missing-residue handling.
- Chemistry/molecular: graph identity, stereochemistry, valence and descriptor parity under identical definitions.
- Protein: residue/sequence agreement and defined descriptor/motif metrics.
- RNA folding: base-pair precision/recall and free-energy differences under identical model parameters.
- Phylogeny: topology agreement, Robinson–Foulds distance and branch-length error on known trees.
- Kinetics/simulation: trajectory or observable error against published/reference solutions with units and model assumptions.
- Pharmacogenomics: exact release-pinned allele/variant concordance only; no clinical recommendation claim.
- Omics: controlled reference matrices with independent calculations and stated statistical assumptions.
- Cohorts: synthetic aggregate correctness and privacy attack tests; no claim of clinical cohort validation from synthetic data.

Acceptance criteria:
- A manifest and reproducible runner exist for every domain claimed as biologically validated.
- Results use predeclared metrics on pinned data.
- Licensing and privacy review are complete.
- Limitations and dataset representativeness are reported.
- Domains without qualifying evidence remain **not independently biologically validated**.

Current status: Stage 5 is complete only for the manuscript's bounded protein sequence/length/molecular-mass claim using two public PDB-derived SEQRES records. Other A–N domains remain not independently biologically validated and are excluded from biological-accuracy claims. Cohort and pharmacogenomics examples remain synthetic-only. No general biological or clinical accuracy claim is justified.

## Stage 6 — Performance, memory, scalability and resource safety

**Question:** How do runtime and resource use change with input size, and are declared limits enforced?

Required checks:
- Define realistic reproducible workloads per domain; disclose synthetic vs biological data.
- Use multiple sizes (at least three meaningful sizes per scaling claim), warm-ups and repeated measurements.
- Report median and dispersion (IQR or standard deviation), not a single fastest run.
- Record CPU, architecture, RAM, OS, Python/dependency versions, thread settings and accelerator mode.
- Measure process peak RSS separately from Python `tracemalloc`. Never label tracemalloc as total memory.
- Test just-below, at-limit and over-limit values for every resource budget, timeout, memory/cell ceiling and output-size control.
- Compare only equivalent algorithms, data, parameters and semantics. Establish quality parity before runtime comparisons.
- Preserve raw JSON/CSV measurements and generate figures from those files.

Acceptance criteria:
- Benchmark commands run in a clean environment.
- Raw measurements, environment and input hashes are archived.
- Scaling plots show all measured sizes and dispersion.
- Resource ceilings fail safely and predictably.
- No product-wide speed/superiority claim is inferred from one algorithm or synthetic workload.

Current evidence: the branch-head CI runs execute `scripts/publication/benchmark_domain_suite.py` across all 14 A–N services, three deterministic synthetic workload sizes per service, one warm-up and three timed fresh-process repetitions per point. The runner records median, quartiles, IQR, standard deviation, min/max and per-child `ru_maxrss`, separately from Python `tracemalloc`, and emits raw JSON plus SVG. Both branch runs report 14 domains and zero benchmark failures. This passes the bounded synthetic engineering-scaling acceptance criterion; it does not establish biological performance, representative public-data performance or product-wide speed. The separate sequence-alignment comparator remains a negative result: Molecularis is substantially slower than Biopython.

Current evidence locations: `services/*/benchmarks/`, `scripts/publication/benchmark_sequence_alignment.py`, `docs/publication/COMPARATIVE_BENCHMARK_PROTOCOL.md`.

## Stage 7 — Reproducibility, provenance and release freeze

**Question:** Can another person reproduce the reported result from the exact source, environment and inputs?

Required checks:
- Run from a clean checkout with recorded branch and exact commit SHA.
- Require a clean working tree for release evidence.
- Pin Python/dependency versions; preserve resolution output and SBOM.
- Record random seeds, thread counts, hardware and environment variables affecting outputs.
- Hash input fixtures, generated outputs and raw reports with SHA-256.
- Store exact commands, stdout/stderr, exit codes, timestamps and test counts.
- Re-run in a second clean environment when deterministic reproducibility is claimed.
- Distinguish byte-for-byte deterministic outputs from numerical equivalence within stated tolerance.
- Freeze a release branch/tag only after required gates pass; archive source and evidence persistently.

Acceptance criteria:
- Every paper table/figure maps to raw artifact, command and commit.
- Complete workflow reruns from documented instructions.
- Nondeterminism is measured and explained.
- Exact release tag is tested after creation; do not cite a moving branch as released software.
- SBOM, license review, dependency audit, changelog, citation metadata and release archive are complete.

Historical evidence locations: exact-commit Actions run metadata, `requirements-freeze.txt`, `SHA256SUMS`, test reports, seven reference reports, demo outputs, benchmark JSON/SVG and SBOM artifacts; see `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md`, `STAGE_7_RELEASE_FREEZE_AUDIT_2026-12-03.md` and `DEEP_AUDIT_2026-12-03.md`. Latest recorded historical runs: CORE `47101409106` at `40342a3e58444b168650945cfba3b46d75b0c1d4`; publication-preparation snapshot `47101546985` at `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a`. These do not certify current branch heads after subsequent metadata/workflow/documentation changes; fresh CI is required. Stage 7 remains **partial**: no immutable tag/release or DOI archive exists; post-tag verification and an independent second-environment rerun remain outstanding. Actions artifacts expire 2027-03-03 and are not a persistent archive.

## Canonical run commands

Run on Linux x86_64 / Python 3.11 in a clean checkout, separately for each branch:

```bash
python -m pip install -e ".[dev,model,sequence,genomics,chemistry]"
export PYTHONPATH="$PWD/python"

# Stage 1: static and schema checks
python scripts/check_registry.py
python scripts/validate_schemas.py
ruff check --select E9,F python scripts tests
python -m compileall -q python scripts

# Stages 2–4: A–N plus analytic references, strict no-skip policy
python scripts/publication/run_domain_evaluation.py \
  --profile focused --include-reference-checks --require-no-skips \
  --output artifacts/publication-evaluation/domain-evaluation-all-extras.json

# Stages 2–3: full repository suite
python scripts/publication/run_domain_evaluation.py \
  --profile repository --require-no-skips \
  --output artifacts/publication-evaluation/repository-tests-all-extras.json

# Stage 6: task-specific comparator; do not generalize to the whole product
python scripts/publication/benchmark_sequence_alignment.py \
  --lengths 64,128,256,512 --repetitions 5

# Stage 7: preserve exact environment
mkdir -p artifacts/publication-evaluation
python -m pip freeze --exclude-editable > artifacts/publication-evaluation/requirements-freeze.txt
python scripts/generate_environment_sbom.py \
  --output artifacts/publication-evaluation/environment.spdx.json
git rev-parse HEAD
git status --porcelain
```

The CI workflow is the canonical automated gate for dependency audit, SBOM upload, optional-package assertions, coverage and benchmark artifact upload. Do not claim Stage 1 passed from the commands above alone if dependency audit or SBOM generation was not run.

### Android / Termux target-device run

Run core-compatible tests on the actual device; do not force-install heavy native extras solely to eliminate skips:

```bash
export PYTHONPATH="$PWD/python"
python scripts/publication/run_domain_evaluation.py --profile focused \
  --output artifacts/publication-evaluation/termux-domains.json
python scripts/publication/run_domain_evaluation.py --profile repository \
  --output artifacts/publication-evaluation/termux-repository.json
```

Record device, Android version, CPU architecture, Python version, package versions, exact commit and every skip reason. Linux all-extras CI does not prove Android support for every optional native adapter.

## Evidence package layout

Keep generated evidence out of source-controlled test fixtures unless there is a specific review reason. Archive a release evidence bundle in CI artifacts or the DOI repository:

```text
artifacts/publication-evaluation/
  domain-evaluation-all-extras.json
  repository-tests-all-extras.json
  coverage.xml
  coverage.json
  requirements-freeze.txt
  environment.spdx.json
  dependency-audit.txt
  run-metadata.json
artifacts/publication-benchmarks/
  <benchmark-name>.json
  <benchmark-name>-runtime.svg
  <benchmark-name>-memory.svg
validation/
  manifests/
    <dataset-id>.json
  fixtures/
    <domain>/
      README.md
      <licensed-or-synthetic-fixture>
```

Each run-metadata record should include repository, branch, commit, dirty-tree flag, UTC start/end, command, exit code, Python/platform, package versions, input/output hashes, seeds and artifact locations. Missing fields must remain null with an explanation, not fabricated.

## Publication decision rule

- **Engineering software description:** Stages 1–3 and 7 must pass for the exact release; Stage 6 is required for any performance claim.
- **Algorithmic correctness claim:** add Stage 4 evidence for the exact algorithm and parameter domain.
- **Biological accuracy claim:** add Stage 5 truth-set evidence for every named domain/task.
- **Clinical utility or safety claim:** this software test plan is insufficient; separate clinical, regulatory, privacy and expert validation is required.

Report positive and negative results, skipped/unavailable adapters, unsupported platforms, pending truth sets and limitations. Never translate a passing test count into a claim that Molecularis is clinically validated, universally accurate or superior to established tools.
