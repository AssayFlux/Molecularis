# Paper 01 — A–N engineering evaluation protocol

**Branch:** \`publication/software-paper-prep\`  
**Runner commit:** \`789e15d075e42cea8f23ebfde938c043861d2cfc\`  
**Status:** runner and protocol implemented; no new test execution is claimed.

## 1. Evidence levels

1. **Implementation inventory:** source, service contracts, schemas, tests and benchmark programs exist at the audited commit.
2. **Engineering verification:** named test profiles execute and record results on an exact commit/environment.
3. **Scientific validation:** independent references, appropriate metrics/tolerances and specialist review support a specific scientific claim.

A pass at one level never implies a pass at the next. The runner always records \`scientific_validation: false\`.

## 2. Implemented runner profiles

### Focused A–N profile (default)

Runs the fourteen canonical service test modules in separate pytest processes:

| Letter | Domain | Test module |
|---|---|---|
| A | Molecular | \`tests/test_molecular_service.py\` |
| B | Sequence | \`tests/test_sequence_service.py\` |
| C | Structure | \`tests/test_structure_service.py\` |
| D | Chemistry | \`tests/test_chemistry_service.py\` |
| E | Protein | \`tests/test_protein_service.py\` |
| F | Genomics | \`tests/test_genomics_service.py\` |
| G | DNA/RNA | \`tests/test_dna_rna_service.py\` |
| H | Simulation | \`tests/test_simulation_service.py\` |
| I | Kinetics | \`tests/test_kinetics_service.py\` |
| J | Omics | \`tests/test_omics_service.py\` |
| K | Phylogeny | \`tests/test_phylogeny_service.py\` |
| L | Pharmacogenomics | \`tests/test_pharmacogenomics_service.py\` |
| M | Cohorts | \`tests/test_cohorts_service.py\` |
| N | Workflows | \`tests/test_workflows_service.py\` |

These canonical modules are focused entry points, not exhaustive per-domain coverage.

### Full repository profile

Runs the complete \`tests/\` pytest collection in one process. It complements, rather than replaces, the focused profile. A full-suite pass does not establish that every capability is tested or scientifically correct.

## 3. Runner safeguards and report

The runner records commit, branch, dirty-working-tree state, Python/platform information, pytest availability/version output, UTC start/end, exact commands, exit codes, durations, parsed counts and stdout/stderr. It rejects an optional mismatched expected commit and emits a JSON report even on preflight failure. The report's SHA-256 is printed after writing.

Default output: \`artifacts/publication-evaluation/domain-evaluation.json\`.

A non-zero exit means preflight failed or at least one selected suite failed. Preserve original reports; never edit counts manually.

## 4. Commands

Install development dependencies:

\`\`\`bash
python -m pip install -e ".[dev]"
\`\`\`

Focused A–N evaluation:

\`\`\`bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py
\`\`\`

Selected focused domains:

\`\`\`bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py --domain A --domain B --domain I
\`\`\`

Full repository suite:

\`\`\`bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py --profile repository
\`\`\`

Pin the run to a known commit (the command fails preflight if HEAD differs):

\`\`\`bash
PYTHONPATH=python python scripts/publication/run_domain_evaluation.py --expected-commit YOUR_COMMIT_SHA
\`\`\`

## 5. Required follow-up evaluation (not automated by these two profiles)

- **Extended domain coverage:** inspect each domain's complete test inventory and acceptance criteria; map additional tests only after verifying their actual scope. Optional dependencies must be reported as skipped/unavailable, never counted as passed.
- **Shared platform tests:** explicitly identify and run artifact-store, contract/schema, capability-registry, Rulebook, provenance, security/governance and integration suites. The full repository profile includes tests under \`tests/\`, but does not label these categories separately.
- **Cross-domain integration:** exercise declared end-to-end workflows and representative typed artifact handoffs. The 182-pair typed-envelope matrix proves schema/media/lineage compatibility only, not semantic scientific conversion.
- **Benchmarks:** run existing benchmark smoke programs separately. Performance claims require controlled repeated measurements, warm-up, hardware/OS/dependency disclosure and summary statistics.
- **CI:** obtain a workflow run on the exact frozen publication commit (manual dispatch or PR targeting CORE, according to workflow triggers). Historical CI is not current-commit evidence.
- **Scientific references:** specify reference/version, fixture, metric, tolerance and applicability for each claim; obtain domain-expert review where appropriate.

## 6. Evidence archive requirements

For every run, preserve exact commit and branch, dirty state, environment/dependency versions, commands, exit codes, per-suite counts, full JSON report and SHA-256, logs, warnings/skips and relevant CI run identifiers. Never aggregate results from different commits into one total.

## 7. Interpretation limits

- Implemented means the documented code scope exists at the cited commit.
- Focused tests passed means only the selected service modules passed in the recorded environment.
- Repository tests passed means the configured \`tests/\` suite passed; it is not a security or scientific certification.
- Scientific validation requires independent references or expert review and cannot be inferred from synthetic fixtures.
- Platform P0 isolation, recovery, identity, egress and institutional-review gates remain separate.
