"""P7 generalization, cross-domain transfer and research evaluation primitives.

This is a deterministic reasoning substrate, not a trained general intelligence.
Cross-domain transfer requires an explicit structural mapping, invariant, assumptions,
source evidence and falsifiable target tests. It emits hypotheses, never facts.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import defaultdict
from dataclasses import asdict, dataclass
from typing import Any, Callable, Mapping, Sequence

from .knowledge import (
    Dimension, EvidenceClass, EvidenceRecord, EvidenceStatus, KnowledgePackage,
    Quantity, ScientificEquation, ScientificMechanism,
    ScientificConcept, SourcePermission, UnitRegistry,
)
from .platform.store import ArtifactStore
from .reasoning import SymbolicExpression

_MAX_PACKAGES = 128
_MAX_MAPPINGS = 128
_MAX_HYPOTHESES = 256
_MAX_CASES = 1000
_ALLOWED_EVIDENCE = {EvidenceClass.OBSERVED, EvidenceClass.ESTABLISHED,
                     EvidenceClass.DERIVED, EvidenceClass.VALIDATED}
_ALLOWED_PERMISSIONS = {SourcePermission.RESEARCH_ONLY,
                        SourcePermission.REDISTRIBUTION_ALLOWED,
                        SourcePermission.TRAINING_ALLOWED}


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def _text(value: str, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be non-empty text")
    return value.strip()


def _finite(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be numeric")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


@dataclass(frozen=True, slots=True)
class CrossDomainMapping:
    """An explicit, reviewable structural analogy; not an assertion of equivalence."""
    mapping_id: str
    source_domain: str
    target_domain: str
    source_principle_id: str
    source_evidence_ids: tuple[str, ...]
    correspondences: Mapping[str, str]
    invariants: tuple[str, ...]
    target_context: str
    target_assumptions: tuple[str, ...]
    predictions_to_test: tuple[str, ...]
    falsifiers: tuple[str, ...]
    reviewer: str

    def __post_init__(self) -> None:
        for key in ("mapping_id", "source_domain", "target_domain", "source_principle_id",
                    "target_context", "reviewer"):
            _text(getattr(self, key), key)
        if self.source_domain == self.target_domain:
            raise ValueError("cross-domain mapping must connect distinct domains")
        if not 2 <= len(self.correspondences) <= 12:
            raise ValueError("mapping requires 2..12 explicit structural correspondences")
        if any(not isinstance(k, str) or not k.strip() or not isinstance(v, str) or not v.strip()
               for k, v in self.correspondences.items()):
            raise ValueError("correspondences must map non-empty source roles to target roles")
        if len(set(self.correspondences.values())) != len(self.correspondences):
            raise ValueError("target correspondence roles must be unique")
        for name in ("source_evidence_ids", "invariants", "target_assumptions",
                     "predictions_to_test", "falsifiers"):
            values = getattr(self, name)
            if not values or any(not isinstance(v, str) or not v.strip() for v in values):
                raise ValueError(f"{name} must contain explicit non-empty entries")
        if len(self.invariants) > 16 or len(self.predictions_to_test) > 16 or len(self.falsifiers) > 16:
            raise ValueError("mapping exceeds bounded invariant or test count")
        _canonical(dict(self.correspondences))


@dataclass(frozen=True, slots=True)
class ScientificHypothesis:
    hypothesis_id: str
    source_domain: str
    target_domain: str
    source_principle_id: str
    mapping_id: str
    statement: str
    structural_correspondences: Mapping[str, str]
    proposed_invariants: tuple[str, ...]
    assumptions: tuple[str, ...]
    predictions_to_test: tuple[str, ...]
    falsifiers: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    source_package_digests: tuple[str, ...]
    epistemic_status: str = "hypothesized"
    scientific_validation: str = "not_validated"

    @property
    def digest(self) -> str:
        return hashlib.sha256(_canonical(asdict(self))).hexdigest()


@dataclass(frozen=True, slots=True)
class Contradiction:
    evidence_id: str
    contradicting_evidence_id: str
    subject_ids: tuple[str, ...]
    claims: tuple[str, str]
    statuses: tuple[str, str]


@dataclass(frozen=True, slots=True)
class EquationDerivation:
    equation_id: str
    domain: str
    expression: str
    inputs: Mapping[str, Mapping[str, Any]]
    result_value_si: float
    result_dimension: Dimension
    assumptions: tuple[str, ...]
    applicability: str
    source_ids: tuple[str, ...]
    evidence_ids: tuple[str, ...]
    equation_version: str
    epistemic_status: str = "derived"
    independent_validation: str = "not_performed"


@dataclass(frozen=True, slots=True)
class EvaluationCase:
    case_id: str
    domain: str
    split: str
    inputs: Mapping[str, Any]
    expected: Mapping[str, float]
    evidence_refs: tuple[str, ...]
    assumptions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        _text(self.case_id, "case_id")
        _text(self.domain, "domain")
        if self.split not in {"in_domain", "out_of_domain"}:
            raise ValueError("split must be in_domain or out_of_domain")
        if not self.inputs or not self.expected:
            raise ValueError("evaluation inputs and expected outputs are required")
        if not self.evidence_refs or any(not x.strip() for x in self.evidence_refs):
            raise ValueError("evaluation cases require reference evidence")
        _canonical(dict(self.inputs))
        for key, value in self.expected.items():
            _text(key, "expected output name")
            _finite(value, key)


@dataclass(frozen=True, slots=True)
class EvaluationReport:
    schema: str
    case_count: int
    out_of_domain_case_count: int
    passed: bool
    max_absolute_error: float
    mean_absolute_error: float
    root_mean_squared_error: float
    max_absolute_error_threshold: float
    per_domain: Mapping[str, Mapping[str, float]]
    per_split: Mapping[str, Mapping[str, float]]
    cases: tuple[Mapping[str, Any], ...]
    report_digest: str
    scientific_validation: str = "benchmark_result_not_scientific_acceptance"


class P7ScientificReasoningEngine:
    """Deterministic cross-domain hypothesis and equation reasoning over approved SKE evidence."""

    def __init__(self, packages: Sequence[KnowledgePackage]) -> None:
        if not packages or len(packages) > _MAX_PACKAGES:
            raise ValueError(f"P7 requires 1..{_MAX_PACKAGES} knowledge packages")
        self._packages: dict[tuple[str, str], KnowledgePackage] = {}
        self._concepts: dict[str, tuple[KnowledgePackage, ScientificConcept]] = {}
        self._equations: dict[str, tuple[KnowledgePackage, ScientificEquation]] = {}
        self._mechanisms: dict[str, tuple[KnowledgePackage, ScientificMechanism]] = {}
        self._evidence: dict[str, tuple[KnowledgePackage, EvidenceRecord]] = {}
        for package in packages:
            key = (package.package_id, package.version)
            if key in self._packages:
                raise ValueError("duplicate knowledge package version")
            self._packages[key] = package
            for record in package.concepts:
                if record.concept_id in self._concepts:
                    raise ValueError("duplicate concept identifier across packages")
                self._concepts[record.concept_id] = (package, record)
            for record in package.equations:
                if record.equation_id in self._equations:
                    raise ValueError("duplicate equation identifier across packages")
                self._equations[record.equation_id] = (package, record)
            for record in package.mechanisms:
                if record.mechanism_id in self._mechanisms:
                    raise ValueError("duplicate mechanism identifier across packages")
                self._mechanisms[record.mechanism_id] = (package, record)
            for record in package.evidence:
                if record.evidence_id in self._evidence:
                    raise ValueError("duplicate evidence identifier across packages")
                self._evidence[record.evidence_id] = (package, record)

    def _approved_evidence(self, evidence_ids: Sequence[str], *, required_domain: str) -> tuple[str, ...]:
        if not evidence_ids:
            raise ValueError("source evidence is mandatory")
        accepted = []
        for evidence_id in evidence_ids:
            item = self._evidence.get(evidence_id)
            if item is None:
                raise ValueError(f"unknown evidence reference: {evidence_id}")
            package, record = item
            if record.status != EvidenceStatus.ACTIVE or record.evidence_class not in _ALLOWED_EVIDENCE:
                raise ValueError(f"evidence is not active, established evidence: {evidence_id}")
            if record.applicability == "unspecified":
                raise ValueError(f"evidence applicability is unspecified: {evidence_id}")
            if package.domain != required_domain:
                raise ValueError(f"evidence domain does not match source principle: {evidence_id}")
            sources = {source.source_id: source for source in package.sources}
            if not record.source_ids or any(
                source_id not in sources or sources[source_id].permission not in _ALLOWED_PERMISSIONS
                for source_id in record.source_ids
            ):
                raise PermissionError(f"evidence source permission is unknown or prohibited: {evidence_id}")
            accepted.append(evidence_id)
        return tuple(sorted(set(accepted)))

    def generate_hypothesis(self, mapping: CrossDomainMapping) -> ScientificHypothesis:
        if not isinstance(mapping, CrossDomainMapping):
            raise TypeError("mapping must be CrossDomainMapping")
        principle = self._concepts.get(mapping.source_principle_id)
        if principle is None:
            equation = self._equations.get(mapping.source_principle_id)
            mechanism = self._mechanisms.get(mapping.source_principle_id)
            principle = equation or mechanism
        if principle is None:
            raise ValueError("source principle is not present in the knowledge packages")
        package, record = principle
        if package.domain != mapping.source_domain or record.domain != mapping.source_domain:
            raise ValueError("source principle domain does not match mapping")
        if getattr(record, "status", "approved") not in {"approved", "reviewed"}:
            raise ValueError("source principle must be reviewed or approved")
        evidence_ids = self._approved_evidence(mapping.source_evidence_ids,
                                                required_domain=mapping.source_domain)
        referenced = set()
        if isinstance(record, ScientificConcept):
            referenced.update(e.evidence_id for e in package.evidence
                              if set(e.subject_ids) & {record.concept_id})
        elif isinstance(record, ScientificEquation):
            referenced.update(e.evidence_id for e in package.evidence
                              if set(e.source_ids) & set(record.source_ids))
        elif isinstance(record, ScientificMechanism):
            referenced.update(record.evidence_ids)
        if not set(evidence_ids) & referenced:
            raise ValueError("mapping evidence must support the selected source principle")
        statement = (
            f"Hypothesis: the explicitly mapped principle '{mapping.source_principle_id}' "
            f"from {mapping.source_domain} may apply in {mapping.target_domain} "
            f"within the stated target context, if the listed invariants hold."
        )
        return ScientificHypothesis(
            hypothesis_id=f"hypothesis:{mapping.mapping_id}",
            source_domain=mapping.source_domain, target_domain=mapping.target_domain,
            source_principle_id=mapping.source_principle_id, mapping_id=mapping.mapping_id,
            statement=statement, structural_correspondences=dict(mapping.correspondences),
            proposed_invariants=mapping.invariants,
            assumptions=mapping.target_assumptions,
            predictions_to_test=mapping.predictions_to_test,
            falsifiers=mapping.falsifiers, evidence_ids=evidence_ids,
            source_package_digests=(package.content_sha256,),
        )

    def derive_equation(
        self, equation_id: str, values: Mapping[str, Quantity], *,
        expected_dimension: Dimension | None = None,
    ) -> EquationDerivation:
        item = self._equations.get(equation_id)
        if item is None:
            raise KeyError(f"unknown equation: {equation_id}")
        package, equation = item
        if equation.status != "approved":
            raise ValueError("only approved equations can be evaluated by P7")
        source_ids = tuple(equation.source_ids)
        sources = {source.source_id: source for source in package.sources}
        if not source_ids or any(
            source_id not in sources or sources[source_id].permission not in _ALLOWED_PERMISSIONS
            for source_id in source_ids
        ):
            raise PermissionError("equation sources must have explicit permitted research use")
        symbols = {variable.symbol: variable for variable in equation.variables}
        if equation.expression.count("=") != 1:
            raise ValueError("approved equation must declare one output assignment")
        output_symbol, rhs = (part.strip() for part in equation.expression.split("=", 1))
        if output_symbol not in symbols:
            raise ValueError("equation output symbol must be declared")
        input_symbols = set(symbols) - {output_symbol}
        if set(values) != input_symbols:
            raise ValueError("equation inputs must exactly match declared non-output variables")
        for symbol, quantity in values.items():
            if not isinstance(quantity, Quantity):
                raise TypeError(f"{symbol} must be a typed Quantity")
            if quantity.dimension != symbols[symbol].dimension:
                raise ValueError(f"dimension mismatch for equation variable {symbol}")
            if symbols[symbol].unit:
                quantity.to(symbols[symbol].unit)
        expression = SymbolicExpression(rhs)
        if set(expression.variables()) != input_symbols:
            raise ValueError("equation expression variables must match declared inputs")
        dimensions = {name: symbols[name].dimension for name in input_symbols}
        result_dimension = expression.infer_dimension(dimensions)
        if result_dimension != symbols[output_symbol].dimension:
            raise ValueError("equation output dimension is inconsistent with its declared variable")
        if expected_dimension is not None and result_dimension != expected_dimension:
            raise ValueError("derived result dimension does not match requested output dimension")
        numeric = {name: quantity.si_value for name, quantity in values.items()}
        result = expression.evaluate(numeric)
        if not math.isfinite(result):
            raise ValueError("equation result is non-finite")
        evidence_ids = tuple(sorted(
            record.evidence_id for record in package.evidence
            if record.status == EvidenceStatus.ACTIVE
            and record.evidence_class in _ALLOWED_EVIDENCE
            and set(record.source_ids) & set(source_ids)
        ))
        return EquationDerivation(
            equation_id=equation.equation_id, domain=equation.domain,
            expression=equation.expression,
            inputs={name: quantity.to_dict() for name, quantity in values.items()},
            result_value_si=result, result_dimension=result_dimension,
            assumptions=equation.assumptions, applicability=equation.applicability,
            source_ids=source_ids, evidence_ids=evidence_ids,
            equation_version=equation.version,
        )

    def contradictions(self) -> tuple[Contradiction, ...]:
        found: dict[tuple[str, str], Contradiction] = {}
        for evidence_id, (_, record) in self._evidence.items():
            if record.status not in {EvidenceStatus.ACTIVE, EvidenceStatus.DISPUTED}:
                continue
            for other_id in record.contradicts_evidence_ids:
                other_item = self._evidence.get(other_id)
                if other_item is None:
                    continue
                _, other = other_item
                if other.status not in {EvidenceStatus.ACTIVE, EvidenceStatus.DISPUTED}:
                    continue
                key = tuple(sorted((evidence_id, other_id)))
                found[key] = Contradiction(
                    key[0], key[1], tuple(sorted(set(record.subject_ids) | set(other.subject_ids))),
                    (record.claim, other.claim) if key[0] == evidence_id else (other.claim, record.claim),
                    (record.status.value, other.status.value) if key[0] == evidence_id
                    else (other.status.value, record.status.value),
                )
        return tuple(found[key] for key in sorted(found))


def evaluate_generalization(
    cases: Sequence[EvaluationCase],
    predictor: Callable[[str, str, Mapping[str, Any]], Mapping[str, float]],
    *,
    max_absolute_error: float,
) -> EvaluationReport:
    """Evaluate a predictor on separate in-domain and out-of-domain held-out cases."""
    if not isinstance(cases, Sequence) or isinstance(cases, (str, bytes)) or not 1 <= len(cases) <= _MAX_CASES:
        raise ValueError(f"evaluation requires 1..{_MAX_CASES} cases")
    if not callable(predictor):
        raise TypeError("predictor must be callable")
    threshold = _finite(max_absolute_error, "max_absolute_error")
    if threshold < 0:
        raise ValueError("max_absolute_error cannot be negative")
    ids = [case.case_id for case in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("evaluation case IDs must be unique")
    splits = {case.split for case in cases}
    if splits != {"in_domain", "out_of_domain"}:
        raise ValueError("both in-domain and out-of-domain cases are required")
    rows = []
    errors_by_domain: dict[str, list[float]] = defaultdict(list)
    errors_by_split: dict[str, list[float]] = defaultdict(list)
    all_errors = []
    passed = True
    for case in cases:
        predicted = predictor(case.case_id, case.domain, dict(case.inputs))
        if not isinstance(predicted, Mapping) or set(predicted) != set(case.expected):
            raise ValueError(f"predictor output keys do not match reference case {case.case_id}")
        errors = []
        for key, expected in case.expected.items():
            actual = _finite(predicted[key], f"prediction {key}")
            error = abs(actual - expected)
            errors.append(error)
            all_errors.append(error)
            errors_by_domain[case.domain].append(error)
            errors_by_split[case.split].append(error)
        case_max = max(errors)
        case_passed = case_max <= threshold
        passed = passed and case_passed
        rows.append({"case_id": case.case_id, "domain": case.domain, "split": case.split,
                     "max_absolute_error": case_max, "passed": case_passed,
                     "evidence_refs": list(case.evidence_refs)})
    mae = math.fsum(all_errors) / len(all_errors)
    rmse = math.sqrt(math.fsum(error * error for error in all_errors) / len(all_errors))
    max_error = max(all_errors)

    def summarize(groups: Mapping[str, list[float]]) -> dict[str, dict[str, float]]:
        return {name: {"count": float(len(values)),
                       "mean_absolute_error": math.fsum(values) / len(values),
                       "max_absolute_error": max(values)}
                for name, values in sorted(groups.items())}

    body = {
        "schema": "molecularis.p7-generalization-evaluation.v1",
        "case_count": len(cases),
        "out_of_domain_case_count": sum(case.split == "out_of_domain" for case in cases),
        "passed": passed, "max_absolute_error": max_error,
        "mean_absolute_error": mae, "root_mean_squared_error": rmse,
        "max_absolute_error_threshold": threshold,
        "per_domain": summarize(errors_by_domain), "per_split": summarize(errors_by_split),
        "cases": rows,
        "scientific_validation": "benchmark_result_not_scientific_acceptance",
    }
    digest = hashlib.sha256(_canonical(body)).hexdigest()
    return EvaluationReport(report_digest=digest, **body)


def persist_generalization_report(
    report: EvaluationReport, store: ArtifactStore, *,
    parent_artifact_ids: Sequence[str] = (),
) -> Any:
    """Persist immutable evaluation evidence and preserve caller-supplied artifact lineage."""
    body = asdict(report)
    if hashlib.sha256(_canonical({k: v for k, v in body.items() if k != "report_digest"})).hexdigest() != report.report_digest:
        raise ValueError("evaluation report digest mismatch")
    return store.ingest(
        _canonical(body), media_type="application/vnd.molecularis.p7-evaluation+json",
        schema_id="molecularis.p7-generalization-evaluation.v1",
        metadata={"report_digest": report.report_digest, "case_count": report.case_count,
                  "passed": report.passed, "scientific_validation": report.scientific_validation},
        parents=tuple(parent_artifact_ids),
    )


__all__ = [
    "Contradiction", "CrossDomainMapping", "EquationDerivation", "EvaluationCase",
    "EvaluationReport", "P7ScientificReasoningEngine", "ScientificHypothesis",
    "evaluate_generalization", "persist_generalization_report",
]
