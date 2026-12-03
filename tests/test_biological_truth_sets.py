"""Independent reference comparisons and pinned biological sequence fixtures."""
from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from molecularis.protein import protein_descriptors
from molecularis.sequence import parse_fasta


ROOT = Path(__file__).resolve().parents[1]
FASTA = ROOT / "validation/fixtures/protein/pdb-seqres-reference.fasta"


def test_pdb_seqres_protein_sequences_match_independent_biopython_mass():
    pytest.importorskip("Bio")
    from Bio.SeqUtils.ProtParam import ProteinAnalysis

    records = {
        record.identifier.split("|", 1)[0]: record
        for record in parse_fasta(FASTA.read_text())
    }
    expected = {
        "1CRN_A": ("TTCCPSIVARSNFNVCRLPGTPEAICATYTGCI IIPGATCPGDYAN".replace(" ", ""), 46),
        "1UBQ_A": ("MQIFVKTLTGKTITLEVEPSDTIENVKAKIQDKEGIPPDQQRLIFAGKQLEDGRTLSDYNIQKESTLHLVLRLRGG", 76),
    }
    assert set(records) == set(expected)
    for identifier, (sequence, length) in expected.items():
        observed = records[identifier].sequence
        assert observed == sequence
        assert len(observed) == length
        local = protein_descriptors(observed)
        reference = ProteinAnalysis(observed).molecular_weight()
        assert local["length"] == length
        assert local["molecular_weight_da"] == pytest.approx(reference, abs=0.05)


def test_pdb_fixture_sequence_checksums_are_pinned():
    records = parse_fasta(FASTA.read_text())
    expected = {
        "1CRN_A": "6f284e8edba221b51718d8f6864cb976e35f7708dd5bccd0c144b6ebe307be6d",
        "1UBQ_A": "233b4b0b8c4616095bc3249f9375fc345d32af7deaef07117d0383c51d6f19aa",
    }
    for record in records:
        identifier = record.identifier.split("|", 1)[0]
        digest = hashlib.sha256(record.sequence.encode("ascii")).hexdigest()
        assert digest == expected[identifier]


def test_genetic_code_tables_match_biopython_exhaustively():
    pytest.importorskip("Bio")
    from validation.genetic_code_biopython_reference import run

    report = run()
    assert report["overall_pass"] is True
    assert report["comparisons"]
    assert all(item["codons_checked"] == 64 and item["pass"] for item in report["comparisons"])


def test_global_alignment_score_matches_biopython_independent_implementation():
    pytest.importorskip("Bio")
    from Bio.Align import PairwiseAligner
    from molecularis.sequence import needleman_wunsch

    first, second = "ACGTTGCA", "ACGTGCA"
    local = needleman_wunsch(first, second, match=2, mismatch=-1, gap=-2)
    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2
    aligner.mismatch_score = -1
    aligner.open_gap_score = -2
    aligner.extend_gap_score = -2
    reference_score = aligner.score(first, second)
    assert local["score"] == pytest.approx(reference_score)
    assert str(local["aligned_a"]).replace("-", "") == first
    assert str(local["aligned_b"]).replace("-", "") == second


def test_tanimoto_similarity_matches_rdkit_bitvector_reference():
    pytest.importorskip("rdkit")
    from rdkit import DataStructs

    first_bits = DataStructs.ExplicitBitVect(8)
    second_bits = DataStructs.ExplicitBitVect(8)
    first_indices = {0, 2, 5}
    second_indices = {2, 4, 5, 7}
    for index in first_indices:
        first_bits.SetBit(index)
    for index in second_indices:
        second_bits.SetBit(index)

    from molecularis.chemistry import tanimoto

    local = tanimoto(frozenset(first_indices), frozenset(second_indices))
    reference = DataStructs.TanimotoSimilarity(first_bits, second_bits)
    assert local == pytest.approx(reference, abs=1e-12)


def test_superposed_structure_rmsd_matches_biotite_reference():
    pytest.importorskip("biotite")
    import numpy as np
    import biotite.structure as struc

    from molecularis.structure import Atom, rmsd

    fixed_coords = np.array(
        [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]],
        dtype=float,
    )
    rotation = np.array(
        [[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]],
        dtype=float,
    )
    mobile_coords = fixed_coords @ rotation + np.array([5.0, -3.0, 7.0])

    fixed = struc.AtomArray(len(fixed_coords))
    mobile = struc.AtomArray(len(mobile_coords))
    fixed.coord = fixed_coords
    mobile.coord = mobile_coords
    fixed.atom_name = mobile.atom_name = np.array(["CA"] * len(fixed_coords))
    fixed.res_name = mobile.res_name = np.array(["GLY"] * len(fixed_coords))
    fixed.res_id = mobile.res_id = np.arange(1, len(fixed_coords) + 1)
    fixed.chain_id = mobile.chain_id = np.array(["A"] * len(fixed_coords))
    fixed.element = mobile.element = np.array(["C"] * len(fixed_coords))

    superposed, _ = struc.superimpose(fixed, mobile)
    reference = struc.rmsd(fixed, superposed)

    def atoms(coordinates):
        return [
            Atom(i + 1, "CA", "GLY", "A", i + 1, *map(float, point), "C")
            for i, point in enumerate(coordinates)
        ]

    local = rmsd(atoms(fixed_coords), atoms(mobile_coords), superpose=True)
    assert local == pytest.approx(reference, abs=1e-6)
