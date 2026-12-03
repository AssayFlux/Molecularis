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
