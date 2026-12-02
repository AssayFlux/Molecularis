"""P6 domain-specific, digital-only scientific construction adapters.

These builders create typed candidate representations and run bounded structural checks.
They do not establish scientific truth, experimental realizability, biological function or novelty.
"""
from __future__ import annotations
import hashlib
import json
import math
import re
from dataclasses import asdict, dataclass
from typing import Any, Mapping, Sequence
from .chemistry_rdkit import analyze_smiles
from .discovery import DiscoveryPolicy
from .platform.store import Artifact, ArtifactStore
from .reasoning import IndependentVerification
from .kinetics_service import ReactionNetworkDocument, simulate_reaction_network
from .molecular_model import Molecule, MolecularAtom, MolecularBond
from .protein import protein_descriptors
from .sequence import DNA, RNA, PROTEIN, SequenceRecord, reverse_complement, transcribe, validate_sequence

_SCHEMA = "molecularis.domain-candidate.v1"
_SHA = re.compile(r"^[0-9a-f]{64}$")

def _canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")

def _refs(values: Sequence[str]) -> tuple[str, ...]:
    refs = tuple(values)
    if not refs or any(not isinstance(v, str) or not v.strip() for v in refs):
        raise ValueError("construction requires non-empty source/evidence references")
    return refs

@dataclass(frozen=True, slots=True)
class DomainCandidate:
    candidate_id: str
    service: str
    domain: str
    representation: Mapping[str, Any]
    assumptions: tuple[str, ...]
    evidence_refs: tuple[str, ...]
    checks: tuple[str, ...]
    limitations: tuple[str, ...]
    digest: str
    def to_dict(self) -> dict[str, Any]:
        return {"schema": _SCHEMA, **asdict(self)}

def _candidate(candidate_id: str, service: str, domain: str, representation: Mapping[str, Any],
               assumptions: Sequence[str], evidence_refs: Sequence[str], checks: Sequence[str],
               limitations: Sequence[str]) -> DomainCandidate:
    if not isinstance(candidate_id, str) or not candidate_id.strip() or len(candidate_id) > 128:
        raise ValueError("candidate_id must contain 1..128 characters")
    body = {"candidate_id": candidate_id, "service": service, "domain": domain,
            "representation": dict(representation), "assumptions": list(assumptions),
            "evidence_refs": list(_refs(evidence_refs)), "checks": list(checks),
            "limitations": list(limitations)}
    digest = hashlib.sha256(_canonical({"schema": _SCHEMA, **body})).hexdigest()
    return DomainCandidate(candidate_id, service, domain, body["representation"],
                           tuple(assumptions), tuple(body["evidence_refs"]), tuple(checks),
                           tuple(limitations), digest)

def validate_domain_candidate(candidate: DomainCandidate) -> None:
    if not isinstance(candidate, DomainCandidate) or not _SHA.fullmatch(candidate.digest):
        raise ValueError("invalid domain candidate or digest")
    body = candidate.to_dict()
    digest = body.pop("digest")
    if hashlib.sha256(_canonical(body)).hexdigest() != digest:
        raise ValueError("domain candidate digest mismatch")
    if not candidate.evidence_refs or not candidate.checks or not candidate.limitations:
        raise ValueError("candidate must preserve evidence, checks and limitations")

def construct_molecular_graph(candidate_id: str, *, atoms: Sequence[Mapping[str, Any]],
                              bonds: Sequence[Mapping[str, Any]], evidence_refs: Sequence[str],
                              name: str = "constructed molecule") -> DomainCandidate:
    atom_values = tuple(MolecularAtom(**dict(item)) for item in atoms)
    bond_values = tuple(MolecularBond(**dict(item)) for item in bonds)
    molecule = Molecule(candidate_id, name, atom_values, bond_values)
    return _candidate(candidate_id, "A", "molecular_graph",
        {"molecule_id": molecule.molecule_id, "name": molecule.name, "formula": molecule.formula,
         "net_formal_charge": molecule.net_formal_charge,
         "atoms": [asdict(x) for x in molecule.atoms], "bonds": [asdict(x) for x in molecule.bonds]},
        ("Explicit caller-supplied atoms and bonds; no inferred hydrogens",), evidence_refs,
        ("element_symbols_valid", "unique_atom_and_bond_ids", "bond_endpoints_exist",
         "no_duplicate_edges", "coordinate_completeness"),
        ("No complete valence, aromaticity, stereochemistry, protonation, force-field or stability validation",
         "A valid graph is not evidence of a synthesizable molecule"))

