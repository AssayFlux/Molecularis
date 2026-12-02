# Agentics Molecularis — Model Training Plan

| Stage | Objective | Exit evidence |
|---|---|---|
| T0 | Hardware/runtime discovery | CPU/GPU/RAM/storage inventory and benchmark |
| T1 | Input representation | Versioned domain encoders and round-trip tests |
| T2 | Dataset governance | License/consent review, hashes and training permission |
| T3 | Self-supervised pretraining | Masked-token baseline, loss curves and held-out evaluation |
| T4 | Scientific task learning | Separate mathematical, chemical, physical, biological and structural tasks |
| T5 | Generalization | Domain-held-out tests, leakage audit, calibration and uncertainty |
| T6 | Model release | Immutable checkpoint, model card, reproducible manifest and rollback |
| T7 | Agentics integration | Model adapter behind planner, registry and approval workflow |

## Initial objectives

- Masked-token prediction over typed scientific token streams.
- Later: contrastive alignment, relation prediction, numerical property prediction and constrained candidate ranking.
- Do not assume a single undifferentiated text objective teaches scientific laws.
- Keep empirical correlations, equations, physical laws and hypotheses in distinct evidence classes.

## Data governance

Reuse P5 permission reviews, dataset manifests/snapshots/splits and experiment contracts. Access is not training permission. Require license compatibility, privacy review, provenance and exact snapshot identity. Group related records before splitting to prevent family, scaffold, subject, temporal or source leakage.

## Evaluation

Evaluate representation quality, mathematical/dimensional consistency, domain tasks against specialist baselines, calibration, uncertainty, out-of-distribution detection, robustness and independent A–N verification. Report dataset versions, split hashes, seeds, code revision, environment, checkpoint digest and limitations. Never hide a weak domain in an aggregate score.

## Operational gate

P0 institutional acceptance and per-dataset training approval are hard prerequisites for actual training. Before then, only architecture work and synthetic software smoke tests are permitted. Real scientific model training is currently blocked.


## T0 execution status

The offline hardware probe is implemented at `python/molecularis/hardware_probe.py`, with automated coverage in `tests/test_hardware_probe.py` and operator instructions in `services/ai/T0_HARDWARE_DISCOVERY.md`. Run it on the intended training host and retain the JSON report. **T0 remains pending** until a real target-machine inventory and benchmark are reviewed; implementing the probe is not the exit evidence. No model training is performed by this probe.
