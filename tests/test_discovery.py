from __future__ import annotations

from dataclasses import replace

import pytest

from molecularis.discovery import (
    DiscoveryPolicy, SearchVariable, explore_numeric_candidates,
    persist_discovery_report, validate_discovery_report,
)
from molecularis.reasoning import (
    ConstructionTask, ConstraintSpec, IndependentVerification, ObjectiveSpec,
    SymbolicExpression, VerificationCheck,
)


def _fixture(*, enabled: bool = True):
    policy = DiscoveryPolicy("digital-test-policy", "toy-domain", "low",
                             enabled=enabled, max_candidates=16,
                             authorization_ref="test-approval-reference",
                             human_review_ref="human-review-1", safety_review_ref="safety-review-1")
    task = ConstructionTask(
        "toy-search", "toy-domain", "exploration", "minimize x squared",
        ("Synthetic numerical fixture; not a physical model",),
        (ConstraintSpec("nonnegative", SymbolicExpression("x"), ">=", 0),),
        max_candidates=16, seed=3,
    )
    variables = (SearchVariable("x", -1, 1, 5),)
    objectives = (ObjectiveSpec("energy_proxy", SymbolicExpression("x**2")),)

    def verifier(candidate):
        return IndependentVerification(
            "independent-test-verifier", "separate fixture rule",
            (VerificationCheck("finite", True, "Candidate coordinate is finite"),),
            ("fixture:independent-check",),
        )
    return policy, task, variables, objectives, verifier


def _run():
    policy, task, variables, objectives, verifier = _fixture()
    return explore_numeric_candidates(
        task, policy, variables, objectives, evidence_refs=("fixture:source",),
        proposer_id="grid-proposer", proposer_method="bounded-grid-v1",
        verifier_id="independent-test-verifier", verifier_method="separate fixture rule",
        verifier=verifier,
        authorization_check=lambda ref, domain: ref == "test-approval-reference" and domain == "toy-domain",
        review_check=lambda human, safety, domain: human == "human-review-1" and safety == "safety-review-1" and domain == "toy-domain",
    )


def test_bounded_exploration_is_deterministic_and_never_publishes() -> None:
    report = _run()
    assert report == _run()
    validate_discovery_report(report)
    assert report.generated_count == 5
    assert report.rejected_count == 2
    assert len(report.evaluations) == 3
    assert report.evaluations[0].objective_values["energy_proxy"] == 0
    assert report.evaluations[0].representation == {"x": 0.0}
    assert report.evaluations[0].source_evidence_refs == ("fixture:source",)
    assert all(item.disposition == "passed_independent_checks" for item in report.evaluations)
    assert report.publication_state == "not_published"


def test_disabled_policy_fails_closed() -> None:
    policy, task, variables, objectives, verifier = _fixture(enabled=False)
    with pytest.raises(ValueError, match="disabled by default"):
        explore_numeric_candidates(
            task, policy, variables, objectives, evidence_refs=("fixture:source",),
            proposer_id="p", proposer_method="grid", verifier_id="v",
            verifier_method="separate", verifier=verifier,
            authorization_check=lambda *_: True, review_check=lambda *_: True,
        )


def test_missing_external_authorization_and_budget_overrun_fail_closed() -> None:
    policy, task, variables, objectives, verifier = _fixture()
    args = dict(evidence_refs=("fixture:source",), proposer_id="p", proposer_method="grid",
                verifier_id="v", verifier_method="separate", verifier=verifier)
    with pytest.raises(PermissionError):
        explore_numeric_candidates(task, policy, variables, objectives, **args,
                                   authorization_check=lambda *_: False, review_check=lambda *_: True)
    too_many = (SearchVariable("x", -1, 1, 5), SearchVariable("y", -1, 1, 5))
    with pytest.raises(ValueError, match="budget"):
        explore_numeric_candidates(task, policy, too_many, objectives, **args,
                                   authorization_check=lambda *_: True, review_check=lambda *_: True)


def test_verifier_identity_mismatch_blocks_report() -> None:
    policy, task, variables, objectives, _ = _fixture()
    def wrong(candidate):
        return IndependentVerification("wrong-verifier", "wrong-method",
                                        (VerificationCheck("x", True, "x"),), ("audit:1",))
    with pytest.raises(ValueError, match="does not match"):
        explore_numeric_candidates(
            task, policy, variables, objectives, evidence_refs=("fixture:source",),
            proposer_id="p", proposer_method="grid", verifier_id="v",
            verifier_method="separate", verifier=wrong,
            authorization_check=lambda *_: True, review_check=lambda *_: True,
        )


def test_candidate_digest_and_report_tampering_are_detected() -> None:
    report = _run()
    tampered = replace(report, report_sha256="0" * 64)
    with pytest.raises(ValueError, match="digest"):
        validate_discovery_report(tampered)
    item = replace(report.evaluations[0], candidate_sha256="bad")
    bad_report = replace(report, evaluations=(item,) + report.evaluations[1:])
    with pytest.raises(ValueError, match="digest"):
        validate_discovery_report(bad_report)


def test_verification_failure_is_recorded_as_rejected_not_publishable() -> None:
    policy, task, variables, objectives, _ = _fixture()
    def fails(candidate):
        return IndependentVerification(
            "independent-test-verifier", "separate fixture rule",
            (VerificationCheck("independent-rule", False, "Rule check failed"),),
            ("fixture:failed-check",),
        )
    report = explore_numeric_candidates(
        task, policy, variables, objectives, evidence_refs=("fixture:source",),
        proposer_id="grid-proposer", proposer_method="bounded-grid-v1",
        verifier_id="independent-test-verifier", verifier_method="separate fixture rule",
        verifier=fails, authorization_check=lambda *_: True, review_check=lambda *_: True,
    )
    assert all(item.disposition == "rejected_by_verifier" for item in report.evaluations)
    assert report.publication_state == "not_published"
    assert report.human_review_ref == "human-review-1"
    assert report.safety_review_ref == "safety-review-1"


def test_persist_report_uses_core_artifact_store_and_preserves_parents(tmp_path) -> None:
    from molecularis.platform.store import ArtifactStore
    parent_store = ArtifactStore(tmp_path / "store")
    source = parent_store.ingest(b"source", schema_id="test.source.v1")
    report = _run()
    artifact = persist_discovery_report(parent_store, report, parent_artifact_ids=(source.artifact_id,))
    stored = parent_store.get(artifact.artifact_id)
    assert stored.schema_id == "molecularis.discovery-report.v1"
    assert stored.parents == (source.artifact_id,)
    assert stored.metadata["publication_state"] == "not_published"
    payload = b"".join(parent_store.read(artifact.artifact_id))
    assert b'"publication_state":"not_published"' in payload


def test_human_and_safety_review_callbacks_are_mandatory() -> None:
    policy, task, variables, objectives, verifier = _fixture()
    with pytest.raises(PermissionError, match="human and domain-safety"):
        explore_numeric_candidates(
            task, policy, variables, objectives, evidence_refs=("fixture:source",),
            proposer_id="p", proposer_method="grid", verifier_id="v",
            verifier_method="separate", verifier=verifier,
            authorization_check=lambda *_: True, review_check=lambda *_: False,
        )
