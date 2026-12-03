"""Regression tests for the publication evaluation runner."""
from scripts.publication.run_domain_evaluation import focused_test_path


def test_reference_suite_has_a_path_outside_domain_registry() -> None:
    assert focused_test_path("reference") == "tests/test_scientific_reference_validation.py"


def test_domain_suite_path_uses_domain_registry() -> None:
    assert focused_test_path("A") == "tests/test_molecular_service.py"
