"""P5 governed scientific learning contracts and deterministic evaluation.

This module provides governed reference training and evaluation; it does not fetch datasets,
approve sources, or authorize clinical/restricted-data use.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import re
from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any, Mapping, Sequence
from urllib.parse import urlparse

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _canonical(value: Any) -> bytes:
    try:
        return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                          allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise ValueError("value must be finite, JSON-serializable data") from error


def _https(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def _aware(value: str) -> bool:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() is not None


@dataclass(frozen=True)
class PermissionReview:
    """Explicit per-dataset permissions; unknown permission is never implied."""

    research_use: bool
    training_use: bool
    redistribution: bool
    patient_data: bool
    reviewer: str
    reviewed_at: str
    evidence_url: str
    approved_scope: str

    def validate(self) -> None:
        if any(type(value) is not bool for value in
               (self.research_use, self.training_use, self.redistribution, self.patient_data)):
            raise ValueError("permission flags must be explicit booleans")
        if self.patient_data:
            raise ValueError("patient data is outside the P5 public/synthetic intake boundary")
        if not self.research_use or not self.training_use:
            raise ValueError("dataset is not explicitly approved for research and model training")
        if not all(isinstance(value, str) and value.strip() for value in
                   (self.reviewer, self.reviewed_at, self.evidence_url, self.approved_scope)):
            raise ValueError("permission review requires reviewer, date, evidence and scope")
        if not _aware(self.reviewed_at) or not _https(self.evidence_url):
            raise ValueError("permission review date or HTTPS evidence URL is invalid")


@dataclass(frozen=True)
class DatasetManifest:
    dataset_id: str
    title: str
    source_url: str
    accession_or_version: str
    license_id: str
    content_sha256: str
    sample_count: int
    schema_id: str
    permission: PermissionReview

    def validate(self) -> None:
        if not _SLUG.fullmatch(self.dataset_id):
            raise ValueError("dataset_id must be lowercase kebab-case")
        if not all(isinstance(value, str) and value.strip() for value in
                   (self.title, self.accession_or_version, self.license_id, self.schema_id)):
            raise ValueError("dataset identity, license and schema fields are required")
        if not _https(self.source_url):
            raise ValueError("dataset source_url must use HTTPS")
        if not _SHA256.fullmatch(self.content_sha256):
            raise ValueError("content_sha256 must be a lowercase SHA-256 digest")
        if isinstance(self.sample_count, bool) or not isinstance(self.sample_count, int) or self.sample_count < 1:
            raise ValueError("sample_count must be a positive integer")
        self.permission.validate()


@dataclass(frozen=True)
class DatasetSnapshot:
    manifest: DatasetManifest
    content_sha256: str
    snapshot_sha256: str
    created_at: str

    @classmethod
    def create(cls, manifest: DatasetManifest, payload: bytes, *, created_at: str) -> "DatasetSnapshot":
        manifest.validate()
        if not isinstance(payload, bytes) or not payload:
            raise ValueError("dataset payload must be non-empty bytes")
        if not _aware(created_at):
            raise ValueError("created_at must be timezone-aware ISO-8601")
        content_digest = hashlib.sha256(payload).hexdigest()
        if content_digest != manifest.content_sha256:
            raise ValueError("payload digest does not match reviewed dataset manifest")
        body = {"manifest": asdict(manifest), "content_sha256": content_digest,
                "created_at": created_at}
        snapshot_digest = hashlib.sha256(_canonical(body)).hexdigest()
        return cls(manifest, content_digest, snapshot_digest, created_at)

    def validate(self) -> None:
        self.manifest.validate()
        if self.content_sha256 != self.manifest.content_sha256 or not _SHA256.fullmatch(self.content_sha256):
            raise ValueError("snapshot content digest does not match its manifest")
        if not _aware(self.created_at):
            raise ValueError("snapshot creation time must be timezone-aware")
        body = {"manifest": asdict(self.manifest), "content_sha256": self.content_sha256,
                "created_at": self.created_at}
        expected = hashlib.sha256(_canonical(body)).hexdigest()
        if self.snapshot_sha256 != expected:
            raise ValueError("snapshot identity digest is invalid")

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        return {"schema": "molecularis.dataset-snapshot.v1",
                "manifest": asdict(self.manifest), "content_sha256": self.content_sha256,
                "snapshot_sha256": self.snapshot_sha256, "created_at": self.created_at}


@dataclass(frozen=True)
class Sample:
    sample_id: str
    group_id: str
    label: str | float | int | None = None


@dataclass(frozen=True)
class DatasetSplit:
    snapshot_sha256: str
    seed: int
    strategy: str
    assignments: Mapping[str, str]
    split_sha256: str

    @classmethod
    def grouped(cls, snapshot: DatasetSnapshot, samples: Sequence[Sample], *,
                seed: int = 42, train_fraction: float = 0.8,
                validation_fraction: float = 0.1) -> "DatasetSplit":
        if not _SHA256.fullmatch(snapshot.snapshot_sha256):
            raise ValueError("invalid dataset snapshot identity")
        if isinstance(seed, bool) or not isinstance(seed, int) or not 0 <= seed <= 2**32 - 1:
            raise ValueError("seed must be an unsigned 32-bit integer")
        if (not math.isfinite(train_fraction) or not math.isfinite(validation_fraction)
                or not 0 < train_fraction < 1 or not 0 < validation_fraction < 1
                or train_fraction + validation_fraction >= 1):
            raise ValueError("split fractions must be positive and sum to less than one")
        if len(samples) < 3 or len(samples) != snapshot.manifest.sample_count:
            raise ValueError("sample count must match snapshot and provide at least three samples")
        ids = [sample.sample_id for sample in samples]
        if any(not isinstance(item, str) or not item.strip() for item in ids) or len(set(ids)) != len(ids):
            raise ValueError("sample IDs must be non-empty and unique")
        groups: dict[str, list[str]] = {}
        for sample in samples:
            if not isinstance(sample.group_id, str) or not sample.group_id.strip():
                raise ValueError("every sample requires a non-empty leakage group")
            groups.setdefault(sample.group_id, []).append(sample.sample_id)
        if len(groups) < 3:
            raise ValueError("at least three independent groups are required")
        group_ids = list(groups)
        random.Random(seed).shuffle(group_ids)
        targets = (train_fraction, validation_fraction, 1 - train_fraction - validation_fraction)
        names = ("train", "validation", "test")
        partitions: list[list[str]] = [[], [], []]
        counts = [0, 0, 0]
        total = len(samples)
        for group in sorted(group_ids, key=lambda key: len(groups[key]), reverse=True):
            # Reserve one independent group for each partition before balancing.
            assigned_groups = sum(bool(part) for part in partitions)
            if assigned_groups < 3:
                destination = assigned_groups
            else:
                destination = max(range(3), key=lambda i: targets[i] * total - counts[i])
            partitions[destination].extend(groups[group])
            counts[destination] += len(groups[group])
        if any(not part for part in partitions):
            raise ValueError("unable to populate all three partitions")
        assignments = {sample_id: names[index] for index, part in enumerate(partitions)
                       for sample_id in part}
        body = {"snapshot_sha256": snapshot.snapshot_sha256, "seed": seed,
                "strategy": "grouped_random_v1", "assignments": assignments}
        digest = hashlib.sha256(_canonical(body)).hexdigest()
        result = cls(snapshot.snapshot_sha256, seed, "grouped_random_v1", assignments, digest)
        result.validate(samples)
        return result

    def validate(self, samples: Sequence[Sample]) -> None:
        if not _SHA256.fullmatch(self.snapshot_sha256) or self.strategy != "grouped_random_v1":
            raise ValueError("split snapshot identity or strategy is invalid")
        if isinstance(self.seed, bool) or not isinstance(self.seed, int) or not 0 <= self.seed <= 2**32 - 1:
            raise ValueError("split seed is invalid")
        if set(self.assignments) != {sample.sample_id for sample in samples}:
            raise ValueError("split must assign every sample exactly once")
        if any(partition not in {"train", "validation", "test"} for partition in self.assignments.values()):
            raise ValueError("split contains an unknown partition")
        body = {"snapshot_sha256": self.snapshot_sha256, "seed": self.seed,
                "strategy": self.strategy, "assignments": dict(self.assignments)}
        if hashlib.sha256(_canonical(body)).hexdigest() != self.split_sha256:
            raise ValueError("split identity digest is invalid")
        group_partitions: dict[str, set[str]] = {}
        for sample in samples:
            group_partitions.setdefault(sample.group_id, set()).add(self.assignments[sample.sample_id])
        if any(len(partitions) != 1 for partitions in group_partitions.values()):
            raise ValueError("leakage group crosses dataset partitions")


@dataclass(frozen=True)
class ExperimentSpec:
    experiment_id: str
    task_type: str
    dataset_snapshot_sha256: str
    split_sha256: str
    seed: int
    code_revision: str
    environment: Mapping[str, str]
    hyperparameters: Mapping[str, Any]

    def validate(self) -> None:
        if not _SLUG.fullmatch(self.experiment_id):
            raise ValueError("experiment_id must be lowercase kebab-case")
        if self.task_type not in {"binary_classification", "multiclass_classification", "regression",
                                  "sequence_prediction", "structure_prediction", "other_research"}:
            raise ValueError("unsupported or undeclared experiment task_type")
        if not _SHA256.fullmatch(self.dataset_snapshot_sha256) or not _SHA256.fullmatch(self.split_sha256):
            raise ValueError("experiment must bind exact dataset snapshot and split digests")
        if isinstance(self.seed, bool) or not isinstance(self.seed, int) or not 0 <= self.seed <= 2**32 - 1:
            raise ValueError("seed must be an unsigned 32-bit integer")
        if not isinstance(self.code_revision, str) or not self.code_revision.strip():
            raise ValueError("code_revision is required")
        if not self.environment or any(not k.strip() or not v.strip() for k, v in self.environment.items()):
            raise ValueError("pinned environment metadata is required")
        _canonical(self.hyperparameters)


def binary_classification_metrics(y_true: Sequence[int], probabilities: Sequence[float], *,
                                  threshold: float = 0.5, calibration_bins: int = 10) -> dict[str, float | int]:
    if len(y_true) == 0 or len(y_true) != len(probabilities):
        raise ValueError("truth and probability arrays must be non-empty and equal length")
    if not 0 < threshold < 1 or isinstance(threshold, bool):
        raise ValueError("threshold must be strictly between zero and one")
    if isinstance(calibration_bins, bool) or not isinstance(calibration_bins, int) or calibration_bins < 2:
        raise ValueError("calibration_bins must be an integer of at least two")
    tp = tn = fp = fn = 0
    brier = 0.0
    bins: list[list[float]] = [[0.0, 0.0, 0.0] for _ in range(calibration_bins)]
    for truth, probability in zip(y_true, probabilities, strict=True):
        if type(truth) is not int or truth not in (0, 1):
            raise ValueError("binary labels must be integer 0 or 1")
        if isinstance(probability, bool) or not isinstance(probability, (int, float)) or not math.isfinite(probability) or not 0 <= probability <= 1:
            raise ValueError("probabilities must be finite and in [0, 1]")
        predicted = probability >= threshold
        if predicted and truth: tp += 1
        elif predicted: fp += 1
        elif truth: fn += 1
        else: tn += 1
        brier += (probability - truth) ** 2
        index = min(calibration_bins - 1, int(probability * calibration_bins))
        bins[index][0] += 1
        bins[index][1] += probability
        bins[index][2] += truth
    n = len(y_true)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    ece = sum((count / n) * abs(conf_sum / count - truth_sum / count)
              for count, conf_sum, truth_sum in bins if count)
    return {"n": n, "tp": tp, "tn": tn, "fp": fp, "fn": fn,
            "accuracy": (tp + tn) / n, "precision": precision, "recall": recall,
            "specificity": tn / (tn + fp) if tn + fp else 0.0,
            "f1": f1, "brier_score": brier / n, "expected_calibration_error": ece}


def regression_metrics(y_true: Sequence[float], y_predicted: Sequence[float]) -> dict[str, float | int]:
    if len(y_true) < 2 or len(y_true) != len(y_predicted):
        raise ValueError("regression arrays must have equal length of at least two")
    pairs: list[tuple[float, float]] = []
    for actual, predicted in zip(y_true, y_predicted, strict=True):
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)
               for v in (actual, predicted)):
            raise ValueError("regression values must be finite numbers")
        pairs.append((float(actual), float(predicted)))
    mean = sum(actual for actual, _ in pairs) / len(pairs)
    sse = sum((actual - predicted) ** 2 for actual, predicted in pairs)
    sst = sum((actual - mean) ** 2 for actual, _ in pairs)
    return {"n": len(pairs), "mae": sum(abs(a - p) for a, p in pairs) / len(pairs),
            "rmse": math.sqrt(sse / len(pairs)), "r2": 1 - sse / sst if sst else 0.0}


@dataclass(frozen=True)
class TrainingRunRecord:
    """Auditable outcome record; execution must be supplied by an approved trainer."""

    experiment: ExperimentSpec
    status: str
    started_at: str
    finished_at: str | None = None
    checkpoint_sha256: str | None = None
    metrics: Mapping[str, float] | None = None
    failure_code: str | None = None

    def validate(self) -> None:
        self.experiment.validate()
        if self.status not in {"planned", "completed", "failed"}:
            raise ValueError("training status must be planned, completed or failed")
        if not _aware(self.started_at) or (self.finished_at is not None and not _aware(self.finished_at)):
            raise ValueError("training timestamps must be timezone-aware")
        if self.status == "completed":
            if self.finished_at is None or self.checkpoint_sha256 is None:
                raise ValueError("completed training requires finish time and checkpoint digest")
            if not _SHA256.fullmatch(self.checkpoint_sha256):
                raise ValueError("checkpoint digest must be SHA-256")
        if self.status == "failed" and not self.failure_code:
            raise ValueError("failed training requires a stable failure code")
        if self.metrics is not None:
            for name, value in self.metrics.items():
                if not name.strip() or isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                    raise ValueError("training metrics must be named finite numbers")


def duplicate_fingerprints(fingerprints: Mapping[str, str]) -> dict[str, list[str]]:
    """Return exact duplicate groups; callers must resolve them before splitting."""
    if any(not sample_id.strip() or not fingerprint.strip()
           for sample_id, fingerprint in fingerprints.items()):
        raise ValueError("sample IDs and fingerprints must be non-empty")
    grouped: dict[str, list[str]] = {}
    for sample_id, fingerprint in fingerprints.items():
        grouped.setdefault(fingerprint, []).append(sample_id)
    return {fingerprint: sorted(ids) for fingerprint, ids in grouped.items() if len(ids) > 1}



@dataclass(frozen=True)
class LogisticBaselineResult:
    """Deterministic, CPU-only binary logistic-regression baseline for tabular fixtures."""

    coefficients: tuple[float, ...]
    intercept: float
    epochs: int
    training_loss: float
    validation_metrics: Mapping[str, float | int]
    test_metrics: Mapping[str, float | int]
    checkpoint_sha256: str


def fit_binary_logistic_baseline(snapshot: DatasetSnapshot, split: DatasetSplit,
                                 samples: Sequence[Sample],
                                 features: Mapping[str, Sequence[float]], *,
                                 learning_rate: float = 0.05, epochs: int = 500,
                                 l2: float = 0.001) -> LogisticBaselineResult:
    """Fit a small deterministic baseline after governance and split validation.

    This deliberately narrow reference trainer is not a general deep-learning runtime.
    The test partition is evaluated only after fitting and is never used for updates.
    """
    snapshot.validate()
    if snapshot.manifest.permission.training_use is not True:
        raise ValueError("training permission is not approved")
    split.validate(samples)
    if split.snapshot_sha256 != snapshot.snapshot_sha256:
        raise ValueError("split belongs to a different dataset snapshot")
    if set(features) != set(split.assignments):
        raise ValueError("feature rows must match split sample IDs exactly")
    if isinstance(epochs, bool) or not isinstance(epochs, int) or not 1 <= epochs <= 10000:
        raise ValueError("epochs must be an integer in [1, 10000]")
    max_samples, max_features = 100_000, 4_096
    max_training_operations = 50_000_000
    if len(samples) > max_samples:
        raise ValueError(f"sample count exceeds the reference trainer limit ({max_samples})")
    if any(isinstance(value, bool) or not isinstance(value, (int, float))
           or not math.isfinite(value) for value in (learning_rate, l2)):
        raise ValueError("learning_rate and l2 must be finite numbers")
    if not 0 < learning_rate <= 1 or not 0 <= l2 <= 10:
        raise ValueError("learning_rate must be in (0, 1] and l2 in [0, 10]")
    dimension: int | None = None
    clean: dict[str, tuple[float, ...]] = {}
    for sample_id, row in features.items():
        if not isinstance(row, Sequence) or isinstance(row, (str, bytes, bytearray)):
            raise ValueError("feature rows must be numeric sequences")
        if any(isinstance(value, bool) or not isinstance(value, (int, float)) for value in row):
            raise ValueError("feature values must be numeric scalars, not booleans")
        values = tuple(float(value) for value in row)
        if not values or any(not math.isfinite(value) or abs(value) > 1e6 for value in values):
            raise ValueError("feature rows must be non-empty, finite and bounded")
        if dimension is None:
            dimension = len(values)
        if len(values) != dimension:
            raise ValueError("feature rows must have a consistent dimension")
        clean[sample_id] = values
    if dimension is None:
        raise ValueError("feature matrix is empty")
    if dimension > max_features:
        raise ValueError(f"feature dimension exceeds the reference trainer limit ({max_features})")
    train_count = sum(part == "train" for part in split.assignments.values())
    estimated_operations = epochs * train_count * dimension
    if estimated_operations > max_training_operations:
        raise ValueError(
            "reference trainer compute budget exceeded "
            f"({estimated_operations} > {max_training_operations} operations)"
        )
    labels: dict[str, int] = {}
    for sample in samples:
        if type(sample.label) is not int or sample.label not in (0, 1):
            raise ValueError("logistic baseline requires binary integer labels")
        labels[sample.sample_id] = sample.label
    train_ids = [key for key, part in split.assignments.items() if part == "train"]
    validation_ids = [key for key, part in split.assignments.items() if part == "validation"]
    test_ids = [key for key, part in split.assignments.items() if part == "test"]
    if not train_ids or not validation_ids or not test_ids:
        raise ValueError("train, validation and test partitions are all required")
    if len({labels[key] for key in train_ids}) != 2:
        raise ValueError("training partition must contain both binary classes")

    weights = [0.0] * dimension
    bias = 0.0

    def probability(row: Sequence[float]) -> float:
        score = bias + sum(weight * value for weight, value in zip(weights, row, strict=True))
        if score >= 0:
            return 1.0 / (1.0 + math.exp(-min(score, 700.0)))
        exp_score = math.exp(max(score, -700.0))
        return exp_score / (1.0 + exp_score)

    loss = 0.0
    for _ in range(epochs):
        gradients = [0.0] * dimension
        bias_gradient = 0.0
        loss = 0.0
        for sample_id in train_ids:
            target = labels[sample_id]
            predicted = probability(clean[sample_id])
            clipped = min(max(predicted, 1e-12), 1 - 1e-12)
            loss -= target * math.log(clipped) + (1 - target) * math.log(1 - clipped)
            error = predicted - target
            bias_gradient += error
            for index, value in enumerate(clean[sample_id]):
                gradients[index] += error * value
        count = len(train_ids)
        for index in range(dimension):
            gradients[index] = gradients[index] / count + l2 * weights[index]
            weights[index] -= learning_rate * gradients[index]
        bias -= learning_rate * bias_gradient / count
        loss = loss / count + 0.5 * l2 * sum(weight * weight for weight in weights)
    validation = binary_classification_metrics(
        [labels[key] for key in validation_ids],
        [probability(clean[key]) for key in validation_ids])
    test = binary_classification_metrics(
        [labels[key] for key in test_ids],
        [probability(clean[key]) for key in test_ids])
    checkpoint = {"algorithm": "molecularis_logistic_regression_baseline_v1",
                  "coefficients": weights, "intercept": bias, "epochs": epochs,
                  "learning_rate": learning_rate, "l2": l2,
                  "snapshot_sha256": snapshot.snapshot_sha256, "split_sha256": split.split_sha256}
    digest = hashlib.sha256(_canonical(checkpoint)).hexdigest()
    return LogisticBaselineResult(tuple(weights), bias, epochs, loss, validation, test, digest)


def model_card(*, model_id: str, version: str, task_type: str, intended_use: str,
               limitations: Sequence[str], dataset_snapshot_sha256: str,
               experiment_id: str, evaluation_ids: Sequence[str],
               checkpoint_sha256: str | None = None) -> dict[str, Any]:
    if not _SLUG.fullmatch(model_id) or not version.strip() or not intended_use.strip():
        raise ValueError("model identity, version and intended use are required")
    if not _SHA256.fullmatch(dataset_snapshot_sha256):
        raise ValueError("model card must identify an immutable training dataset snapshot")
    if not experiment_id.strip() or not evaluation_ids or not limitations:
        raise ValueError("model card requires experiment, evaluations and explicit limitations")
    if checkpoint_sha256 is not None and not _SHA256.fullmatch(checkpoint_sha256):
        raise ValueError("checkpoint_sha256 must be a lowercase SHA-256 digest")
    return {"schema": "molecularis.model-card.v1", "model_id": model_id, "version": version,
            "task_type": task_type, "intended_use": intended_use,
            "training_dataset_snapshot_sha256": dataset_snapshot_sha256,
            "experiment_id": experiment_id, "evaluation_ids": list(evaluation_ids),
            "checkpoint_sha256": checkpoint_sha256, "limitations": list(limitations),
            "clinical_use": False, "scientific_acceptance": "not_established"}
