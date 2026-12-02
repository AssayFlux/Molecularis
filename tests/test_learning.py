from __future__ import annotations

import hashlib

import pytest

from molecularis.learning import (
    DatasetManifest, DatasetSnapshot, ExperimentSpec, PermissionReview, Sample,
    binary_classification_metrics, duplicate_fingerprints, model_card, regression_metrics,
    TrainingRunRecord, fit_binary_logistic_baseline,
)


def _snapshot(count: int = 12) -> DatasetSnapshot:
    payload = b"synthetic-public-fixture-v1"
    permission = PermissionReview(
        research_use=True, training_use=True, redistribution=False, patient_data=False,
        reviewer="Test reviewer", reviewed_at="2026-12-01T00:00:00Z",
        evidence_url="https://example.org/review", approved_scope="Synthetic fixture only",
    )
    manifest = DatasetManifest(
        dataset_id="synthetic-fixture", title="Synthetic fixture",
        source_url="https://example.org/data", accession_or_version="v1",
        license_id="CC0-1.0", content_sha256=hashlib.sha256(payload).hexdigest(),
        sample_count=count, schema_id="urn:molecularis:test:sample:v1", permission=permission,
    )
    return DatasetSnapshot.create(manifest, payload, created_at="2026-12-02T00:00:00Z")


def test_snapshot_is_content_addressed_and_permission_gated() -> None:
    snapshot = _snapshot()
    assert len(snapshot.snapshot_sha256) == 64
    assert snapshot.to_dict()["schema"] == "molecularis.dataset-snapshot.v1"
    denied = PermissionReview(False, False, False, False, "x", "2026-12-01T00:00:00Z",
                              "https://example.org/review", "none")
    manifest = DatasetManifest("denied", "Denied", "https://example.org/data", "v1",
                               "unknown", hashlib.sha256(b"x").hexdigest(), 1, "schema", denied)
    with pytest.raises(ValueError, match="not explicitly approved"):
        DatasetSnapshot.create(manifest, b"x", created_at="2026-12-02T00:00:00Z")


def test_snapshot_rejects_payload_digest_mismatch_and_patient_data() -> None:
    snapshot = _snapshot()
    with pytest.raises(ValueError, match="digest"):
        DatasetSnapshot.create(snapshot.manifest, b"tampered", created_at="2026-12-02T00:00:00Z")
    permission = PermissionReview(True, True, False, True, "x", "2026-12-01T00:00:00Z",
                                  "https://example.org/review", "none")
    with pytest.raises(ValueError, match="patient data"):
        permission.validate()


def test_grouped_split_is_deterministic_and_prevents_group_leakage() -> None:
    snapshot = _snapshot()
    samples = [Sample(f"s{i}", f"group-{i // 2}", i % 2) for i in range(12)]
    from molecularis.learning import DatasetSplit
    first = DatasetSplit.grouped(snapshot, samples, seed=19)
    second = DatasetSplit.grouped(snapshot, samples, seed=19)
    assert first == second
    first.validate(samples)
    assert set(first.assignments.values()) == {"train", "validation", "test"}
    for group in {sample.group_id for sample in samples}:
        assert len({first.assignments[s.sample_id] for s in samples if s.group_id == group}) == 1


def test_grouped_split_rejects_too_few_groups_and_count_mismatch() -> None:
    from molecularis.learning import DatasetSplit
    snapshot = _snapshot()
    with pytest.raises(ValueError, match="three independent groups"):
        DatasetSplit.grouped(snapshot, [Sample(str(i), "same") for i in range(12)])
    with pytest.raises(ValueError, match="sample count"):
        DatasetSplit.grouped(snapshot, [Sample(str(i), f"g{i}") for i in range(3)])


def test_experiment_requires_exact_data_split_and_environment() -> None:
    snapshot = _snapshot()
    spec = ExperimentSpec("baseline-001", "binary_classification", snapshot.snapshot_sha256,
                          "a" * 64, 42, "git:abc123", {"python": "3.11"},
                          {"regularization": 0.1})
    spec.validate()
    with pytest.raises(ValueError, match="environment"):
        ExperimentSpec("baseline-001", "binary_classification", snapshot.snapshot_sha256,
                       "a" * 64, 42, "git:abc123", {}, {}).validate()


