# Standalone demonstration script plan — Paper 01

**Target branch:** `Publication/Software/001` (active branch name)

**Status note:** This file is a historical planning record. The Sequence, Kinetics and cross-domain demonstration scripts have since been implemented and exercised; see `DEMONSTRATION_PROTOCOL.md` and `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md` for measured evidence.  
**Source baseline:** `CORE` service implementations and tests inspected on 2026-12-03.  
**Status (2026-12-03):** the Sequence standalone script is implemented and has been run by the repository owner in Termux. The Kinetics standalone script is now implemented on the publication branch; its local execution and measured convergence output are still pending. No Kinetics numerical result is reported as measured here.

## Design principles

- Each script runs from the repository root using only the base package dependencies.
- Use a temporary local ArtifactStore so the example is isolated and leaves no persistent user data.
- Exercise the public service API: canonical document → ingest → artifact reload/integrity check → Rulebook execution → JSON report.
- Emit deterministic JSON, with environment, inputs, parameters, output, artifact IDs/digests and validation metrics.
- Do not use external datasets, network services, model providers or optional scientific packages.
- Exit non-zero on a failed invariant/reference comparison.
- Include clear scope and limitations in the report. These examples validate software behaviour and selected mathematical reference cases, not biological or experimental claims.

## Script 1 — sequence service

**Implemented path:** `scripts/publication/demo_sequence.py`

### Input

- Identifier: `synthetic-sequence-demo`
- Type: DNA
- Sequence: `ATGGCTTAA`
- Description: `Synthetic test fixture; not a biological reference sequence.`

### Execution

1. Create a temporary directory and start `MolecularisPlatform`.
2. Register the sequence service.
3. Construct `SequenceDocument`, ingest it with `ingest_sequence`, then reload it with `load_sequence`.
4. Assert canonical sequence and digest equality after round-trip.
5. Execute four independent Rulebooks against the same input artifact:
   - `statistics`
   - `reverse_complement`
   - `transcribe`
   - `translate` with genetic-code table 1 and frame 0
6. Execute a second translation with `cds=True`; record the terminal-stop handling and CDS validation.
7. Emit a JSON report with input sequence, canonical record hash, artifact ID, artifact digest, schema/media type, each Rulebook result, rules checked, environment and limitations.
8. Close the platform in a `finally` block.

### Expected assertions from existing tests

- Normalized input: `ATGGCTTAA`
- Reverse complement: `TTAAGCCAT`
- Transcription: `AUGGCUUAA`
- Translation without CDS mode: `MA*`
- Complete CDS translation: `MA`, validation `passed`, terminal stop `TAA`
- Length: 9; GC fraction: 1/3

The script must assert these values rather than merely print them. If the implementation returns a different shape, investigate and fix the script to match the public API; do not alter scientific expectations to make a test pass.

### Error/negative case

Construct an invalid DNA record containing a non-DNA symbol and confirm validation rejects it. Record the exception class and message in the report; the script should fail if the invalid record is accepted.

## Script 2 — first-order kinetics service

**Implemented path:** `scripts/publication/demo_kinetics.py`

### Model

A → B, first-order mass-action reaction.

- Species: A, B
- Initial concentrations: A(0)=1.0, B(0)=0.0
- Rate constant: k=0.7
- Duration: t=2.0
- Caller-declared units: seconds and mol/L (the software records labels; it does not infer or verify dimensional consistency)

### Execution

1. Create a temporary directory and start `MolecularisPlatform`.
2. Register the kinetics service.
3. Construct `ReactionNetworkDocument`, ingest it with `ingest_kinetics`, and reload it with `load_kinetics`.
4. Assert canonical digest equality after round-trip.
5. Execute the kinetics `simulate` Rulebook at three step sizes: 0.01, 0.005 and 0.001 (each divides the 2.0 duration exactly).
6. For each run, compare final A and B against the analytic first-order solution:
   - A(t) = exp(-k t)
   - B(t) = 1 - exp(-k t)
7. Calculate absolute error for A and B, mass-balance residual `abs(A+B-1)`, step count and runtime measured with a monotonic performance clock.
8. Assert error decreases as the step is refined, and set a conservative final tolerance based on observed execution rather than assuming the existing unit test's 1e-10 tolerance applies to every step size.
9. Emit a JSON report with model, parameters, exact reference values, observed values, errors, mass-balance residual, step counts, timings, artifact identifiers/digests, environment and limitations.
10. Close the platform in a `finally` block.

### Existing test anchor

The repository test uses duration 2.0, step size 0.001 and checks A against `exp(-1.4)` with relative tolerance 1e-10, plus conservation A+B=1. The standalone script will independently calculate both analytic reference concentrations and report absolute errors.

### Error/negative case

Call the simulator with a duration/step-size pair that is not an integer multiple, such as 1.0 and 0.3, and confirm it rejects the request. Record the error. The script should fail if this invalid request is accepted.

## Common output format

Both scripts write one JSON object to stdout and optionally to a user-specified `--output` path. They must not overwrite an existing output unless `--force` is explicitly passed. Include:

- `demo_id`, script version and UTC timestamp;
- repository commit SHA supplied by `--commit` (or `unknown`, never guessed);
- Python version and platform;
- exact input and parameters;
- artifact ID, digest, schema and media type;
- operation results and assertions;
- negative-test result;
- runtime measurements, where applicable;
- limitations and a clear `scientific_validation: false` field.

Do not put timestamps or runtime values inside the deterministic scientific result object; keep run metadata separate so result comparisons remain stable.

## Proposed commands

From repository root:

```bash
python -m pip install -e .
PYTHONPATH=python python scripts/publication/demo_sequence.py --output artifacts/publication-demo/sequence.json
PYTHONPATH=python python scripts/publication/demo_kinetics.py --output artifacts/publication-demo/kinetics.json
```

For a clean development/test environment:

```bash
python -m pip install -e ".[dev]"
PYTHONPATH=python pytest -q tests/test_sequence_service.py tests/test_kinetics_service.py
```

The scripts should create parent output directories only when an output path is requested. A clean checkout should not need network access after dependencies are installed.

## Acceptance criteria before manuscript Results are written

1. Both scripts run from a fresh checkout and return exit code 0.
2. The focused existing tests pass in the same environment.
3. Both JSON reports are retained and their SHA-256 checksums recorded.
4. The kinetics convergence table reports measured values for all three step sizes; no values are filled by hand.
5. The full test suite and CI are rerun on the exact paper commit before release.
6. Results are described as engineering reproducibility and analytic-reference agreement for two narrow synthetic cases only.
7. The paper explicitly says the sequence service still awaits independent scientific review, and the kinetics service still awaits independent solver comparisons and kinetic benchmark/reference concordance.
