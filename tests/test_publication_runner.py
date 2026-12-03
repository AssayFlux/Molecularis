"""Regression tests for the publication evaluation runner."""
from pathlib import Path

from scripts.publication.run_domain_evaluation import (
    focused_test_path,
    git_worktree_state,
)


def test_reference_suite_has_a_path_outside_domain_registry() -> None:
    assert focused_test_path("reference") == "tests/test_scientific_reference_validation.py"


def test_domain_suite_path_uses_domain_registry() -> None:
    assert focused_test_path("A") == "tests/test_molecular_service.py"


def test_worktree_state_distinguishes_source_edits_from_untracked_evidence(
    monkeypatch,
) -> None:
    outputs = iter(("", "?? artifacts/report.json"))
    monkeypatch.setattr(
        "scripts.publication.run_domain_evaluation.git_value",
        lambda root, *args: next(outputs),
    )

    assert git_worktree_state(Path(".")) == {
        "tracked_source_tree_dirty": False,
        "untracked_files_present": True,
    }


def test_worktree_state_detects_tracked_source_edits(monkeypatch) -> None:
    outputs = iter((" M README.md", " M README.md\n?? artifacts/report.json"))
    monkeypatch.setattr(
        "scripts.publication.run_domain_evaluation.git_value",
        lambda root, *args: next(outputs),
    )

    assert git_worktree_state(Path(".")) == {
        "tracked_source_tree_dirty": True,
        "untracked_files_present": True,
    }
