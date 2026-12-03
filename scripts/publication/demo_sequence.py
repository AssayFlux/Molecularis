#!/usr/bin/env python3
"""Reproducible synthetic demonstration of the Molecularis sequence service.

Run from the repository root:
    PYTHONPATH=python python scripts/publication/demo_sequence.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform as host_platform
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from molecularis.platform import MolecularisPlatform
from molecularis.sequence_service import (
    SequenceDocument,
    ingest_sequence,
    load_sequence,
    register_sequence_service,
    sequence_rulebook,
)

SCRIPT_VERSION = "1.0.0"
INPUT_SEQUENCE = "ATGGCTTAA"
EXPECTED = {
    "validate": {"valid": True, "sequence_type": "DNA", "length": 9},
    "statistics": {"length": 9, "gc_fraction": 1 / 3, "a": 3, "c": 1, "g": 2, "t": 3},
    "reverse_complement": {"sequence": "TTAAGCCAT", "sequence_type": "DNA"},
    "transcribe": {"sequence": "AUGGCUUAA", "sequence_type": "RNA"},
    "translate": {"protein": "MA*", "table_id": 1},
    "translate_cds": {
        "protein": "MA",
        "cds_validation": "passed",
        "terminal_stop_codon": "TAA",
    },
}


def canonical_json(value: Any) -> bytes:
    return json.dumps(
        value, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")
    ).encode("utf-8")


def run_demo(commit: str) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="molecularis-sequence-demo-") as temp_root:
        platform = MolecularisPlatform(Path(temp_root) / "artifact-store")
        platform.start()
        try:
            register_sequence_service(platform)
            record = SequenceDocument(
                identifier="synthetic-sequence-demo",
                sequence=INPUT_SEQUENCE,
                sequence_type="DNA",
                description="Synthetic test fixture; not a biological reference sequence.",
            )
            artifact = ingest_sequence(platform, record)
            reloaded = load_sequence(platform, artifact.artifact_id)

            assert reloaded == record, "sequence artifact round-trip changed the record"
            assert reloaded.sha256 == record.sha256, "sequence digest changed after reload"
            stored = platform.store.get(artifact.artifact_id)
            assert stored.digest == record.sha256, "stored artifact digest mismatch"

            operations: dict[str, dict[str, Any]] = {}
            operation_specs = [
                ("validate", {}),
                ("statistics", {}),
                ("reverse_complement", {}),
                ("transcribe", {}),
                ("translate", {"table_id": 1, "frame": 0}),
                ("translate_cds", {"table_id": 1, "frame": 0, "cds": True}),
            ]
            for label, parameters in operation_specs:
                operation = "translate" if label == "translate_cds" else label
                values = platform.execute(
                    sequence_rulebook(operation, parameters=parameters),
                    {"sequence_artifact_id": artifact.artifact_id},
                )
                report = values["sequence_result"]
                assert report["operation"] == operation, f"{label}: operation label mismatch"
                assert report["sequence_sha256"] == record.sha256, f"{label}: input digest mismatch"
                result = report["result"]
                for key, expected_value in EXPECTED[label].items():
                    actual = result.get(key)
                    if isinstance(expected_value, float):
                        assert abs(actual - expected_value) <= 1e-15, (
                            f"{label}.{key}: expected {expected_value}, got {actual}"
                        )
                    else:
                        assert actual == expected_value, (
                            f"{label}.{key}: expected {expected_value!r}, got {actual!r}"
                        )
                operations[label] = {
                    "operation": operation,
                    "parameters": parameters,
                    "result": result,
                    "rules_checked": report["rules_checked"],
                    "limitations": report["limitations"],
                }

            try:
                SequenceDocument(
                    identifier="invalid-sequence-demo",
                    sequence="ATGBCT",
                    sequence_type="DNA",
                    description="Intentional negative test.",
                )
            except (ValueError, TypeError) as exc:
                negative_test = {
                    "case": "DNA alphabet rejects non-IUPAC symbol B",
                    "rejected": True,
                    "exception_type": type(exc).__name__,
                    "message": str(exc),
                }
            else:
                raise AssertionError("invalid DNA sequence was unexpectedly accepted")

            scientific_results = {
                "input_sequence": INPUT_SEQUENCE,
                "input_type": "DNA",
                "length": len(INPUT_SEQUENCE),
                "gc_fraction": operations["statistics"]["result"]["gc_fraction"],
                "operations": {
                    key: value["result"] for key, value in operations.items()
                },
                "negative_test_rejected": negative_test["rejected"],
            }
            scientific_digest = hashlib.sha256(canonical_json(scientific_results)).hexdigest()

            return {
                "demo_id": "molecularis-sequence-service-synthetic-v1",
                "script_version": SCRIPT_VERSION,
                "run_metadata": {
                    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                    "repository_commit": commit,
                    "python_version": sys.version.split()[0],
                    "platform": host_platform.platform(),
                },
                "input": record.to_dict(),
                "artifact": {
                    "artifact_id": artifact.artifact_id,
                    "digest_sha256": artifact.digest,
                    "record_digest_sha256": record.sha256,
                    "schema_id": stored.schema_id,
                    "media_type": stored.media_type,
                    "size_bytes": stored.size_bytes,
                    "round_trip_verified": True,
                },
                "operations": operations,
                "negative_test": negative_test,
                "scientific_result_sha256": scientific_digest,
                "scientific_results": scientific_results,
                "assertions": {
                    "all_expected_values_matched": True,
                    "artifact_round_trip_verified": True,
                    "invalid_input_rejected": True,
                },
                "limitations": [
                    "The input is synthetic and is not a biological reference sequence.",
                    "Sequence validity does not establish biological function or provenance.",
                    "Translation does not infer organism, gene boundaries, strand or reading frame.",
                    "Independent scientific review of alphabet semantics and translation edge cases remains pending.",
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
