# P5 — Governed scientific learning foundation

**Engineering scope:** dataset permission gate, immutable content-addressed snapshots, deterministic leakage-group splits, reproducible experiment contracts, a bounded reference trainer, model cards and baseline evaluation.  
**Scientific status:** not independently validated. P5 does not authorize restricted data, clinical use, automatic source acquisition or unrestricted model training.

## Architecture

The P5 implementation is deliberately additive. It preserves the existing public dataset catalog, Core ArtifactStore, Agentics runtime, A–N services and P0 controls.

### Dataset governance and immutable identity

`python/molecularis/learning.py` defines explicit `PermissionReview` and `DatasetManifest` contracts. A dataset cannot be snapshotted unless:
- Research and model-training permissions are explicitly true.
- Patient data is explicitly false.
- A named reviewer, timezone-aware review timestamp, HTTPS evidence URL and approved scope are present.
- Source identity, accession/version, license ID, schema ID and content SHA-256 are supplied.
- The bytes being snapshotted match the reviewed content digest.

Unknown permissions fail closed. Redistribution is recorded independently and is not inferred from training permission. Snapshot identity hashes the canonical manifest, content digest and creation timestamp. The module does not download external sources or override the existing YAML catalog review process.

### Leakage-aware dataset partitioning

`DatasetSplit.grouped` assigns whole groups to train/validation/test, deterministically using a recorded seed. It rejects duplicate/missing sample IDs, too few independent groups, count mismatches and group overlap. This is a general grouped split, not a substitute for domain-specific split strategies:
- Chemistry: Bemis–Murcko scaffold grouping (existing `scaffold_group_split`).
- Sequence/protein: identity/similarity clustering, with thresholds and clustering tool version recorded.
- Structures: family, homology or structural-cluster grouping.
- Cohorts: subject-level grouping; temporal evaluation where appropriate.
- Other domains: group by the unit of dependence and expected deployment shift.

`duplicate_fingerprints` reports exact duplicate groups for callers to resolve before splitting. Approximate duplicates, homology clustering and contamination against external pretraining corpora remain domain-specific work.

### Reproducible experiments and baseline training

`ExperimentSpec` binds task, exact dataset snapshot digest, exact split digest, seed, code revision, environment and hyperparameters. `TrainingRunRecord` records planned/completed/failed state; completed runs require a checkpoint digest and timestamps.

`fit_binary_logistic_baseline` is a deterministic, bounded, CPU-only reference trainer for binary tabular fixtures. It uses only the train partition for gradient updates, reports validation and held-out test metrics separately, and hashes its complete baseline checkpoint parameters together with the dataset and split identities. It is not a neural network, sequence model, structure predictor or general training framework.

### Evaluation

Binary classification reports confusion counts, accuracy, precision, recall, specificity, F1, Brier score and expected calibration error. Regression reports MAE, RMSE and R². Inputs are finite/range checked; no universal pass threshold is fabricated. Metrics must be interpreted against class balance, baseline prevalence, confidence intervals, domain shift and application-specific costs.

### Model cards

The versioned model-card helper requires a dataset snapshot, experiment, evaluation IDs and explicit limitations. It hard-codes `clinical_use=false` and `scientific_acceptance=not_established`. Checkpoint digest is optional only for a not-yet-trained model card.

## Contracts

- `dataset-snapshot-v1.schema.json`
- `dataset-split-v1.schema.json`
- `learning-experiment-v1.schema.json`
- `model-card-v1.schema.json`

## Running the tests

```bash
python -m pip install -e ".[dev]"
PYTHONPATH=python pytest -q tests/test_learning.py tests/test_public_dataset_catalog.py
python scripts/validate_schemas.py
ruff check --select E9,F python/molecularis/learning.py tests/test_learning.py
```

## Not included / acceptance still required

- No dataset bytes have been acquired or ingested into the repository; the committed public catalog remains metadata-only and its entries remain empty.
- No training run is started automatically and no external model provider is connected.
- The reference trainer covers binary tabular classification only; domain-specific model adapters, GPU/distributed training, checkpoint storage, rollback, model registry persistence and experiment scheduling remain future work.
- No homology/sequence-identity clustering, structural family split or subject/time split engine is claimed by the generic grouped splitter.
- No independent benchmark dataset, statistical confidence interval suite, external contamination audit or university reference comparison is included.
- Dataset permission review is metadata evidence supplied by a reviewer; Molecularis does not provide legal advice or independently verify license claims.
- P0 institutional acceptance remains open. This implementation does not change P0 restrictions on egress, identity, runtime isolation, backups, restricted data or training authorization.
- Software CI success is not scientific acceptance. No clinical, diagnostic, therapeutic, wet-lab or autonomous experimental use is authorized.

## P5 gate

**Engineering foundation: implemented; CI pending.**  
**Scientific/model acceptance: blocked** until independently curated datasets, task-specific leakage controls, reference benchmarks, calibrated uncertainty, external expert review and institutional approvals are complete.
