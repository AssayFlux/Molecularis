# Molecularis publication test protocol

> The complete seven-stage verification plan, acceptance criteria and evidence layout are defined in [SEVEN_STAGE_TEST_STRATEGY.md](SEVEN_STAGE_TEST_STRATEGY.md). This runbook provides the executable commands; a command list is not proof of a passing gate.


## Supported full gate (Linux x86_64, Python 3.11)

Run from a clean checkout of either `CORE` or `publication/software-paper-prep`:

```bash
python -m pip install -e ".[dev,model,sequence,genomics,chemistry]"
export PYTHONPATH="$PWD/python"
python scripts/publication/run_domain_evaluation.py \
  --profile focused --include-reference-checks --require-no-skips \
  --output artifacts/publication-evaluation/domain-evaluation-all-extras.json
python scripts/publication/run_domain_evaluation.py \
  --profile repository --require-no-skips \
  --output artifacts/publication-evaluation/repository-tests-all-extras.json
python -m pytest -q tests/ --cov=molecularis --cov-report=term-missing \
  --cov-report=xml:artifacts/publication-evaluation/coverage.xml \
  --cov-report=json:artifacts/publication-evaluation/coverage.json
python scripts/publication/benchmark_sequence_alignment.py \
  --lengths 64,128,256,512 --repetitions 5
python scripts/publication/benchmark_sequence_alignment.py \
  --fasta validation/fixtures/sequence/synthetic-reference.fasta \
  --dataset-label synthetic-reference-smoke --repetitions 3 \
  --output-dir artifacts/publication-benchmarks/fasta-smoke
```

The strict runner fails if any tests are skipped. The all-optional CI job first
asserts that RDKit, Biopython, Biotite, pysam, Parasail and PyTorch are importable.
The per-extra CI jobs are diagnostic and may legitimately skip tests belonging to
other optional extras; only the combined all-optional job is the zero-skip gate.

## Termux / Android

Run the core suite on the actual target device and preserve the report:

```bash
export PYTHONPATH="$PWD/python"
python scripts/publication/run_domain_evaluation.py --profile focused \
  --output artifacts/publication-evaluation/termux-domain-evaluation.json
python scripts/publication/run_domain_evaluation.py --profile repository \
  --output artifacts/publication-evaluation/termux-repository-tests.json
```

Do not force-install heavy native extras solely to eliminate skips on Android.
Record the device, Android version, CPU architecture, Python version, installed
packages, exact commit and skip reasons. The Linux all-optional result does not
prove every adapter is supported on Android.

## Required paper evidence

Archive, without editing generated values:
- focused A–N and analytic-reference JSON report;
- full repository JSON report;
- coverage XML and JSON;
- benchmark JSON and generated SVGs;
- SBOM and dependency-audit output from CI;
- dataset manifest and fixture hashes for every external biological benchmark.

Use `docs/publication/SCIENTIFIC_VALIDATION_MATRIX.md` to distinguish engineering
evidence, analytic reference checks, biological truth-set validation and resource
measurements. Do not claim biological accuracy for a domain whose truth-set row is
still pending. The included FASTA smoke fixture is synthetic and only verifies the
benchmark input path; it is not a biological validation dataset.
