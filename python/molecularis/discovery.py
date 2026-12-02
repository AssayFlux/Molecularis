"""P6 bounded, digital-only scientific candidate exploration.

This coordinator proposes finite numeric candidates. It never executes generated code,
runs simulations, performs synthesis, invokes wet-lab/clinical actions or publishes
scientific claims. Deployment authorization and verifier isolation remain external gates.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import re
from dataclasses import asdict, dataclass
from typing import Callable, Mapping, Sequence

from .platform.store import Artifact, ArtifactStore
from .reasoning import (
    ConstructionCandidate, ConstructionTask, IndependentVerification,
    ObjectiveSpec, audit_candidate,
)

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_RISK = {"low", "moderate", "high", "critical"}


def _canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


@dataclass(frozen=True, slots=True)
class DiscoveryPolicy:
    policy_id: str
    domain: str
    risk_tier: str
    enabled: bool = False
    digital_only: bool = True
    human_review_required: bool = True
    safety_review_required: bool = True
    max_candidates: int = 32
    max_dimensions: int = 6
    authorization_ref: str = ""
    human_review_ref: str = ""
    safety_review_ref: str = ""

    def validate(self) -> None:
        if not self.policy_id.strip() or not self.domain.strip():
            raise ValueError("discovery policy identity and domain are required")
        if self.risk_tier not in _RISK:
            raise ValueError("risk_tier must be low, moderate, high or critical")
        if self.enabled is not True:
            raise ValueError("discovery is disabled by default; explicit policy enablement is required")
        if self.digital_only is not True:
            raise ValueError("P6 supports digital-only exploration")
        if self.human_review_required is not True or self.safety_review_required is not True:
            raise ValueError("human and domain-safety review cannot be disabled")
        if isinstance(self.max_candidates, bool) or not 1 <= self.max_candidates <= 64:
            raise ValueError("max_candidates must be between 1 and 64")
        if isinstance(self.max_dimensions, bool) or not 1 <= self.max_dimensions <= 6:
            raise ValueError("max_dimensions must be between 1 and 6")
        if not self.authorization_ref.strip():
            raise ValueError("an external authorization reference is required")
        if not self.human_review_ref.strip() or not self.safety_review_ref.strip():
            raise ValueError("separate human and domain-safety review references are required")


@dataclass(frozen=True, slots=True)
class SearchVariable:
    name: str
    lower: float
    upper: float
    points: int = 3

    def validate(self) -> None:
        if not self.name.isidentifier() or self.name.startswith("_"):
            raise ValueError("search variable names must be safe identifiers")
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)
               for v in (self.lower, self.upper)):
            raise ValueError("search bounds must be finite numbers")
        if self.lower >= self.upper:
            raise ValueError("search lower bound must be less than upper bound")
        if isinstance(self.points, bool) or not isinstance(self.points, int) or not 2 <= self.points <= 64:
            raise ValueError("each search dimension needs 2..64 grid points")


@dataclass(frozen=True, slots=True)
class CandidateEvaluation:
    candidate_id: str
    candidate_sha256: str
    representation: Mapping[str, float]
    assumptions: tuple[str, ...]
    source_evidence_refs: tuple[str, ...]
    objective_values: Mapping[str, float]
    hard_constraints_passed: bool
    verifier_id: str
    verifier_method: str
    verification_passed: bool
    verification_checks: tuple[str, ...]
    verification_evidence_refs: tuple[str, ...]
    disposition: str


@dataclass(frozen=True, slots=True)
class DiscoveryReport:
    schema: str
    task_id: str
    policy_id: str
    domain: str
    authorization_ref: str
    human_review_ref: str
    safety_review_ref: str
    generated_count: int
    rejected_count: int
    evaluations: tuple[CandidateEvaluation, ...]
    report_sha256: str
    publication_state: str = "not_published"

    def to_dict(self) -> dict[str, object]:
        return {
            "schema": self.schema, "task_id": self.task_id, "policy_id": self.policy_id,
            "domain": self.domain, "authorization_ref": self.authorization_ref,
            "human_review_ref": self.human_review_ref, "safety_review_ref": self.safety_review_ref,
            "generated_count": self.generated_count,
            "rejected_count": self.rejected_count,
            "evaluations": [asdict(item) for item in self.evaluations],
            "report_sha256": self.report_sha256, "publication_state": self.publication_state,
        }


def explore_numeric_candidates(
    task: ConstructionTask,
    policy: DiscoveryPolicy,
    variables: Sequence[SearchVariable],
    objectives: Sequence[ObjectiveSpec],
    *,
    evidence_refs: Sequence[str],
    proposer_id: str,
    proposer_method: str,
    verifier_id: str,
    verifier_method: str,
    verifier: Callable[[ConstructionCandidate], IndependentVerification],
    authorization_check: Callable[[str, str], bool],
    review_check: Callable[[str, str, str], bool],
) -> DiscoveryReport:
    """Run a bounded grid proposal and independently screen every feasible candidate.

    authorization_check receives (authorization_ref, domain). It must be backed by the
    deployment's real institutional verifier. A successful software callback is not
    itself proof that institutional identity/PKI controls have been accepted.
    """
    policy.validate()
    if policy.domain != task.domain:
        raise ValueError("policy and task domains must match")
    if not callable(authorization_check) or not authorization_check(policy.authorization_ref, task.domain):
        raise PermissionError("external authorization check did not approve this discovery task")
    if not callable(review_check) or not review_check(policy.human_review_ref, policy.safety_review_ref, task.domain):
        raise PermissionError("human and domain-safety review references were not approved")
    if not callable(verifier):
        raise TypeError("an independent verifier callback is required")
    if not proposer_id.strip() or not proposer_method.strip() or not verifier_id.strip() or not verifier_method.strip():
        raise ValueError("proposer and verifier identities/methods are required")
    if proposer_id.strip() == verifier_id.strip() or proposer_method.strip() == verifier_method.strip():
        raise ValueError("proposer and verifier identities and methods must be distinct")
    if not evidence_refs or any(not isinstance(ref, str) or not ref.strip() for ref in evidence_refs):
        raise ValueError("candidate proposals require source/evidence references")
    if not variables or len(variables) > policy.max_dimensions:
        raise ValueError("search must contain 1..policy.max_dimensions dimensions")
    names = [item.name for item in variables]
    if len(set(names)) != len(names):
        raise ValueError("search variable names must be unique")
    for item in variables:
        item.validate()
    if not objectives or len({item.objective_id for item in objectives}) != len(objectives):
        raise ValueError("one or more uniquely identified objectives are required")
    for objective in objectives:
        if not set(objective.expression.variables()).issubset(names):
            raise ValueError("objective references a variable outside the declared search space")
    for constraint in task.constraints:
        if not set(constraint.expression.variables()).issubset(names):
            raise ValueError("constraint references a variable outside the declared search space")
    total = math.prod(item.points for item in variables)
    if total > policy.max_candidates or total > task.max_candidates:
        raise ValueError("Cartesian candidate count exceeds the task or policy budget")

    axes = [tuple(item.lower + (item.upper - item.lower) * i / (item.points - 1)
                  for i in range(item.points)) for item in variables]
    candidates: list[tuple[ConstructionCandidate, dict[str, float]]] = []
    rejected = 0
    for index, point in enumerate(itertools.product(*axes)):
        representation = {name: float(value) for name, value in zip(names, point, strict=True)}
        candidate = ConstructionCandidate(
            candidate_id=f"{task.task_id}-candidate-{index + 1:03d}",
            domain=task.domain, representation=representation,
            assumptions=task.assumptions + ("Generated by bounded deterministic numeric grid search",),
            evidence_refs=tuple(evidence_refs),
        )
        feasibility = audit_candidate(task, candidate)
        if not feasibility.feasible:
            rejected += 1
            continue
        objective_values = {objective.objective_id: objective.expression.evaluate(representation)
                            for objective in objectives}
        candidates.append((candidate, objective_values))

    # Deterministic lexicographic objective order; no hidden normalization or learned ranking.
    def rank(item: tuple[ConstructionCandidate, dict[str, float]]) -> tuple[float, ...]:
        _, values = item
        return tuple(values[obj.objective_id] * (1 if obj.direction == "minimize" else -1)
                     for obj in objectives)
    candidates.sort(key=rank)
    evaluations: list[CandidateEvaluation] = []
    for candidate, values in candidates:
        result = verifier(candidate)
        if not isinstance(result, IndependentVerification):
            raise TypeError("verifier must return IndependentVerification")
        if result.verifier_id != verifier_id or result.method != verifier_method:
            raise ValueError("verifier result does not match the declared independent verifier")
        evaluations.append(CandidateEvaluation(
            candidate_id=candidate.candidate_id, candidate_sha256=candidate.digest,
            representation=dict(candidate.representation), assumptions=candidate.assumptions,
            source_evidence_refs=candidate.evidence_refs,
            objective_values=values, hard_constraints_passed=True,
            verifier_id=result.verifier_id, verifier_method=result.method,
            verification_passed=result.passed,
            verification_checks=tuple(check.check_id for check in result.checks),
            verification_evidence_refs=result.evidence_refs,
            disposition="passed_independent_checks" if result.passed else "rejected_by_verifier",
        ))
    body = {
        "schema": "molecularis.discovery-report.v1", "task_id": task.task_id,
        "policy_id": policy.policy_id, "domain": task.domain,
        "authorization_ref": policy.authorization_ref,
        "human_review_ref": policy.human_review_ref, "safety_review_ref": policy.safety_review_ref,
        "generated_count": len(evaluations) + rejected, "rejected_count": rejected,
        "evaluations": [asdict(item) for item in evaluations],
        "publication_state": "not_published",
    }
    digest = hashlib.sha256(_canonical(body)).hexdigest()
    return DiscoveryReport(body["schema"], task.task_id, policy.policy_id, task.domain,
                           policy.authorization_ref, policy.human_review_ref, policy.safety_review_ref,
                           len(evaluations) + rejected, rejected, tuple(evaluations), digest)


def validate_discovery_report(report: DiscoveryReport) -> None:
    if report.schema != "molecularis.discovery-report.v1":
        raise ValueError("unsupported discovery report schema")
    if report.publication_state != "not_published":
        raise ValueError("P6 discovery reports cannot publish scientific candidates")
    if report.generated_count != report.rejected_count + len(report.evaluations):
        raise ValueError("discovery report counts are inconsistent")
    if not all(isinstance(value, str) and value.strip() for value in
               (report.task_id, report.policy_id, report.domain, report.authorization_ref,
                report.human_review_ref, report.safety_review_ref)):
        raise ValueError("discovery report is missing policy or review provenance")
    body = {
        "schema": report.schema, "task_id": report.task_id, "policy_id": report.policy_id,
        "domain": report.domain, "authorization_ref": report.authorization_ref,
        "human_review_ref": report.human_review_ref, "safety_review_ref": report.safety_review_ref,
        "generated_count": report.generated_count,
        "rejected_count": report.rejected_count,
        "evaluations": [asdict(item) for item in report.evaluations],
        "publication_state": report.publication_state,
    }
    if hashlib.sha256(_canonical(body)).hexdigest() != report.report_sha256:
        raise ValueError("discovery report digest is invalid")
    for item in report.evaluations:
        candidate = ConstructionCandidate(
            candidate_id=item.candidate_id, domain=report.domain,
            representation=item.representation, assumptions=item.assumptions,
            evidence_refs=item.source_evidence_refs,
        )
        if not _SHA256.fullmatch(item.candidate_sha256) or candidate.digest != item.candidate_sha256:
            raise ValueError("candidate digest is invalid")
        if not item.verifier_id.strip() or not item.verifier_method.strip() or not item.verification_evidence_refs:
            raise ValueError("independent verifier identity and evidence are required")
        if item.disposition not in {"passed_independent_checks", "rejected_by_verifier"}:
            raise ValueError("unknown candidate disposition")
        if (item.disposition == "passed_independent_checks") != item.verification_passed:
            raise ValueError("candidate disposition must match independent verification outcome")
        if any(not math.isfinite(value) for value in item.objective_values.values()):
            raise ValueError("objective values must be finite")


def persist_discovery_report(
    store: ArtifactStore, report: DiscoveryReport, *, parent_artifact_ids: Sequence[str] = (),
) -> Artifact:
    """Persist a validated discovery report in the existing Core ArtifactStore."""
    validate_discovery_report(report)
    payload = _canonical(report.to_dict())
    return store.ingest(
        payload, media_type="application/vnd.molecularis.discovery-report+json",
        schema_id="molecularis.discovery-report.v1",
        metadata={"task_id": report.task_id, "policy_id": report.policy_id,
                  "domain": report.domain, "authorization_ref": report.authorization_ref,
                  "human_review_ref": report.human_review_ref,
                  "safety_review_ref": report.safety_review_ref,
                  "report_sha256": report.report_sha256,
                  "publication_state": report.publication_state},
        parents=tuple(parent_artifact_ids),
    )
