#!/usr/bin/env python3
"""Run the focused A–N service test suites and write a machine-readable report.

This is engineering verification only. It does not perform independent scientific,
clinical, privacy, or regulatory validation.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

DOMAIN_SUITES: dict[str, tuple[str, str]] = {
    "A": ("Molecular", "tests/test_molecular_service.py"),
    "B": ("Sequence", "tests/test_sequence_service.py"),
    "C": ("Structure", "tests/test_structure_service.py"),
    "D": ("Chemistry", "tests/test_chemistry_service.py"),
    "E": ("Protein", "tests/test_protein_service.py"),
    "F": ("Genomics", "tests/test_genomics_service.py"),
    "G": ("DNA/RNA", "tests/test_dna_rna_service.py"),
    "H": ("Simulation", "tests/test_simulation_service.py"),
    "I": ("Kinetics", "tests/test_kinetics_service.py"),
    "J": ("Omics", "tests/test_omics_service.py"),
    "K": ("Phylogeny", "tests/test_phylogeny_service.py"),
    "L": ("Pharmacogenomics", "tests/test_pharmacogenomics_service.py"),
    "M": ("Cohorts", "tests/test_cohorts_service.py"),
    "N": ("Workflows", "tests/test_workflows_service.py"),
}
SUMMARY_PATTERN = re.compile(
    r"(?P<count>\d+) (?P<kind>passed|failed|skipped|error|errors|xfailed|xpassed)"
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def git_value(root: Path, *args: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args], cwd=root, capture_output=True, text=True, check=True
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip()


def parse_summary(output: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for match in SUMMARY_PATTERN.finditer(output):
        key = match.group("kind")
        key = "errors" if key in {"error", "errors"} else key
        counts[key] = counts.get(key, 0) + int(match.group("count"))
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--domain", action="append", choices=tuple(DOMAIN_SUITES),
        help="Run only this domain letter; repeat to select multiple. Default: A–N.",
    )
    parser.add_argument(
        "--output", type=Path,
        default=Path("artifacts/publication-evaluation/domain-evaluation.json"),
        help="JSON report path (default: %(default)s).",
    )
    parser.add_argument(
        "--fail-fast", action="store_true",
        help="Stop after the first domain suite that fails.",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    selected = args.domain or list(DOMAIN_SUITES)
    pythonpath = [str(root / "python")]
    if os.environ.get("PYTHONPATH"):
        pythonpath.append(os.environ["PYTHONPATH"])
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(pythonpath)

    started = utc_now()
    report: dict[str, object] = {
        "schema": "molecularis.publication-domain-evaluation.v1",
        "evaluation_type": "focused_engineering_service_tests",
        "scientific_validation": False,
        "repository": "AssayFlux/Molecularis",
        "git_commit": git_value(root, "rev-parse", "HEAD"),
        "git_branch": git_value(root, "branch", "--show-current"),
        "started_at_utc": started,
        "environment": {
            "python": sys.version,
            "implementation": platform.python_implementation(),
            "platform": platform.platform(),
            "machine": platform.machine(),
        },
        "selection": selected,
        "suites": [],
    }

    version = subprocess.run(
        [sys.executable, "-m", "pytest", "--version"],
        cwd=root, env=env, capture_output=True, text=True,
    )
    if version.returncode != 0:
        report["preflight_error"] = (
            "pytest is unavailable. Install the project's dev dependencies first. "
            + (version.stderr or version.stdout).strip()
        )
        report["finished_at_utc"] = utc_now()
        output = root / args.output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(report["preflight_error"], file=sys.stderr)
        print(f"Report: {output}")
        return 2

    overall_failed = False
    for letter in selected:
        name, test_path = DOMAIN_SUITES[letter]
        absolute_test = root / test_path
        if not absolute_test.is_file():
            suite = {
                "domain": letter, "name": name, "test_path": test_path,
                "status": "error", "error": "Mapped test file does not exist.",
                "counts": {}, "duration_seconds": 0.0,
            }
            report["suites"].append(suite)  # type: ignore[union-attr]
            overall_failed = True
            if args.fail_fast:
                break
            continue

        command = [sys.executable, "-m", "pytest", "-q", test_path]
        suite_started = time.monotonic()
        result = subprocess.run(
            command, cwd=root, env=env, capture_output=True, text=True
        )
        duration = round(time.monotonic() - suite_started, 3)
        output_text = (result.stdout + result.stderr).strip()
        counts = parse_summary(output_text)
        status = "passed" if result.returncode == 0 else "failed"
        suite = {
            "domain": letter,
            "name": name,
            "test_path": test_path,
            "command": command,
            "exit_code": result.returncode,
            "status": status,
            "counts": counts,
            "duration_seconds": duration,
            "output": output_text,
        }
        report["suites"].append(suite)  # type: ignore[union-attr]
        print(
            f"[{status.upper()}] {letter} — {name}: "
            f"{counts or 'no pytest summary'} ({duration:.3f}s)"
        )
        if result.returncode != 0:
            overall_failed = True
            if args.fail_fast:
                break

    suites = report["suites"]
    report["finished_at_utc"] = utc_now()
    report["overall_status"] = "failed" if overall_failed else "passed"
    report["completed_domains"] = len(suites)  # type: ignore[arg-type]
    report["passed_domains"] = sum(
        1 for item in suites if item["status"] == "passed"  # type: ignore[index]
    )
    report["failed_or_error_domains"] = sum(
        1 for item in suites if item["status"] != "passed"  # type: ignore[index]
    )
    output = root / args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Overall: {report['overall_status']}")
    print(f"Report: {output}")
    return 1 if overall_failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
