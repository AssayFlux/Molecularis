"""Regression tests for compact Needleman-Wunsch storage and compatibility."""
import pytest

from molecularis.sequence import needleman_wunsch


@pytest.mark.parametrize(
    "left,right,expected_score",
    [
        ("ACGT", "ACGT", 8),
        ("ACGT", "AGT", 4),
        ("AAAA", "TTTT", -4),
        ("GATTACA", "GCATGCU", 2),
    ],
)
def test_needleman_wunsch_score_and_traceback(left, right, expected_score):
    result = needleman_wunsch(left, right)
    assert result["score"] == expected_score
    assert result["aligned_a"].replace("-", "") == left
    assert result["aligned_b"].replace("-", "") == right
    assert len(result["aligned_a"]) == len(result["aligned_b"])


def test_needleman_wunsch_resource_limit_boundary():
    with pytest.raises(ValueError, match="memory-cell limit"):
        needleman_wunsch("AC", "GT", max_cells=8)
    assert needleman_wunsch("AC", "GT", max_cells=9)["score"] == -2
    assert needleman_wunsch("AC", "GT", max_cells=10)["score"] == -2


@pytest.mark.parametrize("bad_limit", [True, 0, -1, 1.5, "100"])
def test_needleman_wunsch_rejects_invalid_cell_limit(bad_limit):
    with pytest.raises(ValueError, match="memory-cell limit"):
        needleman_wunsch("A", "T", max_cells=bad_limit)
