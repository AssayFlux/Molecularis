#!/usr/bin/env python3
"""Reproducible synthetic demonstration of the Molecularis kinetics service.

Run from the repository root:
    PYTHONPATH=python python scripts/publication/demo_kinetics.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform as host_platform
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from molecularis.kinetics_service import (
    ReactionNetworkDocument,
    ingest_kinetics,
    kinetics_rulebook,
    load_kinetics,
    register_kinetics_service,
    simulate_reaction_network,
)
from molecularis.platform import Budget, ExecutionContext, MolecularisPlatform

SCRIPT_VERSION = "1.0.0"
DURATION = 2.0
RATE_CONSTANT = 0.7
STEP_SIZES = (0.01, 0.005, 0.001)


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")
    ).encode("utf-8")


def make_network() -> ReactionNetworkDocument:
    return ReactionNetworkDocument(
        identifier="synthetic-first-order-A-to-B",
        species=("A", "B"),
        initial_concentrations=(1.0, 0.0),
        reactions=(
            {
                "reactants": {"A": 1},
                "products": {"B": 1},
                "rate_constant": RATE_CONSTANT,
            },
        ),
        time_unit="s",
        concentration_unit="mol/L",
    )


def run_demo(commit: str) -> dict[str, Any]:
    record = make_network()
    reference_a = math.exp(-RATE_CONSTANT * DURATION)
    reference_b = 1.0 - reference_a

    with tempfile.TemporaryDirectory(prefix="molecularis-kinetics-demo-") as temp_root:
        platform = MolecularisPlatform(Path(temp_root) / "artifact-store")
        platform.start()
        try:
            register_kinetics_service(platform)
            artifact = ingest_kinetics(platform, record)
            reloaded = load_kinetics(platform, artifact.artifact_id)
            stored = platform.store.get(artifact.artifact_id)

            assert reloaded == record, "kinetics artifact round-trip changed the record"
            assert reloaded.sha256 == record.sha256, "kinetics digest changed after reload"
            assert stored.digest == record.sha256, "stored artifact digest mismatch"

            runs: list[dict[str, Any]] = []
            scientific_runs: list[dict[str, Any]] = []
            for step_size in STEP_SIZES:
                parameters = {
                    "duration": DURATION,
                    "step_size": step_size,
                    "max_steps": 100_000,
                }
                started = time.perf_counter_ns()
                execution = platform.execute(
                    kinetics_rulebook("simulate", parameters=parameters),
                    {"kinetics_artifact_id": artifact.artifact_id},
                    context=ExecutionContext(budget=Budget(max_candidates=100_000)),
                )
                elapsed_ns = time.perf_counter_ns() - started

                report = execution["kinetics_result"]
                result = report["result"]
                final = result["final_concentrations"]
                observed_a = float(final["A"])
                observed_b = float(final["B"])
                error_a = abs(observed_a - reference_a)
                error_b = abs(observed_b - reference_b)
                mass_balance_residual = abs(observed_a + observed_b - 1.0)

                assert report["operation"] == "simulate", "Rulebook operation mismatch"
                assert report["network_sha256"] == record.sha256, "Rulebook input digest mismatch"
                assert result["steps"] == round(DURATION / step_size), "unexpected RK4 step count"
                assert math.isclose(
                    observed_a + observed_b, 1.0, rel_tol=0.0, abs_tol=1e-12
                ), f"mass balance failed at step_size={step_size}"

                scientific_row = {
                    "step_size": step_size,
                    "steps": result["steps"],
                    "observed_final_A": observed_a,
                    "observed_final_B": observed_b,
                    "reference_final_A": reference_a,
                    "reference_final_B": reference_b,
                    "absolute_error_A": error_a,
                    "absolute_error_B": error_b,
                    "mass_balance_residual": mass_balance_residual,
                }
                scientific_runs.append(scientific_row)
                runs.append({
                    **scientific_row,
                    "runtime_ns": elapsed_ns,
                    "algorithm": result["algorithm"],
                    "rules_checked": report["rules_checked"],
                    "limitations": result["limitations"],
                })

            max_errors = [
                max(row["absolute_error_A"], row["absolute_error_B"])
                for row in scientific_runs
            ]
            assert all(
                later < earlier for earlier, later in zip(max_errors, max_errors[1:])
            ), f"RK4 error did not decrease with step refinement: {max_errors}"
            assert max_errors[-1] <= 1e-10, (
                f"finest-step error exceeded 1e-10: {max_errors[-1]}"
            )

            try:
                simulate_reaction_network(record, duration=1.0, step_size=0.3)
            except ValueError as exc:
                negative_test = {
                    "case": "duration is not an integer multiple of step_size",
                    "rejected": True,
                    "exception_type": type(exc).__name__,
                    "message": str(exc),
                }
                assert "multiple" in str(exc).lower(), (
                    "invalid time grid failed for an unexpected reason"
                )
            else:
                raise AssertionError("invalid duration/step-size pair was unexpectedly accepted")

            scientific_results = {
                "model": record.to_dict(),
                "duration": DURATION,
                "rate_constant": RATE_CONSTANT,
                "analytic_reference": {
                    "A": reference_a,
                    "B": reference_b,
                    "mass_balance": 1.0,
                },
                "runs": scientific_runs,
                "convergence_errors_strictly_decrease": True,
                "invalid_time_grid_rejected": True,
            }
            scientific_digest = hashlib.sha256(
                canonical_json(scientific_results)
            ).hexdigest()

            return {
                "demo_id": "molecularis-kinetics-service-first-order-synthetic-v1",
                "script_version": SCRIPT_VERSION,
                "run_metadata": {
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "repository_commit": commit,
                    "python_version": sys.version.split()[0],
                    "platform": host_platform.platform(),
                },
                "input": record.to_dict(),
                "parameters": {
                    "duration": DURATION,
                    "rate_constant": RATE_CONSTANT,
                    "step_sizes": list(STEP_SIZES),
                    "reference_equations": {
                        "A(t)": "exp(-k*t)",
                        "B(t)": "1-exp(-k*t)",
                        "mass_balance": "A(t)+B(t)=1",
                    },
                    "units": {
                        "time": record.time_unit,
                        "concentration": record.concentration_unit,
                    },
                },
                "artifact": {
                    "artifact_id": artifact.artifact_id,
                    "digest_sha256": artifact.digest,
                    "record_digest_sha256": record.sha256,
                    "schema_id": stored.schema_id,
                    "media_type": stored.media_type,
                    "size_bytes": stored.size_bytes,
                    "round_trip_verified": True,
                },
                "analytic_reference": scientific_results["analytic_reference"],
                "runs": runs,
                "negative_test": negative_test,
                "scientific_result_sha256": scientific_digest,
                "scientific_results": scientific_results,
                "assertions": {
                    "artifact_round_trip_verified": True,
                    "all_rulebook_runs_completed": True,
                    "mass_balance_within_1e-12": True,
                    "error_decreased_at_each_refinement": True,
                    "finest_step_max_absolute_error_at_most_1e-10": True,
                    "invalid_time_grid_rejected": True,
                },
                "limitations": [
                    "The model is a synthetic idealized first-order A-to-B reaction.",
                    "Rate-constant and unit dimensional consistency is caller-declared, not independently checked.",
                    "The solver is fixed-step classical RK4; there is no adaptive error control or stiffness detection.",
                    "This analytic comparison is a narrow mathematical reference check, not experimental biochemical validation.",
                    "Independent solver comparisons and kinetic benchmark/reference concordance remain pending.",
                    "Runtime measurements are single-run observations and are not a performance benchmark.",
                ],
                "scientific_validation": False,
            }
        finally:
            platform.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional JSON output path.")
    parser.add_argument("--force", action="store_true", help="Allow replacing an existing output file.")
    parser.add_argument(
        "--commit",
        default="unknown",
        help="Repository commit SHA for provenance; defaults to 'unknown'.",
    )
    args = parser.parse_args()

    if args.output and args.output.exists() and not args.force:
        parser.error(f"output already exists (use --force to replace): {args.output}")

    report = run_demo(args.commit)
    rendered = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n"

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.exists() and not args.force:
            parser.error(f"output appeared during execution (use --force to replace): {args.output}")
        args.output.write_text(rendered, encoding="utf-8")
        output_digest = hashlib.sha256(args.output.read_bytes()).hexdigest()
        print(json.dumps({
            "status": "passed",
            "output_path": str(args.output),
            "output_sha256": output_digest,
            "scientific_result_sha256": report["scientific_result_sha256"],
        }, indent=2))
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