def construct_smiles_candidate(candidate_id: str, smiles: str, *,
                               evidence_refs: Sequence[str]) -> DomainCandidate:
    result = analyze_smiles(smiles)
    return _candidate(candidate_id, "D", "chemical_structure",
        {"input_smiles": smiles, "canonical_isomeric_smiles": result["canonical_isomeric_smiles"],
         "rdkit_engine": result["engine"], "rdkit_engine_version": result["engine_version"],
         "rdkit_report": result},
        ("RDKit sanitization and canonicalization of caller-supplied SMILES",), evidence_refs,
        ("rdkit_parse", "rdkit_sanitize", "canonical_smiles_generated"),
        ("RDKit availability/version is environment-dependent and recorded by adapter",
         "Descriptors do not establish synthesis, activity, safety or thermodynamic stability"))

def construct_protein_sequence(candidate_id: str, sequence: str, *,
                               evidence_refs: Sequence[str]) -> DomainCandidate:
    seq = "".join(sequence.split()).upper()
    validate_sequence(seq, PROTEIN - {"*", "B", "X", "Z", "J", "U", "O"})
    descriptors = protein_descriptors(seq)
    return _candidate(candidate_id, "E", "protein_sequence",
        {"sequence": seq, "descriptors": descriptors},
        ("Unmodified linear protein sequence; standard twenty amino acids only",), evidence_refs,
        ("protein_alphabet_valid", "non_empty_sequence", "descriptors_computed"),
        ("No folding, structure, expression, solubility, function or toxicity prediction"))

def construct_nucleic_acid(candidate_id: str, sequence: str, *, molecule_type: str,
                           evidence_refs: Sequence[str]) -> DomainCandidate:
    seq = "".join(sequence.split()).upper()
    if molecule_type == "DNA":
        validate_sequence(seq, DNA)
        derived = {"reverse_complement": reverse_complement(seq), "transcript": transcribe(seq)}
    elif molecule_type == "RNA":
        validate_sequence(seq, RNA)
        derived = {"reverse_complement": None, "transcript": None}
    else:
        raise ValueError("molecule_type must be DNA or RNA")
    if not seq:
        raise ValueError("nucleic-acid sequence must not be empty")
    return _candidate(candidate_id, "G", "nucleic_acid_sequence",
        {"molecule_type": molecule_type, "sequence": seq, "length": len(seq), **derived},
        ("IUPAC ambiguity symbols are accepted by the sequence validator",), evidence_refs,
        ("alphabet_valid", "non_empty_sequence", "derived_sequence_consistent"),
        ("Transcription assumes supplied DNA is the coding/sense strand",
         "No promoter, expression, folding, stability or biological-function model"))


def construct_sequence_record(candidate_id: str, sequence: str, *, alphabet: str,
                              evidence_refs: Sequence[str], description: str = "") -> DomainCandidate:
    """Construct a typed B-service sequence record without inferring its function."""
    seq = "".join(sequence.split()).upper()
    alphabets = {"DNA": DNA, "RNA": RNA, "PROTEIN": PROTEIN - {"*"}}
    if alphabet not in alphabets:
        raise ValueError("alphabet must be DNA, RNA or PROTEIN")
    validate_sequence(seq, alphabets[alphabet])
    if not seq:
        raise ValueError("sequence must not be empty")
    record = SequenceRecord(candidate_id, seq, description)
    return _candidate(candidate_id, "B", "biological_sequence",
        {"identifier": record.identifier, "sequence": record.sequence,
         "description": record.description, "alphabet": alphabet, "length": len(seq)},
        ("Sequence symbols are validated against the caller-declared alphabet",), evidence_refs,
        ("declared_alphabet_valid", "non_empty_sequence", "record_identity_preserved"),
        ("No alignment, gene annotation, translation or functional inference"))

