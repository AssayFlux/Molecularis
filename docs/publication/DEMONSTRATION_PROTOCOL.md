# Paper 01 — reproducible demonstration protocol

**Status (2026-12-03):** the Sequence demo was executed by the repository owner in Termux on commit `dbe7ad21768224993bc96c345d795ab4c16d4424` and returned `status: passed`. Its JSON output SHA-256 was `20d0f151a38097dc74dc0ead9a42306ac48e72fa726f372c19142894e5ef54ba`; scientific-result SHA-256 was `a55b351688100b0867b66a38ac345405a0195f6fb2c8381a16cabf77f7513d1a`. This is owner-provided Termux evidence and has not been independently reproduced here. The standalone Kinetics script was implemented on publication branch commit `1aab0b10e85158882843676510b045fe121b2e3b`; it has not yet been run. The clean paper-release demonstration and manuscript Results remain pending.  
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

**Paper evidence still required**
1. Re-run the test and a standalone example on the frozen release.
2. Record observed A and B values, absolute/relative error against the analytic solution and mass-balance residual.
3. Include step-size convergence (at least three step sizes) and report how error changes.
4. Record artifact digest, provenance and execution budget.
5. Keep the result labelled as a mathematical reference demonstration, not experimental validation.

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
