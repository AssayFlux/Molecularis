# Paper 01 — reproducible demonstration protocol

**Status (2026-12-04):** three clean-checkout demonstrations and cross-domain artifact handoffs passed in the release-pinned Engine CI run on commit `7451ef55952a44852fda24bd7cc43568948c7b7f` (run [47279275127](https://github.com/AssayFlux/Molecularis/actions/runs/47279275127)); the independent Ubuntu 24.04 / Python 3.12 reproduction also passed (run [47279275075](https://github.com/AssayFlux/Molecularis/actions/runs/47279275075)). The release was published as `Software-v0.1.0` and archived on Zenodo: https://doi.org/10.5281/zenodo.24818428. The run artifacts include the demonstration outputs, environment records and SHA-256 manifest. The earlier owner-run Termux records remain historical evidence only.

**Rule:** publication claims must remain tied to the immutable release commit and its archived evidence; any later source-code change requires a new versioned release and fresh evidence.

## Demonstration A — sequence artifact and Rulebook operations

**Source evidence**
- tests/test_sequence_service.py
- services/sequence/ACCEPTANCE.md
- python/molecularis/sequence_service.py

**Synthetic input**
- Identifier: synthetic
- DNA sequence: ATGGCTTAA

**Existing test expectations**
- Normalized sequence length: 9
- Reverse complement: TTAAGCCAT
- Transcription: AUGGCUUAA
- Translation using table 1: MA* (ordinary translation)
- Complete CDS translation: MA, with terminal stop codon TAA recorded
- GC fraction: 3/9
- Sequence artifact digest and round-trip integrity are checked
- Rulebook execution checks SEQ-001 through SEQ-005
- Invalid alphabet, duplicate JSON keys, wrong artifact type and byte-budget violations are rejected

**Scientific boundary**
These are deterministic sequence-format/translation fixtures. They do not establish gene function, biological activity, annotation accuracy or independent scientific acceptance. Selected translation-table behaviour now passes the pinned Biopython genetic-code reference runner; broader ambiguous-input, organism-specific and biological-annotation claims remain outside the demonstrated scope.

**Evidence completed in clean-checkout CI**
1. The documented all-extras install and strict focused/full suites passed on both exact commits.
2. Environment, commit, test counts and run metadata were recorded.
3. Artifact ID, SHA-256, schema, media type and round-trip result are in the demo JSON and SHA-256 manifest.
4. Standard genetic-code table parity passed against Biopython; the demo still uses an explicitly selected table and does not infer organism or gene context.

**Completed for version 0.1.0:** the clean-checkout demonstrations ran on the immutable release commit, and the release archive and evidence are available through the Zenodo record and linked GitHub Actions artifacts.

## Demonstration B — first-order reaction kinetics

**Source evidence**
- tests/test_kinetics_service.py
- services/kinetics/ACCEPTANCE.md
- python/molecularis/kinetics_service.py

**Synthetic model**
A → B, with initial concentrations A(0)=1 and B(0)=0, first-order rate constant k=0.7, duration t=2.0 and RK4 step size 0.001.

**Independent analytic reference**
For the stated first-order model:
- A(t) = exp(-kt) = exp(-1.4)
- B(t) = 1 - exp(-1.4)
- A(t) + B(t) = 1

The existing test checks the numerical A concentration against exp(-1.4) with relative tolerance 1e-10 and checks mass conservation to numerical tolerance. It also exercises canonical artifact round-trip and Rulebook simulation.

**Scientific boundary**
This is a synthetic, idealized first-order model. It does not validate a biochemical mechanism, experimental parameter, stiff system behaviour or broad solver accuracy. The fixed-step first-order RK4 example is checked against its closed-form analytic solution. General solver accuracy, stiff-system behaviour and experimental kinetic validation remain outside the demonstrated scope; the separate SciPy reference runners cover only the specific Michaelis–Menten and PK/PD calculations listed in the reference-validation report.

**Observed owner-run Termux results (2026-12-03)**

| Step size (s) | Steps | Absolute error A | Absolute error B | Mass-balance residual |
|---:|---:|---:|---:|---:|
| 0.01 | 200 | 6.94799773271e-12 | 6.94866386652e-12 | 6.66133814775e-16 |
| 0.005 | 400 | 4.32709423848e-13 | 4.34208224931e-13 | 1.44328993201e-15 |
| 0.001 | 2000 | 3.05311331772e-16 | 6.66133814775e-16 | 3.33066907388e-16 |

Maximum component-wise absolute error decreased by factors 16.003 and 651.833. Pairwise observed orders are approximately 4.000 and 4.026; the second estimate is influenced by floating-point round-off at the finest step. The invalid time-grid negative test was rejected with `ValueError` and the expected message. The script assertions all reported true, including mass balance within 1e-12 and error reduction at each refinement.

**Evidence completed in clean-checkout CI**
1. Both scripts and the focused/full all-extras suites ran from clean GitHub checkouts on both branches.
2. Demo JSON reports, artifact digests, schema, provenance, exact environment and SHA-256 manifests are retained in the Actions evidence artifacts.
3. Three step sizes showed decreasing error and mass-balance residuals below 1.5 × 10⁻¹⁵ mol/L.
4. The result remains a synthetic mathematical reference demonstration, not experimental or broad scientific validation.

**Completed for version 0.1.0:** the exact tagged commit was tested in the release-pinned Engine CI and independent clean-runner workflows; the software archive is preserved on Zenodo and the run artifacts retain the evidence manifest and checksums.

## Why these two workflows

They exercise two different domain services and the shared artifact/Rulebook pattern. A third clean-checkout script now demonstrates two cross-service handoffs: DNA/RNA (G) → Sequence (B), and Sequence (B) → Protein (E). Both handoffs preserve source/verification lineage and verify target artifact round-trip. The protein payload is explicitly caller-supplied; this is an architecture test, not evidence that Molecularis independently translates or validates protein biology.

## Reproduction record template

For each final run, record:

- Release tag:
- Git commit SHA:
- Date/time (UTC):
- OS and architecture:
- Python version:
- Install command:
- Test/demo command:
- Exit code:
- Test counts / skipped / warnings:
- Input artifact ID and SHA-256:
- Output artifact ID and SHA-256:
- Schema ID and media type:
- Parent artifact IDs:
- Independent reference and version:
- Observed result:
- Error metric and tolerance:
- Known limitations:


## Clean-checkout CI execution record — 2026-12-03

The following demonstrations were executed successfully in GitHub Actions from a clean checkout on both maintained branches:

- `scripts/publication/demo_sequence.py` — Sequence artifact round-trip, five Rulebook operations, explicit CDS translation and invalid-symbol rejection.
- `scripts/publication/demo_kinetics.py` — first-order A→B RK4 demonstration at three step sizes, analytic reference, mass balance, artifact round-trip, Rulebook execution and invalid time-grid rejection.
- `scripts/publication/demo_domain_handoffs.py` — two typed, provenance-preserving synthetic handoffs: DNA/RNA (G) → Sequence (B) and Sequence (B) → Protein (E).

Publication branch run: [47091286742](https://github.com/AssayFlux/Molecularis/actions/runs/47091286742), commit `089d47cca37aec72e58d1da505c1ddd1df28e03a`. CORE run: [47091267027](https://github.com/AssayFlux/Molecularis/actions/runs/47091267027), commit `4d7c33dc1fae14eea959804380161a40c8d75fa1`.

The raw demonstration reports and checksums are in each run's all-optional evidence artifact. All inputs are synthetic. The B→E protein payload is explicitly caller-supplied; the workflow demonstrates artifact contracts and lineage, not translation correctness or biological validation.
