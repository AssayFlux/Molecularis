"""Tests for deterministic Agentics intent, capability and evidence contracts."""
import pytest

from molecularis.agentics import (
    ConstructionMode, EvidenceStatement, TaskKind, compose_grounded_report,
    interpret_request, rank_capabilities,
)
from molecularis.platform.contracts import ValidationError


def test_interpret_request_detects_domain_and_construction_mode():
    intent = interpret_request("Design a protein sequence using stability constraints and report candidates")
    assert intent.task_kind is TaskKind.CONSTRUCT
    assert intent.construction_mode is ConstructionMode.EXPLORATION
    assert "protein" in intent.domains
    assert "candidate" in intent.requested_outputs


def test_interpret_request_does_not_invent_missing_domain():
    intent = interpret_request("Calculate the best answer")
    assert intent.domains == ()
    assert intent.needs_clarification


def test_interpret_request_detects_reconstruction():
    intent = interpret_request("Reconstruct a molecular structure from these data")
    assert intent.construction_mode is ConstructionMode.RECONSTRUCTION


def test_interpret_request_bounded_input():
    with pytest.raises(ValidationError):
        interpret_request("x" * 33_000)


def test_rank_capabilities_only_returns_registered_entries():
    intent = interpret_request("Analyze protein sequence motifs")
    catalog = [
        {"id": "protein.motifs", "service": "protein", "operation": "motifs",
         "description": "Analyze protein sequence motifs", "input_schema": "in.v1",
         "output_schema": "out.v1"},
        {"id": "sequence.align", "service": "sequence", "operation": "align",
         "description": "Pairwise sequence alignment", "input_schema": "in.v1",
         "output_schema": "out.v1"},
    ]
    result = rank_capabilities(intent, catalog)
    assert result[0].capability_id == "protein.motifs"
    assert {x.capability_id for x in result} <= {"protein.motifs", "sequence.align"}


def test_rank_capabilities_rejects_duplicate_ids():
    intent = interpret_request("Analyze protein sequence")
    item = {"id": "same", "service": "protein", "operation": "x",
            "description": "protein", "input_schema": "i", "output_schema": "o"}
    with pytest.raises(ValidationError):
        rank_capabilities(intent, [item, item])


def test_grounded_report_copies_only_resolved_artifact_values():
    report = compose_grounded_report(
        [EvidenceStatement("Measured value", "art_1", "/result/value")],
        {"art_1": {"result": {"value": 42.0}}},
    )
    assert report["statements"][0]["value"] == 42.0
    assert report["statements"][0]["evidence"]["artifact_id"] == "art_1"


@pytest.mark.parametrize("pointer", ["/missing", "missing", "/result/9"])
def test_grounded_report_rejects_unresolvable_pointer(pointer):
    with pytest.raises(ValidationError):
        compose_grounded_report(
            [EvidenceStatement("Value", "art_1", pointer)],
            {"art_1": {"result": [1, 2]}},
        )


def test_grounded_report_rejects_missing_artifact():
    with pytest.raises(ValidationError):
        compose_grounded_report([EvidenceStatement("x", "absent", "")], {})
