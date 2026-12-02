"""Tests for the offline T0 hardware discovery probe."""
import json

from molecularis.hardware_probe import collect_hardware_report, main


def test_report_has_stable_sections_and_no_machine_identity():
    report = collect_hardware_report(benchmarks=False, include_torch=False)
    assert report["schema_version"] == "1.0"
    assert report["probe"] == "Agentics Molecularis T0"
    assert report["cpu"]["logical_cores"] >= 1
    assert "hostname" not in report
    assert report["gpu"]["pytorch"] == {"checked": False}
    assert report["benchmarks"] == {"skipped": True}


def test_benchmarks_are_bounded_and_report_units():
    report = collect_hardware_report(benchmarks=True, include_torch=False)
    cpu = report["benchmarks"]["cpu_integer_loop"]
    assert cpu["iterations"] == 250_000
    assert cpu["iterations_per_second"] > 0
    assert report["benchmarks"]["storage"]["bytes"] < 5 * 1024 * 1024


def test_cli_writes_valid_json(tmp_path):
    output = tmp_path / "nested" / "t0.json"
    assert main(["--skip-benchmarks", "--skip-torch", "--output", str(output)]) == 0
    payload = json.loads(output.read_text(encoding="utf-8"))
    assert payload["probe"] == "Agentics Molecularis T0"
