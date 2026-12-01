"""Deterministic Agentics request interpretation and evidence-grounded reporting.

This module deliberately does not call an LLM, execute generated code, or infer
scientific truth. It turns a bounded request into inspectable intent metadata,
ranks only registered capabilities, and renders only values found in artifacts.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import json
import re
from typing import Any, Mapping, Sequence

from .platform.contracts import ValidationError

_MAX_REQUEST_CHARS = 32_768
_MAX_CLAIMS = 100
_TOKEN = re.compile(r"[a-z0-9][a-z0-9_+-]*", re.IGNORECASE)

class TaskKind(str, Enum):
    EXPLAIN = "explain"
    ANALYZE = "analyze"
    COMPARE = "compare"
    CONSTRUCT = "construct"
    SIMULATE = "simulate"
    WORKFLOW = "workflow"

class ConstructionMode(str, Enum):
    NONE = "none"
    RECONSTRUCTION = "reconstruction"
    GENERALIZATION = "generalization"
    EXPLORATION = "exploration"

@dataclass(frozen=True, slots=True)
class AgenticsIntent:
    request: str
    task_kind: TaskKind
    domains: tuple[str, ...]
    construction_mode: ConstructionMode
    objective: str
    constraints: tuple[str, ...]
    requested_outputs: tuple[str, ...]
    clarification_questions: tuple[str, ...]
    confidence: str = "heuristic"

    @property
    def needs_clarification(self) -> bool:
        return bool(self.clarification_questions)

@dataclass(frozen=True, slots=True)
class CapabilityMatch:
    capability_id: str
    service: str
    operation: str
    score: int
    description: str
    input_schema: str
    output_schema: str

@dataclass(frozen=True, slots=True)
class EvidenceStatement:
    label: str
    artifact_id: str
    json_pointer: str

_DOMAIN_TERMS = {
    "molecular": ("molecular", "molecule", "smiles", "molblock", "ligand"),
    "sequence": ("sequence", "fasta", "fastq", "alignment", "nucleotide"),
    "structure": ("structure", "pdb", "mmcif", "coordinates", "geometry"),
    "chemistry": ("chemistry", "chemical", "reaction", "compound", "stoichiometry"),
    "protein": ("protein", "amino acid", "fold", "motif", "residue"),
    "genomics": ("genomics", "genome", "variant", "vcf", "bam", "reads"),
    "dna_rna": ("dna", "rna", "transcript", "oligonucleotide", "nucleic"),
    "simulation": ("simulation", "trajectory", "molecular dynamics", "force field"),
    "kinetics": ("kinetics", "rate law", "reaction rate", " michaelis"),
    "omics": ("omics", "expression", "transcriptomics", "proteomics", "matrix"),
    "phylogeny": ("phylogeny", "phylogenetic", "evolution", "tree", "clade"),
    "pharmacogenomics": ("pharmacogenomics", "pharmacogenetic", "star allele", "diplotype"),
    "cohorts": ("cohort", "population", "participants", "clinical group"),
    "workflows": ("workflow", "pipeline", "orchestrate", "dag"),
}
_ACTIONS = (
    (TaskKind.CONSTRUCT, ("construct", "design", "generate", "build", "create")),
    (TaskKind.SIMULATE, ("simulate", "simulation", "dynamics", "model the behavior")),
    (TaskKind.COMPARE, ("compare", "versus", " vs ", "difference between")),
    (TaskKind.ANALYZE, ("analyze", "analyse", "calculate", "measure", "classify", "predict")),
    (TaskKind.WORKFLOW, ("workflow", "pipeline", "run a sequence of")),
)

def interpret_request(request: str) -> AgenticsIntent:
    """Produce a conservative, deterministic intent frame; never invent parameters."""
    if not isinstance(request, str) or not request.strip():
        raise ValidationError("research request must be non-empty text")
    request = request.strip()
    if len(request.encode("utf-8")) > _MAX_REQUEST_CHARS:
        raise ValidationError("research request exceeds 32 KiB")
    text = request.casefold()
    kind = next((k for k, terms in _ACTIONS if any(t in text for t in terms)), TaskKind.EXPLAIN)
    mode = ConstructionMode.NONE
    if kind == TaskKind.CONSTRUCT:
        if any(t in text for t in ("from these data", "reconstruct", "observed structure", "supplied structure")):
            mode = ConstructionMode.RECONSTRUCTION
        elif any(t in text for t in ("generalize", "extrapolate", "scale up")):
            mode = ConstructionMode.GENERALIZATION
        else:
            mode = ConstructionMode.EXPLORATION
    domains = tuple(name for name, terms in _DOMAIN_TERMS.items()
                    if any(term.strip() in text for term in terms))
    constraints = tuple(dict.fromkeys(
        match.group(0).strip() for match in re.finditer(
            r"\b(?:under|within|using|without|subject to|at)\s+[^,;.]{1,100}", request, re.I
        )
    ))
    outputs = tuple(label for token, label in (
        ("report", "report"), ("table", "table"), ("plot", "plot"),
        ("structure", "structure"), ("sequence", "sequence"), ("workflow", "workflow"),
        ("candidate", "candidate"), ("equation", "equation"),
    ) if token in text)
    questions: list[str] = []
    if kind == TaskKind.CONSTRUCT and not any(x in text for x in ("design", "construct", "generate", "build", "create")):
        questions.append("What exact object or representation should be constructed?")
    if not domains:
        questions.append("Which scientific domain or system should this task address?")
    if kind == TaskKind.CONSTRUCT and not any(x in text for x in ("constraint", "criteria", "objective", "optimize", "optimise")):
        questions.append("What constraints or acceptance criteria must the candidate satisfy?")
    return AgenticsIntent(
        request=request, task_kind=kind, domains=domains, construction_mode=mode,
        objective=request, constraints=constraints, requested_outputs=outputs,
        clarification_questions=tuple(questions),
    )

def rank_capabilities(intent: AgenticsIntent, catalog: Sequence[Mapping[str, Any]],
                      *, limit: int = 12) -> tuple[CapabilityMatch, ...]:
    """Rank a subset of the live registry; never synthesize capability IDs."""
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 50:
        raise ValidationError("capability match limit must be in 1..50")
    if not isinstance(catalog, Sequence) or isinstance(catalog, (str, bytes)):
        raise ValidationError("capability catalog must be a sequence")
    request_tokens = set(_TOKEN.findall(intent.request.casefold()))
    domains = set(intent.domains)
    matches: list[CapabilityMatch] = []
    seen: set[str] = set()
    for item in catalog:
        if not isinstance(item, Mapping):
            raise ValidationError("capability catalog entries must be objects")
        required = ("id", "service", "operation", "description", "input_schema", "output_schema")
        if any(not isinstance(item.get(key), str) or not item[key] for key in required):
            raise ValidationError("capability catalog entry is missing required string fields")
        if item["id"] in seen:
            raise ValidationError("capability catalog contains duplicate IDs")
        seen.add(item["id"])
        haystack = " ".join((item["service"], item["operation"], item["description"])).casefold()
        tokens = set(_TOKEN.findall(haystack))
        score = len(request_tokens & tokens) * 2
        if item["service"] in domains:
            score += 8
        if score:
            matches.append(CapabilityMatch(
                capability_id=item["id"], service=item["service"], operation=item["operation"],
                score=score, description=item["description"],
                input_schema=item["input_schema"], output_schema=item["output_schema"],
            ))
    matches.sort(key=lambda x: (-x.score, x.service, x.operation, x.capability_id))
    return tuple(matches[:limit])

def _resolve_pointer(document: Any, pointer: str) -> Any:
    if pointer == "":
        return document
    if not isinstance(pointer, str) or not pointer.startswith("/"):
        raise ValidationError("evidence JSON pointer must be empty or start with '/'")
    current = document
    for raw in pointer[1:].split("/"):
        token = raw.replace("~1", "/").replace("~0", "~")
        if isinstance(current, dict) and token in current:
            current = current[token]
        elif isinstance(current, list) and token.isdigit() and int(token) < len(current):
            current = current[int(token)]
        else:
            raise ValidationError(f"evidence pointer does not resolve: {pointer}")
    return current

def compose_grounded_report(statements: Sequence[EvidenceStatement],
                            artifacts: Mapping[str, Any]) -> dict[str, Any]:
    """Render artifact values only; no free-form scientific claims are generated."""
    if not isinstance(statements, Sequence) or isinstance(statements, (str, bytes)):
        raise ValidationError("evidence statements must be a sequence")
    if len(statements) > _MAX_CLAIMS:
        raise ValidationError("at most 100 evidence statements may be composed")
    rendered = []
    for statement in statements:
        if not isinstance(statement, EvidenceStatement):
            raise ValidationError("all statements must be EvidenceStatement values")
        if not statement.label.strip() or statement.artifact_id not in artifacts:
            raise ValidationError("statement label or artifact reference is invalid")
        value = _resolve_pointer(artifacts[statement.artifact_id], statement.json_pointer)
        try:
            json.dumps(value, ensure_ascii=False, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValidationError("evidence value is not finite JSON data") from exc
        rendered.append({
            "label": statement.label,
            "value": value,
            "evidence": {"artifact_id": statement.artifact_id,
                         "json_pointer": statement.json_pointer},
        })
    return {
        "schema": "molecularis.agentics-grounded-report.v1",
        "statements": rendered,
        "limitations": [
            "Values are copied from the cited artifact fields; this does not prove that a label semantically follows from a value.",
            "Scientific interpretation, applicability and independent verification remain domain responsibilities.",
        ],
    }

__all__ = ["AgenticsIntent", "CapabilityMatch", "ConstructionMode", "EvidenceStatement",
           "TaskKind", "compose_grounded_report", "interpret_request", "rank_capabilities"]