def construct_genome_fragment(candidate_id: str, sequence: str, *,
                              evidence_refs: Sequence[str]) -> DomainCandidate:
    seq = "".join(sequence.split()).upper()
    validate_sequence(seq, DNA)
    if not seq:
        raise ValueError("genome fragment must not be empty")
    return _candidate(candidate_id, "F", "genome_fragment",
        {"sequence": seq, "length": len(seq), "gc_fraction": (seq.count("G") + seq.count("C")) / len(seq)},
        ("Caller-supplied linear DNA fragment; ambiguous IUPAC symbols retained",), evidence_refs,
        ("DNA_alphabet_valid", "non_empty_fragment", "GC_fraction_bounded"),
        ("No reference mapping, variant calling, annotation or pathogenicity interpretation"))

def construct_coordinate_model(candidate_id: str, *, atoms: Sequence[Mapping[str, Any]],
                                bonds: Sequence[Mapping[str, Any]], evidence_refs: Sequence[str],
                                minimum_pair_distance_angstrom: float = 0.5) -> DomainCandidate:
    molecule = Molecule(candidate_id, "coordinate candidate",
                        tuple(MolecularAtom(**dict(item)) for item in atoms),
                        tuple(MolecularBond(**dict(item)) for item in bonds))
    if any(atom.position_angstrom is None for atom in molecule.atoms):
        raise ValueError("every atom must have coordinates")
    if isinstance(minimum_pair_distance_angstrom, bool) or not math.isfinite(minimum_pair_distance_angstrom) or minimum_pair_distance_angstrom <= 0:
        raise ValueError("minimum_pair_distance_angstrom must be positive and finite")
    positions = [atom.position_angstrom for atom in molecule.atoms]
    distances = []
    for i, first in enumerate(positions):
        for second in positions[i + 1:]:
            distance = math.sqrt(sum((a - b) ** 2 for a, b in zip(first, second, strict=True)))
            if distance < minimum_pair_distance_angstrom:
                raise ValueError("coordinate model contains a severe atom overlap")
            distances.append(distance)
    return _candidate(candidate_id, "C", "three_dimensional_structure",
        {"coordinate_unit": "angstrom", "coordinate_system": molecule.coordinate_system,
         "atoms": [asdict(x) for x in molecule.atoms], "bonds": [asdict(x) for x in molecule.bonds],
         "minimum_interatomic_distance_angstrom": min(distances) if distances else None},
        ("Caller-supplied Cartesian coordinates in right-handed Angstrom frame",), evidence_refs,
        ("coordinates_finite", "all_atoms_have_coordinates", "graph_topology_valid", "minimum_distance_screen_passed"),
        ("No force-field energy, stereochemical geometry, bond-angle, chirality or refinement validation",
         "No missing-atom reconstruction or folding"))

def construct_reaction_network(candidate_id: str, network: ReactionNetworkDocument, *,
                               evidence_refs: Sequence[str], duration: float, step_size: float) -> DomainCandidate:
    result = simulate_reaction_network(network, duration=duration, step_size=step_size)
    return _candidate(candidate_id, "I", "reaction_network",
        {"network": network.to_dict(), "network_sha256": network.sha256,
         "simulation": result, "duration": duration, "step_size": step_size},
        ("Mass-action kinetics; caller-defined concentration and time units",
         "Fixed-step RK4 solver and caller-supplied rate constants"), evidence_refs,
        ("reaction_network_contract_valid", "bounded_rk4_simulation_completed", "finite_simulation_output"),
        ("No automatic stiffness handling, thermodynamic consistency or experimental parameter validation",
         "A kinetic trajectory is not a verified reaction mechanism"))

