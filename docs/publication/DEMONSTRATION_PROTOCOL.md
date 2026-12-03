# Paper 01 — reproducible demonstration protocol

**Status (2026-12-03):** both standalone demonstrations were executed by the repository owner in Termux and returned `status: passed`. Sequence was run with commit argument `dbe7ad21768224993bc96c345d795ab4c16d4424`; its output JSON SHA-256 is `20d0f151a38097dc74dc0ead9a42306ac48e72fa726f372c19142894e5ef54ba` and scientific-result SHA-256 is `a55b351688100b0867b66a38ac345405a0195f6fb2c8381a16cabf77f7513d1a`. Kinetics was run with commit argument `fecf79f109aba4b2be78334e68e4cb530e868207`; its output JSON SHA-256 is `2bc5d545bb6e8ac5c4428220dda960e1005018a5c87fff841598b781a3968379` and scientific-result SHA-256 is `5075248fff92e4797627b9cacab25c693904ef54e834175266ae03ac4098c4bb`. The reported numerical values are recorded below. These are owner-provided Termux run records, not independently reproduced runs. The JSON output files have not yet been copied into the repository's immutable evidence archive. The clean paper-release demonstration and full test/CI evidence remain pending.  
**Rule:** every reported output must be regenerated from the exact immutable paper commit.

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
These are deterministic sequence-format/translation fixtures. They do not establish gene function, biological activity, annotation accuracy or independent scientific acceptance. The sequence service acceptance record itself lists independent translation-table and edge-case review as pending.

**Paper evidence still required**
1. Run the documented clean installation and the focused tests on the frozen release.
2. Save command output, environment versions, commit SHA and test summary.
3. Capture artifact ID, SHA-256, schema, media type and lineage from a reproducible example script.
4. Cross-check translation behaviour against a named authoritative genetic-code reference and document the table/version used.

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
This is a synthetic, idealized first-order model. It does not validate a biochemical mechanism, experimental parameter, stiff system behaviour or broad solver accuracy. The kinetics acceptance record explicitly defers independent solver comparisons and kinetic benchmark/reference concordance.

**Observed owner-run Termux results (2026-12-03)**

| Step size (s) | Steps | Absolute error A | Absolute error B | Mass-balance residual |
|---:|---:|---:|---:|---:|
| 0.01 | 200 | 6.94799773271e-12 | 6.94866386652e-12 | 6.66133814775e-16 |
| 0.005 | 400 | 4.32709423848e-13 | 4.34208224931e-13 | 1.44328993201e-15 |
| 0.001 | 2000 | 3.05311331772e-16 | 6.66133814775e-16 | 3.33066907388e-16 |

Maximum component-wise absolute error decreased by factors 16.003 and 651.833. Pairwise observed orders are approximately 4.000 and 4.026; the second estimate is influenced by floating-point round-off at the finest step. The invalid time-grid negative test was rejected with `ValueError` and the expected message. The script assertions all reported true, including mass balance within 1e-12 and error reduction at each refinement.

**Paper evidence still required**
1. Transfer the actual JSON reports into a versioned, immutable evidence archive and verify their checksums there.
2. Re-run the focused tests and both scripts from a clean checkout of the frozen paper release.
3. Record artifact digest, schema, provenance and exact environment from the JSON reports.
4. Obtain an independent solver/reference comparison if making claims beyond this analytic first-order fixture.
5. Keep the result labelled as a synthetic mathematical reference demonstration, not experimental or broad scientific validation.

## Why these two workflows

They exercise two different domain services and the shared artifact/Rulebook pattern. Both have existing deterministic tests and synthetic inputs, so they are better first demonstrations than a large cross-domain biological claim. A cross-service sequence-to-protein handoff is present in tests/test_domain_integration.py, but its conversion is explicitly caller-owned; it should be a secondary architecture test, not evidence that Molecularis independently translates or validates protein biology.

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