def test_binary_metrics_and_calibration_are_bounded() -> None:
    result = binary_classification_metrics([0, 0, 1, 1], [0.1, 0.4, 0.6, 0.9])
    assert result["accuracy"] == 1.0
    assert result["f1"] == 1.0
    assert result["brier_score"] == pytest.approx(0.085)
    assert result["expected_calibration_error"] >= 0
    with pytest.raises(ValueError, match="probabilities"):
        binary_classification_metrics([0], [1.2])


def test_regression_metrics_and_constant_target() -> None:
    result = regression_metrics([1, 2, 3], [1, 2, 4])
    assert result["mae"] == pytest.approx(1 / 3)
    assert result["rmse"] == pytest.approx((1 / 3) ** 0.5)
    assert regression_metrics([2, 2], [1, 3])["r2"] == 0.0


def test_model_card_never_claims_scientific_acceptance() -> None:
    card = model_card(model_id="baseline-model", version="0.1.0",
                      task_type="binary_classification", intended_use="Synthetic research benchmark",
                      limitations=["Not independently validated"], dataset_snapshot_sha256="a" * 64,
                      experiment_id="baseline-001", evaluation_ids=["eval-001"])
    assert card["clinical_use"] is False
    assert card["scientific_acceptance"] == "not_established"

def test_duplicate_detection_and_training_run_completion_require_checkpoint() -> None:
    from molecularis.learning import ExperimentSpec
    snapshot = _snapshot()
    spec = ExperimentSpec("baseline-001", "binary_classification", snapshot.snapshot_sha256,
                          "a" * 64, 7, "git:deadbeef", {"python": "3.11"}, {})
    assert duplicate_fingerprints({"a": "same", "b": "same", "c": "other"}) == {
        "same": ["a", "b"]}
    planned = TrainingRunRecord(spec, "planned", "2026-12-02T00:00:00Z")
    planned.validate()
    invalid = TrainingRunRecord(spec, "completed", "2026-12-02T00:00:00Z",
                                "2026-12-02T00:01:00Z")
    with pytest.raises(ValueError, match="checkpoint digest"):
        invalid.validate()
    completed = TrainingRunRecord(spec, "completed", "2026-12-02T00:00:00Z",
                                  "2026-12-02T00:01:00Z", "b" * 64, {"loss": 0.1})
    completed.validate()

def test_governed_logistic_baseline_trains_and_keeps_test_partition_separate() -> None:
    snapshot = _snapshot()
    samples = [Sample(f"s{i}", f"group-{i // 2}", i % 2) for i in range(12)]
    from molecularis.learning import DatasetSplit
    split = DatasetSplit.grouped(snapshot, samples, seed=42)
    features = {sample.sample_id: (float(sample.label) * 2 - 1,) for sample in samples}
    result = fit_binary_logistic_baseline(snapshot, split, samples, features,
                                          epochs=300, learning_rate=0.1)
    assert len(result.coefficients) == 1
    assert len(result.checkpoint_sha256) == 64
    assert result.validation_metrics["n"] > 0
    assert result.test_metrics["n"] > 0
    assert result.test_metrics["accuracy"] >= 0.5


def test_logistic_baseline_rejects_boolean_features_and_bounds_compute() -> None:
    snapshot = _snapshot()
    samples = [Sample(f"s{i}", f"group-{i // 2}", i % 2) for i in range(12)]
    from molecularis.learning import DatasetSplit
    split = DatasetSplit.grouped(snapshot, samples, seed=42)
    features = {sample.sample_id: (float(sample.label) * 2 - 1,) for sample in samples}
    features["s0"] = (True,)
    with pytest.raises(ValueError, match="not booleans"):
        fit_binary_logistic_baseline(snapshot, split, samples, features)
    features["s0"] = (0.0,)
    with pytest.raises(ValueError, match="compute budget"):
        fit_binary_logistic_baseline(snapshot, split, samples, features, epochs=10000,
                                     learning_rate=0.1)