def construct_harmonic_oscillator(candidate_id: str, *, mass_kg: float,
                                  spring_constant_n_m: float, displacement_m: float,
                                  evidence_refs: Sequence[str]) -> DomainCandidate:
    values = (mass_kg, spring_constant_n_m, displacement_m)
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) for x in values):
        raise ValueError("oscillator parameters must be finite real numbers")
    if mass_kg <= 0 or spring_constant_n_m <= 0:
        raise ValueError("mass and spring constant must be positive")
    omega = math.sqrt(spring_constant_n_m / mass_kg)
    return _candidate(candidate_id, "H", "classical_harmonic_oscillator",
        {"mass_kg": mass_kg, "spring_constant_n_m": spring_constant_n_m,
         "initial_displacement_m": displacement_m, "angular_frequency_rad_s": omega,
         "period_s": 2 * math.pi / omega, "potential_energy_j": 0.5 * spring_constant_n_m * displacement_m ** 2},
        ("Ideal one-dimensional undamped linear oscillator", "Small-displacement Hooke-law regime"), evidence_refs,
        ("positive_mass", "positive_spring_constant", "analytic_solution_finite"),
        ("No damping, nonlinear response, thermal noise, quantum effects or apparatus calibration"))

def construct_omics_matrix(candidate_id: str, *, sample_ids: Sequence[str],
                           feature_ids: Sequence[str], values: Sequence[Sequence[float]],
                           evidence_refs: Sequence[str]) -> DomainCandidate:
    samples, features = tuple(sample_ids), tuple(feature_ids)
    if not samples or not features or len(set(samples)) != len(samples) or len(set(features)) != len(features):
        raise ValueError("omics matrix requires unique non-empty sample and feature IDs")
    matrix = tuple(tuple(row) for row in values)
    if len(matrix) != len(samples) or any(len(row) != len(features) for row in matrix):
        raise ValueError("omics matrix dimensions must match sample and feature identifiers")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) for row in matrix for x in row):
        raise ValueError("omics values must be finite numeric values")
    return _candidate(candidate_id, "J", "omics_matrix",
        {"sample_ids": samples, "feature_ids": features, "values": matrix, "shape": [len(samples), len(features)]},
        ("Input values are preserved without implicit normalization or imputation",), evidence_refs,
        ("unique_sample_ids", "unique_feature_ids", "rectangular_matrix", "finite_values"),
        ("No normalization, batch correction, statistical inference or biological interpretation"))

def construct_phylogeny_candidate(candidate_id: str, *, newick: str,
                                  evidence_refs: Sequence[str]) -> DomainCandidate:
    from .phylo import leaf_names, parse_newick
    tree = parse_newick(newick)
    leaves = leaf_names(tree)
    if not leaves or len(set(leaves)) != len(leaves):
        raise ValueError("phylogenetic tree must contain unique named leaves")
    return _candidate(candidate_id, "K", "phylogenetic_tree",
        {"newick": newick, "leaf_names": leaves, "leaf_count": len(leaves)},
        ("Caller-supplied Newick topology and branch lengths",), evidence_refs,
        ("newick_parse_valid", "leaf_names_unique"),
        ("No alignment, model selection, bootstrap support or evolutionary inference"))

def construct_pgx_haplotype(candidate_id: str, *, gene: str, allele_labels: Sequence[str],
                            evidence_refs: Sequence[str]) -> DomainCandidate:
    alleles = tuple(allele_labels)
    if not isinstance(gene, str) or not gene.strip() or not alleles or len(alleles) > 2:
        raise ValueError("PGx candidate requires a gene and one or two allele labels")
    if any(not isinstance(x, str) or not re.fullmatch(r"\*[0-9A-Za-z._-]{1,32}", x) for x in alleles):
        raise ValueError("allele labels must use bounded star-allele notation")
    return _candidate(candidate_id, "L", "pgx_haplotype_representation",
        {"gene": gene, "alleles": alleles},
        ("Allele labels are caller-supplied identifiers, not genotype calls inferred by this builder",),
        evidence_refs, ("gene_label_present", "one_or_two_allele_labels", "allele_syntax_valid"),
        ("No phenotype, metabolizer status, dosing, clinical or treatment recommendation"))

