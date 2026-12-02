from __future__ import annotations

import pytest

from molecularis.generalization import (
    CrossDomainMapping, EvaluationCase, P7ScientificReasoningEngine,
    evaluate_generalization, persist_generalization_report,
)
from molecularis.knowledge import (
    LENGTH, MASS, TIME, EquationVariable, EvidenceClass, EvidenceRecord,
    EvidenceStatus, KnowledgePackage, ScientificEquation, ScientificSource,
    SourcePermission, UnitRegistry,
)
from molecularis.platform.store import ArtifactStore


def _p7_package():
    source = ScientificSource(
        "source:newton", "textbook", "https://example.org/newton",
        "Classical mechanics", license_id="CC-BY-4.0",
        permission=SourcePermission.RESEARCH_ONLY,
    )
    evidence = EvidenceRecord(
        "evidence:newton", "Net force equals mass times acceleration.",
        EvidenceClass.ESTABLISHED, EvidenceStatus.ACTIVE,
        source_ids=("source:newton",), subject_ids=("law:newton",),
        method="independent textbook derivation",
        applicability="classical inertial frames",
        created_at="2026-01-01T00:00:00+00:00",
    )
    contradiction = EvidenceRecord(
        "evidence:counter", "A counterclaim for conflict-audit testing.",
        EvidenceClass.INFERRED, EvidenceStatus.DISPUTED,
        source_ids=("source:newton",), subject_ids=("law:newton",),
        contradicts_evidence_ids=("evidence:newton",),
        method="counterexample fixture", applicability="test-only",
        created_at="2026-01-02T00:00:00+00:00",
    )
    equation = ScientificEquation(
        "law:newton", "Newton second law", "physics", "F = m * a",
        (
            EquationVariable("F", "Net force", MASS * LENGTH / TIME**2, "N"),
            EquationVariable("m", "Mass", MASS, "kg"),
            EquationVariable("a", "Acceleration", LENGTH / TIME**2, "m/s^2"),
        ),
        assumptions=("inertial reference frame",),
        applicability="classical inertial frames",
        source_ids=("source:newton",), status="approved", kind="law",
    )
    return KnowledgePackage(
        "physics:reference", "1.0.0", "physics",
        equations=(equation,), sources=(source,),
        evidence=(evidence, contradiction),
    )


def test_p7_cross_domain_transfer_emits_falsifiable_hypothesis_not_fact():
    engine = P7ScientificReasoningEngine((_p7_package(),))
    mapping = CrossDomainMapping(
        "mapping:physics-to-chemistry", "physics", "chemistry", "law:newton",
        ("evidence:newton",),
        {"inertial_mass": "effective_reaction_inertia",
         "acceleration": "rate_of_change_of_reaction_coordinate"},
        ("dimensional consistency", "defined target coordinate and boundary conditions"),
        "A proposed coarse-grained reaction-coordinate model.",
        ("The reaction coordinate is differentiable in the chosen regime.",
         "An effective inertia parameter is independently measurable."),
        ("Measure predicted response under a controlled perturbation.",),
        ("Reject if no stable effective parameter exists across the declared regime.",),
        "reviewer:domain-expert",
    )
    hypothesis = engine.generate_hypothesis(mapping)
    assert hypothesis.epistemic_status == "hypothesized"
    assert hypothesis.scientific_validation == "not_validated"
    assert hypothesis.target_domain == "chemistry"
    assert hypothesis.falsifiers
    assert len(hypothesis.digest) == 64


def test_p7_rejects_unknown_or_prohibited_evidence_and_missing_invariants():
    engine = P7ScientificReasoningEngine((_p7_package(),))
    with pytest.raises(ValueError, match="invariants"):
        CrossDomainMapping("bad", "physics", "chemistry", "law:newton",
            ("evidence:newton",), {"a": "x", "b": "y"}, (),
            "target", ("assumption",), ("prediction",), ("falsifier",), "reviewer")
    package = _p7_package()
    # A mapping cannot silently use disputed/inferred evidence as established support.
    bad = CrossDomainMapping("bad-evidence", "physics", "chemistry", "law:newton",
        ("evidence:counter",), {"a": "x", "b": "y"}, ("invariant",),
        "target", ("assumption",), ("prediction",), ("falsifier",), "reviewer")
    with pytest.raises(ValueError, match="not active, established"):
        engine.generate_hypothesis(bad)


def test_p7_equation_derivation_checks_dimensions_and_records_provenance():
    engine = P7ScientificReasoningEngine((_p7_package(),))
    units = UnitRegistry()
    result = engine.derive_equation("law:newton", {
        "m": units.quantity(2, "kg"),
        "a": units.quantity(3, "m/s^2"),
    }, expected_dimension=MASS * LENGTH / TIME**2)
    assert result.result_value_si == pytest.approx(6)
    assert result.result_dimension == MASS * LENGTH / TIME**2
    assert result.source_ids == ("source:newton",)
    assert result.evidence_ids == ("evidence:newton",)
    with pytest.raises(ValueError, match="dimension mismatch"):
        engine.derive_equation("law:newton", {
            "m": units.quantity(2, "s"), "a": units.quantity(3, "m/s^2"),
        })


def test_p7_conflict_audit_preserves_both_claims_without_selecting_winner():
    conflicts = P7ScientificReasoningEngine((_p7_package(),)).contradictions()
    assert len(conflicts) == 1
    assert set(conflicts[0].claims) == {
        "Net force equals mass times acceleration.",
        "A counterclaim for conflict-audit testing.",
    }


def test_p7_out_of_domain_evaluation_and_artifact_lineage(tmp_path):
    cases = (
        EvaluationCase("in-1", "physics", "in_domain", {"x": 2}, {"y": 4},
                       ("reference:physics:1",)),
        EvaluationCase("ood-1", "chemistry", "out_of_domain", {"x": 3}, {"y": 6},
                       ("reference:chemistry:1",)),
    )
    report = evaluate_generalization(
        cases, lambda case_id, domain, inputs: {"y": inputs["x"] * 2},
        max_absolute_error=1e-12,
    )
    assert report.passed
    assert report.out_of_domain_case_count == 1
    assert report.per_split["out_of_domain"]["max_absolute_error"] == 0
    store = ArtifactStore(tmp_path / "p7-store")
    parent = store.ingest(b"approved reference dataset", schema_id="reference.dataset.v1")
    artifact = persist_generalization_report(report, store, parent_artifact_ids=(parent.artifact_id,))
    assert artifact.parents == (parent.artifact_id,)
    assert artifact.metadata["report_digest"] == report.report_digest


def test_p7_evaluation_requires_ood_cases_and_fails_threshold():
    cases = (
        EvaluationCase("in-1", "physics", "in_domain", {"x": 1}, {"y": 2},
                       ("reference:1",)),
    )
    with pytest.raises(ValueError, match="both in-domain"):
        evaluate_generalization(cases, lambda *_: {"y": 2}, max_absolute_error=0)
    mixed = cases + (
        EvaluationCase("ood-1", "chemistry", "out_of_domain", {"x": 2}, {"y": 4},
                       ("reference:2",)),
    )
    report = evaluate_generalization(mixed, lambda *_: {"y": 0}, max_absolute_error=0.1)
    assert not report.passed
    assert report.max_absolute_error == 4
