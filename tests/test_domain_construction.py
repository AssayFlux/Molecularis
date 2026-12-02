from dataclasses import replace
import pytest
from molecularis.domain_construction import (
    DOMAIN_CONSTRUCTION_CATALOG, construct_coordinate_model, construct_genome_fragment,
    construct_harmonic_oscillator, construct_molecular_graph, construct_nucleic_acid,
    construct_omics_matrix, construct_pgx_haplotype, construct_protein_sequence,
    construct_synthetic_cohort, construct_workflow_dag, validate_domain_candidate,
)
REFS = ("fixture:source-1",)

def test_catalog_covers_all_fourteen_services():
    assert tuple(DOMAIN_CONSTRUCTION_CATALOG) == tuple("ABCDEFGHIJKLMN")

def test_molecular_graph_construction_and_digest():
    candidate = construct_molecular_graph("water", atoms=[
        {"atom_id":"O","element":"O"},{"atom_id":"H1","element":"H"},{"atom_id":"H2","element":"H"}],
        bonds=[{"bond_id":"b1","atom_1":"O","atom_2":"H1"},{"bond_id":"b2","atom_1":"O","atom_2":"H2"}],
        evidence_refs=REFS)
    validate_domain_candidate(candidate)
    assert candidate.representation["formula"] == "H2O"
    with pytest.raises(ValueError, match="unknown atom"):
        construct_molecular_graph("bad", atoms=[{"atom_id":"C","element":"C"}],
            bonds=[{"bond_id":"b","atom_1":"C","atom_2":"X"}], evidence_refs=REFS)

def test_protein_nucleic_and_genome_builders_validate_alphabets():
    protein=construct_protein_sequence("pep","ACDE",evidence_refs=REFS)
    dna=construct_nucleic_acid("dna","ATGC",molecule_type="DNA",evidence_refs=REFS)
    genome=construct_genome_fragment("genome","ATGC",evidence_refs=REFS)
    assert protein.representation["descriptors"]["length"] == 4
    assert dna.representation["transcript"] == "AUGC"
    assert genome.representation["gc_fraction"] == 0.5
    with pytest.raises(ValueError): construct_protein_sequence("bad","AC*D",evidence_refs=REFS)

def test_coordinate_builder_rejects_atom_overlap():
    atoms=[{"atom_id":"a","element":"C","position_angstrom":(0.,0.,0.)},
           {"atom_id":"b","element":"C","position_angstrom":(0.1,0.,0.)}]
    with pytest.raises(ValueError,match="overlap"):
        construct_coordinate_model("overlap",atoms=atoms,bonds=[],evidence_refs=REFS)

def test_physics_and_omics_candidates_are_finite_and_typed():
    physics=construct_harmonic_oscillator("osc",mass_kg=1,spring_constant_n_m=4,displacement_m=.5,evidence_refs=REFS)
    omics=construct_omics_matrix("matrix",sample_ids=["s1","s2"],feature_ids=["g1"],values=[[1.],[2.]],evidence_refs=REFS)
    assert physics.representation["period_s"] == pytest.approx(3.141592653589793)
    assert omics.representation["shape"] == [2,1]

def test_pgx_and_synthetic_cohort_reject_unapproved_semantics():
    assert construct_pgx_haplotype("pgx",gene="CYP2D6",allele_labels=["*1","*4"],evidence_refs=REFS).service == "L"
    with pytest.raises(ValueError,match="synthetic"):
        construct_synthetic_cohort("cohort",members=[{"member_id":"x"}],evidence_refs=REFS)
    cohort=construct_synthetic_cohort("cohort",members=[{"member_id":"x","synthetic":True}],evidence_refs=REFS)
    assert cohort.representation["member_count"] == 1

def test_workflow_dag_rejects_cycles():
    nodes=[{"node_id":"a"},{"node_id":"b"}]
    candidate=construct_workflow_dag("dag",nodes=nodes,edges=[("a","b")],evidence_refs=REFS)
    assert candidate.representation["topological_order"] == ["a","b"]
    with pytest.raises(ValueError,match="cycle"):
        construct_workflow_dag("cycle",nodes=nodes,edges=[("a","b"),("b","a")],evidence_refs=REFS)