def construct_synthetic_cohort(candidate_id: str, *, members: Sequence[Mapping[str, Any]],
                               evidence_refs: Sequence[str]) -> DomainCandidate:
    if not members or len(members) > 10000:
        raise ValueError("synthetic cohort must contain 1..10000 members")
    ids = [item.get("member_id") for item in members]
    if any(not isinstance(x, str) or not x.strip() for x in ids) or len(set(ids)) != len(ids):
        raise ValueError("cohort member IDs must be unique non-empty strings")
    if any(item.get("synthetic") is not True for item in members):
        raise ValueError("P6 cohort construction accepts explicitly synthetic members only")
    return _candidate(candidate_id, "M", "synthetic_cohort",
        {"members": [dict(item) for item in members], "member_count": len(members)},
        ("All cohort members are explicitly marked synthetic",), evidence_refs,
        ("unique_member_ids", "synthetic_flag_required", "cohort_size_bounded"),
        ("No real participant data, clinical phenotype inference or population generalization"))

def construct_workflow_dag(candidate_id: str, *, nodes: Sequence[Mapping[str, Any]],
                           edges: Sequence[Sequence[str]], evidence_refs: Sequence[str]) -> DomainCandidate:
    node_ids = [item.get("node_id") for item in nodes]
    if not node_ids or len(set(node_ids)) != len(node_ids) or any(not isinstance(x, str) or not x for x in node_ids):
        raise ValueError("workflow requires unique non-empty node IDs")
    known = set(node_ids)
    adjacency = {node: [] for node in node_ids}
    indegree = {node: 0 for node in node_ids}
    normalized_edges = []
    seen_edges = set()
    for edge in edges:
        if len(edge) != 2 or edge[0] not in known or edge[1] not in known or edge[0] == edge[1]:
            raise ValueError("workflow edge must connect two distinct known nodes")
        edge_key = (edge[0], edge[1])
        if edge_key in seen_edges:
            raise ValueError("workflow graph contains a duplicate edge")
        seen_edges.add(edge_key)
        adjacency[edge[0]].append(edge[1])
        indegree[edge[1]] += 1
        normalized_edges.append(edge_key)
    ready = sorted(node for node, degree in indegree.items() if degree == 0)
    visited = []
    while ready:
        node = ready.pop(0)
        visited.append(node)
        for target in sorted(adjacency[node]):
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
                ready.sort()
    if len(visited) != len(node_ids):
        raise ValueError("workflow graph contains a directed cycle")
    return _candidate(candidate_id, "N", "workflow_dag",
        {"nodes": [dict(item) for item in nodes], "edges": normalized_edges, "topological_order": visited},
        ("Workflow nodes are descriptive; no operation is executed during construction",), evidence_refs,
        ("unique_nodes", "known_edge_endpoints", "acyclic_graph", "topological_order_exists"),
        ("No capability authorization, artifact binding, execution or side-effect approval"))

DOMAIN_CONSTRUCTION_CATALOG = {
    "A": "explicit molecular graph construction", "B": "typed DNA/RNA/protein sequence record construction",
    "C": "coordinate-bearing 3-D structural representation", "D": "RDKit-backed SMILES sanitization and canonicalization",
    "E": "protein sequence candidate and descriptors", "F": "genome-fragment candidate",
    "G": "DNA/RNA sequence construction and deterministic transforms", "H": "analytic classical physics model construction",
    "I": "mass-action reaction-network simulation candidate", "J": "finite omics matrix construction",
    "K": "Newick phylogenetic topology construction", "L": "PGx haplotype-label representation only",
    "M": "explicitly synthetic cohort construction", "N": "acyclic workflow DAG construction without execution",
}


