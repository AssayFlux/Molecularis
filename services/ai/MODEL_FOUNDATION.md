# Agentics Molecularis — Scientific Foundation Model

**Status:** Architecture and gated training foundation implemented; no production weights or scientific training run are claimed.

## Objective

Build a Molecularis-owned, modality-aware scientific representation model. It is not a chatbot wrapper, a renamed pretrained predictor, or a substitute for scientific engines and independent verification.

## Architecture

1. Scientific vocabulary and input adapters map sequence, molecular graph, geometry, equations, measurements and knowledge records into typed token/modality streams. Vocabulary fitting is restricted to the training partition.
2. A shared trainable Transformer encoder combines token, modality and positional embeddings. Optional scalar scientific features are projected into the shared representation.
3. Initial objectives are masked-token prediction and a pooled regression head. Contrastive, relation, graph and generative objectives require explicit task/data contracts and independent evaluation.
4. Existing SKE, mathematical/statistical primitives, A–N engines and construction contracts remain authoritative around the model.
5. Existing P5 dataset snapshots, permission records, splits and experiment contracts are reused. Checkpoints are content-digested and accompanied by a manifest.

## Compute strategy

Hardware is unknown. PyTorch is optional; the backend auto-selects CUDA when available and otherwise CPU. CPU supports small software smoke experiments, not a claim of practical large-scale pretraining. Model size and batch size must be selected after hardware discovery and profiling.

## P0 restrictions

- Training is blocked unless P0 institutional acceptance and dataset-specific training authorization are explicitly true.
- Patient data is rejected by the initial training API.
- No automatic downloads, scraping, remote checkpoints or data egress are implemented.
- Synthetic data may be used for software smoke tests only and does not demonstrate scientific learning.
- No model output is scientific truth; claims require provenance and independent verification.

## Initial API

- ScientificModelConfig validates architecture dimensions.
- ScientificVocabulary provides deterministic train-only vocabulary construction, encoding, decoding and digest.
- create_scientific_model lazily creates a PyTorch Transformer encoder with masked-token and regression heads.
- TrainingAuthorization binds P0 acceptance, dataset training permission, reviewer evidence and the exact P5 dataset snapshot digest; train_masked_model additionally requires a trusted institutional authorization-verifier callback.
- train_masked_model provides bounded epochs, deterministic seeds, gradient clipping, CPU/CUDA selection, finite-loss checks, atomic checkpoint replacement and SHA-256 manifest.

Install the optional backend with pip install -e ".[model]". Core Molecularis has no mandatory deep-learning dependency.

## Not implemented / not claimed

No complete modality-specific tokenizer suite, graph neural network, equivariant geometry network, scientific corpus, production training data, pretrained weights, distributed/GPU optimization, model registry, rollback, calibrated predictive performance, novel discovery or university validation is included.

## Next sequence

1. Discover CPU/GPU/RAM/storage and benchmark a small model.
2. Build domain encoders with provenance-preserving schemas.
3. Curate permitted datasets and leakage-resistant domain splits.
4. Add masking collator, validation loop, checkpoint registry and rollback.
5. Establish independent baselines, calibration, uncertainty and domain-held-out benchmarks.
6. Obtain institutional P0 acceptance before real training.
7. Scale training only when hardware and measured results justify it.


## T0 hardware discovery

The local, standard-library-first probe at `python/molecularis/hardware_probe.py` inventories runtime, CPU, RAM, storage, optional NVIDIA tooling and an already-installed PyTorch/CUDA runtime. Its bounded CPU/storage checks and optional small CUDA smoke benchmark do not train a model, install dependencies or access the network. See `services/ai/T0_HARDWARE_DISCOVERY.md`. Hardware is still considered unknown until the probe is run on the intended machine and its report is reviewed. Model and batch sizing must remain undecided until then.