def test_candidate_tampering_is_detected():
    candidate=construct_harmonic_oscillator("osc",mass_kg=1,spring_constant_n_m=2,displacement_m=1,evidence_refs=REFS)
    with pytest.raises(ValueError,match="digest"): validate_domain_candidate(replace(candidate,digest="0"*64))

def test_sequence_record_phylogeny_and_reaction_network_builders():
    from molecularis.domain_construction import (
        construct_sequence_record, construct_phylogeny_candidate, construct_reaction_network,
    )
    from molecularis.kinetics_service import ReactionNetworkDocument
    sequence = construct_sequence_record("seq", "ATGC", alphabet="DNA", evidence_refs=REFS)
    tree = construct_phylogeny_candidate("tree", newick="(alpha:0.1,beta:0.2);", evidence_refs=REFS)
    network = ReactionNetworkDocument("A-to-B", ("A","B"), (1.0,0.0),
        ({"reactants":{"A":1},"products":{"B":1},"rate_constant":0.7},))
    reaction = construct_reaction_network("kin", network, evidence_refs=REFS, duration=0.2, step_size=0.01)
    assert sequence.service == "B"
    assert tree.representation["leaf_names"] == ["alpha","beta"]
    assert reaction.representation["simulation"]["steps"] == 20

def test_optional_rdkit_builder_fails_explicitly_when_backend_missing():
    from molecularis.domain_construction import construct_smiles_candidate
    from molecularis.chemistry_rdkit import rdkit_backend_info
    if rdkit_backend_info()["available"] == "false":
        with pytest.raises(RuntimeError, match="RDKit backend is unavailable"):
            construct_smiles_candidate("ethanol", "CCO", evidence_refs=REFS)

def test_domain_candidate_policy_independent_verification_and_artifact_lineage(tmp_path):
    from molecularis.discovery import DiscoveryPolicy
    from molecularis.domain_construction import review_verify_persist_domain_candidate
    from molecularis.platform.store import ArtifactStore
    from molecularis.reasoning import IndependentVerification, VerificationCheck
    candidate = construct_harmonic_oscillator("osc", mass_kg=1, spring_constant_n_m=4,
        displacement_m=0.5, evidence_refs=REFS)
    policy = DiscoveryPolicy("physics-review", "classical_harmonic_oscillator", "low",
        enabled=True, authorization_ref="auth", human_review_ref="human", safety_review_ref="safety")
    store = ArtifactStore(tmp_path / "store")
    parent = store.ingest(b"approved input", schema_id="fixture.input.v1")
    def verifier(value):
        return IndependentVerification("independent-physics", "closed-form-recalculation",
            (VerificationCheck("frequency-finite", True, "Analytical frequency is finite"),),
            ("fixture:independent-reference",))
    review = review_verify_persist_domain_candidate(candidate, policy, store,
        proposer_id="candidate-builder", proposer_method="analytic-constructor",
        verifier_id="independent-physics", verifier_method="closed-form-recalculation",
        verifier=verifier, authorization_check=lambda ref, domain: ref == "auth",
        review_check=lambda human, safety, domain: human == "human" and safety == "safety",
        parent_artifact_ids=(parent.artifact_id,))
    artifact = store.get(review.artifact_id)
    assert review.disposition == "passed_independent_checks"
    assert review.publication_state == "not_published"
    assert artifact.parents == (parent.artifact_id,)
    assert artifact.schema_id == "molecularis.domain-candidate-review.v1"

def test_domain_candidate_review_rejects_missing_authorization(tmp_path):
    from molecularis.discovery import DiscoveryPolicy
    from molecularis.domain_construction import review_verify_persist_domain_candidate
    from molecularis.platform.store import ArtifactStore
    candidate = construct_harmonic_oscillator("osc", mass_kg=1, spring_constant_n_m=4,
        displacement_m=0.5, evidence_refs=REFS)
    policy = DiscoveryPolicy("physics-review", "classical_harmonic_oscillator", "low",
        enabled=True, authorization_ref="auth", human_review_ref="human", safety_review_ref="safety")
    with pytest.raises(PermissionError, match="authorization"):
        review_verify_persist_domain_candidate(candidate, policy, ArtifactStore(tmp_path / "store"),
            proposer_id="builder", proposer_method="constructor", verifier_id="reviewer",
            verifier_method="independent-method", verifier=lambda _: None,
            authorization_check=lambda *_: False, review_check=lambda *_: True)