@dataclass(frozen=True, slots=True)
class DomainCandidateReview:
    candidate_id: str
    candidate_digest: str
    domain: str
    verifier_id: str
    verifier_method: str
    verification_passed: bool
    verification_check_ids: tuple[str, ...]
    verification_evidence_refs: tuple[str, ...]
    disposition: str
    publication_state: str
    report_digest: str
    artifact_id: str

def review_verify_persist_domain_candidate(
    candidate: DomainCandidate,
    policy: DiscoveryPolicy,
    store: ArtifactStore,
    *,
    proposer_id: str,
    proposer_method: str,
    verifier_id: str,
    verifier_method: str,
    verifier: Any,
    authorization_check: Any,
    review_check: Any,
    parent_artifact_ids: Sequence[str] = (),
) -> DomainCandidateReview:
    """Apply P6 authorization/review gates, independent verification and artifact lineage.

    The callback must be deployed in a separately controlled verifier environment.
    Identity labels in a software process are not proof of institutional separation.
    """
    validate_domain_candidate(candidate)
    policy.validate()
    if policy.domain != candidate.domain:
        raise ValueError("discovery policy domain must match the candidate domain")
    if not callable(authorization_check) or not authorization_check(policy.authorization_ref, candidate.domain):
        raise PermissionError("external authorization did not approve domain candidate review")
    if not callable(review_check) or not review_check(
        policy.human_review_ref, policy.safety_review_ref, candidate.domain
    ):
        raise PermissionError("human and domain-safety review did not approve candidate review")
    if not all(isinstance(value, str) and value.strip() for value in
               (proposer_id, proposer_method, verifier_id, verifier_method)):
        raise ValueError("proposer and verifier identities/methods are required")
    if proposer_id.strip() == verifier_id.strip() or proposer_method.strip() == verifier_method.strip():
        raise ValueError("proposer and verifier identities and methods must be distinct")
    if not callable(verifier):
        raise TypeError("an independent domain verifier callback is required")
    result = verifier(candidate)
    if not isinstance(result, IndependentVerification):
        raise TypeError("verifier must return IndependentVerification")
    if result.verifier_id != verifier_id or result.method != verifier_method:
        raise ValueError("verifier result does not match declared independent verifier")
    if not result.checks or not result.evidence_refs:
        raise ValueError("domain verification requires named checks and evidence references")
    disposition = "passed_independent_checks" if result.passed else "rejected_by_verifier"
    body = {
        "schema": "molecularis.domain-candidate-review.v1",
        "candidate": candidate.to_dict(),
        "verifier_id": result.verifier_id,
        "verifier_method": result.method,
        "verification_passed": result.passed,
        "verification_checks": [asdict(item) for item in result.checks],
        "verification_evidence_refs": list(result.evidence_refs),
        "disposition": disposition,
        "publication_state": "not_published",
    }
    report_digest = hashlib.sha256(_canonical(body)).hexdigest()
    payload = _canonical({**body, "report_digest": report_digest})
    artifact = store.ingest(
        payload,
        media_type="application/vnd.molecularis.domain-candidate-review+json",
        schema_id="molecularis.domain-candidate-review.v1",
        metadata={"candidate_id": candidate.candidate_id, "candidate_digest": candidate.digest,
                  "domain": candidate.domain, "policy_id": policy.policy_id,
                  "disposition": disposition, "publication_state": "not_published",
                  "report_digest": report_digest},
        parents=tuple(parent_artifact_ids),
    )
    return DomainCandidateReview(
        candidate.candidate_id, candidate.digest, candidate.domain, result.verifier_id,
        result.method, result.passed, tuple(item.check_id for item in result.checks),
        tuple(result.evidence_refs), disposition, "not_published", report_digest, artifact.artifact_id,
    )
