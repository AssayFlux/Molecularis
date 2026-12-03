"""Independent mathematical and algorithmic reference checks for publication evidence.

These tests use analytic truths and invariants; they are not substitutes for
external biological truth-set validation.
"""
from __future__ import annotations

import math

import pytest

from molecularis.chemistry import tanimoto
from molecularis.molecular_model import Molecule, MolecularAtom, MolecularBond
from molecularis.kinetics import michaelis_menten
from molecularis.genome_qc import summarize_contigs
from molecularis.protein import protein_descriptors
from molecularis.sequence import SequenceRecord
from molecularis.simulation_service import analyze_energy_series
from molecularis.omics import cpm, shannon_diversity
from molecularis.phylo import jukes_cantor_distance, parse_newick, patristic_distance
from molecularis.sequence import kmer_counts, needleman_wunsch, reverse_complement, transcribe
from molecularis.structure import Atom, rmsd


def test_reverse_complement_is_an_involution_and_transcription_is_consistent() -> None:
    sequence = "ACGTTGCAACGT"
    assert reverse_complement(reverse_complement(sequence)) == sequence
    assert transcribe(sequence) == "ACGUUGCAACGU"


def test_kmer_counts_conserve_all_windows_for_canonical_dna() -> None:
    sequence = "ACGTACGT"
    for k in (1, 2, 3, 4):
        assert sum(kmer_counts(sequence, k).values()) == len(sequence) - k + 1


def test_global_alignment_traceback_reconstructs_inputs_and_score() -> None:
    first, second = "ACGT", "AGT"
    result = needleman_wunsch(first, second, match=2, mismatch=-1, gap=-2)
    aligned_first = str(result["aligned_a"])
    aligned_second = str(result["aligned_b"])
    assert aligned_first.replace("-", "") == first
    assert aligned_second.replace("-", "") == second
    calculated = 0
    for left, right in zip(aligned_first, aligned_second):
        if left == "-" or right == "-":
            calculated -= 2
        else:
            calculated += 2 if left == right else -1
    assert result["score"] == calculated == 4


def test_alignment_respects_cell_budget() -> None:
    with pytest.raises(ValueError, match="memory-cell limit"):
        needleman_wunsch("A" * 10, "A" * 10, max_cells=100)


def test_michaelis_menten_matches_analytic_half_maximum_and_boundaries() -> None:
    assert michaelis_menten(0.0, 10.0, 2.0) == 0.0
    assert michaelis_menten(2.0, 10.0, 2.0) == 5.0
    assert michaelis_menten(2_000_000.0, 10.0, 2.0) == pytest.approx(10.0)


def _atom(serial: int, xyz: tuple[float, float, float]) -> Atom:
    return Atom(serial, "CA", "GLY", "A", serial, *xyz, "C")


def test_structure_rmsd_is_invariant_to_rigid_translation_when_superposed() -> None:
    points = ((0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
    reference = [_atom(i + 1, point) for i, point in enumerate(points)]
    translated = [
        _atom(i + 1, (x + 5.0, y - 3.0, z + 7.0))
        for i, (x, y, z) in enumerate(points)
    ]
    assert rmsd(reference, translated, superpose=False) > 1.0
    assert rmsd(reference, translated, superpose=True) < 1e-8


def test_tanimoto_similarity_obeys_set_reference_values_and_symmetry() -> None:
    first = frozenset({"a", "b"})
    second = frozenset({"b", "c"})
    assert tanimoto(first, second) == pytest.approx(1.0 / 3.0)
    assert tanimoto(first, second) == tanimoto(second, first)
    assert tanimoto(first, first) == 1.0
    assert tanimoto(frozenset(), frozenset()) == 1.0


def test_jukes_cantor_distance_matches_closed_form_reference() -> None:
    result = jukes_cantor_distance("A" * 18 + "C" * 2, "A" * 20)
    expected = -0.75 * math.log(1.0 - (4.0 / 3.0) * 0.1)
    assert result["comparable_sites"] == 20
    assert result["differences"] == 2
    assert result["observed_difference_fraction"] == pytest.approx(0.1)
    assert result["distance"] == pytest.approx(expected)


def test_jukes_cantor_rejects_saturated_divergence() -> None:
    with pytest.raises(ValueError, match="saturated"):
        jukes_cantor_distance("A" * 5 + "C" * 15, "C" * 5 + "A" * 15)


def test_newick_patristic_distance_matches_hand_calculated_tree() -> None:
    tree = parse_newick("((A:0.1,B:0.2):0.3,C:0.4);")
    assert patristic_distance(tree, "A", "B") == pytest.approx(0.3)
    assert patristic_distance(tree, "A", "C") == pytest.approx(0.8)


def test_cpm_normalization_sums_to_one_million_per_sample() -> None:
    normalized = cpm([[10.0, 20.0], [30.0, 80.0]])
    for column in range(2):
        assert sum(row[column] for row in normalized) == pytest.approx(1_000_000.0)


def test_cpm_is_invariant_to_positive_library_scale() -> None:
    counts = [[10.0, 20.0], [30.0, 80.0]]
    original = cpm(counts)
    scaled = cpm([[value * 7.0 for value in row] for row in counts])
    for original_row, scaled_row in zip(original, scaled):
        assert scaled_row == pytest.approx(original_row)


def test_shannon_entropy_matches_uniform_distribution_reference() -> None:
    assert shannon_diversity([1.0, 1.0, 1.0, 1.0]) == pytest.approx(math.log(4.0))
    assert shannon_diversity([10.0, 10.0, 10.0, 10.0]) == pytest.approx(math.log(4.0))


def test_protein_molecular_weight_matches_free_termini_residue_mass_reference() -> None:
    # Alanine residue mass (71.0788 Da) plus one water molecule for free termini.
    assert protein_descriptors("A")["molecular_weight_da"] == pytest.approx(89.09318)
    assert protein_descriptors("AA")["molecular_weight_da"] == pytest.approx(160.17108)


def test_genome_contig_qc_matches_hand_calculated_n50_and_gc() -> None:
    records = [
        SequenceRecord("contig-a", "AAAA"),
        SequenceRecord("contig-b", "GGCC"),
        SequenceRecord("contig-c", "NN"),
    ]
    result = summarize_contigs(records)
    assert result["contig_count"] == 3
    assert result["total_bases"] == 10
    assert result["n50"] == 4
    assert result["l50"] == 2
    assert result["gc_fraction"] == pytest.approx(0.5)
    assert result["ambiguous_bases"] == 2


def test_simulation_energy_statistics_match_analytic_reference() -> None:
    result = analyze_energy_series([1.0, 2.0, 3.0])
    assert result["sample_count"] == 3
    assert result["mean"] == pytest.approx(2.0)
    assert result["population_stddev"] == pytest.approx(math.sqrt(2.0 / 3.0))
    assert result["linear_slope_per_sample"] == pytest.approx(1.0)


def test_molecular_graph_water_formula_and_connectivity_reference() -> None:
    water = Molecule(
        "water",
        "Water",
        atoms=(
            MolecularAtom("O", "O"),
            MolecularAtom("H1", "H"),
            MolecularAtom("H2", "H"),
        ),
        bonds=(
            MolecularBond("b1", "O", "H1"),
            MolecularBond("b2", "O", "H2"),
        ),
    )
    assert water.formula == "H2O"
    assert water.atom_count == 3
    assert water.bond_count == 2
    assert water.net_formal_charge == 0
    assert water.connected_components() == (("O", "H1", "H2"),)
    assert water.degree("O") == 2
