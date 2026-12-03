#!/usr/bin/env python3
"""Run reproducible engineering test profiles for Molecularis A–N.

This runner records engineering test evidence only. It never claims scientific,
clinical, privacy, regulatory, or production validation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version as package_version
from pathlib import Path
from typing import Any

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


def git_worktree_state(root: Path) -> dict[str, bool] | None:
    """Separate tracked source edits from expected untracked CI evidence files."""
    tracked = git_value(root, "status", "--porcelain", "--untracked-files=no")
    all_status = git_value(root, "status", "--porcelain", "--untracked-files=all")
    if tracked is None or all_status is None:
        return None
    untracked = any(line.startswith("??") for line in all_status.splitlines())
    return {
        "tracked_source_tree_dirty": bool(tracked),
        "untracked_files_present": untracked,
    }


def parse_summary(output: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for match in SUMMARY_PATTERN.finditer(output):
        kind = match.group("kind")
        key = "errors" if kind in {"error", "errors"} else kind
        counts[key] = counts.get(key, 0) + int(match.group("count"))
    return counts


def focused_test_path(identifier: str) -> str:
    """Return the test module for a focused suite, including the reference suite."""
    if identifier == "reference":
        return "tests/test_scientific_reference_validation.py"
    return DOMAIN_SUITES[identifier][1]


def run_command(command: list[str], root: Path, env: dict[str, str]) -> dict[str, Any]:
    started = time.monotonic()
    try:
        result = subprocess.run(
            command, cwd=root, env=env, capture_output=True, text=True, check=False
        )
        stdout, stderr, exit_code = result.stdout, result.stderr, result.returncode
    except OSError as exc:
        stdout, stderr, exit_code = "", str(exc), 127
    combined = (stdout + ("\n" if stdout and stderr else "") + stderr).strip()
    return {
        "command": command,
        "exit_code": exit_code,
        "status": "passed" if exit_code == 0 else "failed",
        "counts": parse_summary(combined),
        "duration_seconds": round(time.monotonic() - started, 3),
        "stdout": stdout,
        "stderr": stderr,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profile", choices=("focused", "repository"), default="focused",
        help="focused runs A–N service modules; repository runs the full tests/ suite.",
    )
    parser.add_argument(
        "--domain", action="append", choices=tuple(DOMAIN_SUITES),
        help="Run selected domain letters (focused profile only); repeat as needed.",
    )
    parser.add_argument("--output", type=Path,
                        default=Path("artifacts/publication-evaluation/domain-evaluation.json"))
    parser.add_argument("--fail-fast", action="store_true")
    parser.add_argument("--require-no-skips", action="store_true", help="Fail if pytest reports skipped tests.")
    parser.add_argument("--include-reference-checks", action="store_true", help="Add analytic reference checks to focused evaluation.")
    parser.add_argument("--expected-commit", help="Fail preflight unless HEAD matches this SHA.")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]
    if args.profile == "repository" and args.domain:
        parser.error("--domain can only be used with --profile focused")
    selected = args.domain or list(DOMAIN_SUITES)
    pythonpath = [str(root / "python")]
    if os.environ.get("PYTHONPATH"):
        pythonpath.append(os.environ["PYTHONPATH"])
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join(pythonpath)

    commit = git_value(root, "rev-parse", "HEAD")
    branch = git_value(root, "branch", "--show-current")
    worktree_state = git_worktree_state(root)
    report: dict[str, Any] = {
        "schema": "molecularis.publication-engineering-evaluation.v3",
        "evaluation_type": "engineering_tests_only",
        "scientific_validation": False,
        "repository": "AssayFlux/Molecularis",
        "profile": args.profile,
        "git_commit": commit,
        "git_branch": branch,
        "worktree": worktree_state or {
            "tracked_source_tree_dirty": True,
            "untracked_files_present": False,
        },
        "started_at_utc": utc_now(),
        "environment": {
            "python": sys.version,
            "implementation": platform.python_implementation(),
            "platform": platform.platform(),
            "machine": platform.machine(),
            "packages": {},
        },
        "validation_policy": {"require_no_skips": args.require_no_skips, "reference_checks_included": args.include_reference_checks},
        "selection": selected if args.profile == "focused" else ["repository:tests/"],
        "preflight": {},
        "suites": [],
    }

    if args.expected_commit and commit != args.expected_commit:
        report["preflight"]["error"] = (
            f"Expected commit {args.expected_commit}, found {commit or 'unknown'}."
        )
    elif commit is None:
        report["preflight"]["error"] = "Unable to determine Git HEAD; run inside a Git checkout."

    for distribution in ("numpy", "scipy", "biopython", "biotite", "parasail", "pysam", "rdkit", "torch", "pytest"):
        try:
            report["environment"]["packages"][distribution] = package_version(distribution)
        except PackageNotFoundError:
            report["environment"]["packages"][distribution] = None

    version = run_command([sys.executable, "-m", "pytest", "--version"], root, env)
    report["preflight"]["pytest"] = {
        "status": version["status"], "output": version["stdout"] or version["stderr"]
    }
    if version["exit_code"] != 0:
        report["preflight"]["error"] = "pytest is unavailable; install the development dependencies."

    if report["preflight"].get("error"):
        report["overall_status"] = "preflight_failed"
        report["finished_at_utc"] = utc_now()
        return write_report(root, args.output, report, 2)

    if args.profile == "repository":
        commands = [("repository", "Full repository test suite", [sys.executable, "-m", "pytest", "-q", "tests/"])]
    else:
        commands = [
            (letter, DOMAIN_SUITES[letter][0],
             [sys.executable, "-m", "pytest", "-q", DOMAIN_SUITES[letter][1]])
            for letter in selected
        ]
        if args.include_reference_checks:
            commands.append(("reference", "Independent analytic scientific reference checks",
                             [sys.executable, "-m", "pytest", "-q", "tests/test_scientific_reference_validation.py"]))

    overall_failed = False
    for identifier, name, command in commands:
        if args.profile == "focused":
            test_path = focused_test_path(identifier)
            if not (root / test_path).is_file():
                result = {
                    "command": command, "exit_code": 2, "status": "error",
                    "counts": {}, "duration_seconds": 0.0, "stdout": "",
                    "stderr": f"Mapped test file does not exist: {test_path}",
                }
            else:
                result = run_command(command, root, env)
        else:
            result = run_command(command, root, env)
        if args.require_no_skips and result["counts"].get("skipped", 0) > 0:
            result["status"] = "failed"
            result["exit_code"] = 1
            result["stderr"] = (result["stderr"] + chr(10) if result["stderr"] else "") + "Publication policy violation: skipped tests are not permitted."
        suite = {"id": identifier, "name": name, **result}
        report["suites"].append(suite)
        print(f"[{suite['status'].upper()}] {name}: {suite['counts'] or 'no pytest summary'}")
        if suite["exit_code"] != 0:
            overall_failed = True
            if args.fail_fast:
                break

    report["finished_at_utc"] = utc_now()
    report["overall_status"] = "failed" if overall_failed else "passed"
    report["completed_suites"] = len(report["suites"])
    report["passed_suites"] = sum(item["status"] == "passed" for item in report["suites"])
    report["failed_or_error_suites"] = sum(item["status"] != "passed" for item in report["suites"])
    return write_report(root, args.output, report, 1 if overall_failed else 0)


def write_report(root: Path, output_arg: Path, report: dict[str, Any], exit_code: int) -> int:
    output = output_arg if output_arg.is_absolute() else root / output_arg
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    output.write_text(payload, encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(f"Overall: {report.get('overall_status', 'preflight_failed')}")
    print(f"Report: {output}")
    print(f"Report SHA-256: {digest}")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
