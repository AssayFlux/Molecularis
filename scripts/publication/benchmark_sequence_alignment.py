#!/usr/bin/env python3
"""Reproducible global-alignment benchmark: Molecularis native vs Biopython.

Both engines use Needleman-Wunsch with identical linear-gap scoring. This is a
task-specific microbenchmark, not a ranking of whole products or scientific validity.
"""
from __future__ import annotations

import argparse
import gc
import hashlib
import json
import platform
import random
import resource
import statistics
import sys
import time
import tracemalloc
from pathlib import Path
from typing import Callable

from molecularis.sequence import needleman_wunsch, parse_fasta


def make_pair(length: int, seed: int) -> tuple[str, str]:
    rng = random.Random(seed + length)
    alphabet = "ACGT"
    left = "".join(rng.choice(alphabet) for _ in range(length))
    right = list(left)
    for index in range(7, length, 19):
        right[index] = alphabet[(alphabet.index(right[index]) + 1) % 4]
    return left, "".join(right)


def runtime_statistics(function: Callable[[], object], repetitions: int) -> dict[str, float]:
    """Return warm-up-adjusted repeated timing statistics in seconds."""
    function()  # warm-up
    samples = []
    for _ in range(repetitions):
        started = time.perf_counter()
        function()
        samples.append(time.perf_counter() - started)
    quartiles = statistics.quantiles(samples, n=4, method="inclusive")
    return {
        "median": statistics.median(samples),
        "q1": quartiles[0],
        "q3": quartiles[2],
        "iqr": quartiles[2] - quartiles[0],
        "minimum": min(samples),
        "maximum": max(samples),
        "stdev": statistics.stdev(samples) if len(samples) > 1 else 0.0,
    }


def peak_python_bytes(function: Callable[[], object]) -> int:
    """Measure Python-managed peak allocations; native C allocations are excluded."""
    gc.collect()
    tracemalloc.start()
    try:
        tracemalloc.reset_peak()
        function()
        return tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()


def render_memory_svg(rows: list[dict[str, object]], destination: Path) -> None:
    width = 960
    row_height = 76
    height = 110 + row_height * len(rows)
    peak = max(int(row["molecularis_peak_python_bytes"]) for row in rows)
    scale = 650 / max(peak, 1)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="24" y="30" font-size="20" font-family="sans-serif" font-weight="bold">Molecularis Python-managed peak allocation</text>',
        '<text x="24" y="54" font-size="12" font-family="sans-serif" fill="#555">tracemalloc peak; excludes native C/C++ allocations and process baseline</text>',
    ]
    for index, row in enumerate(rows):
        y = 82 + index * row_height
        value = int(row["molecularis_peak_python_bytes"])
        parts.extend([
            f'<text x="24" y="{y + 17}" font-size="13" font-family="sans-serif">{int(row.get("sequence_length_a", row["sequence_length"]))} × {int(row.get("sequence_length_b", row["sequence_length"]))} symbols</text>',
            f'<rect x="220" y="{y}" width="{max(1, value * scale):.2f}" height="22" fill="#3267a8"/>',
            f'<text x="{230 + value * scale:.2f}" y="{y + 16}" font-size="11" font-family="sans-serif">{value:,} bytes</text>',
        ])
    parts.append("</svg>")
    destination.write_text("\n".join(parts) + "\n", encoding="utf-8")


def render_svg(rows: list[dict[str, object]], destination: Path) -> None:
    width = 960
    row_height = 82
    height = 110 + row_height * len(rows)
    max_seconds = max(
        float(row["molecularis_median_seconds"])
        for row in rows
    )
    max_seconds = max(
        max_seconds,
        *(float(row["biopython_median_seconds"]) for row in rows),
        1e-9,
    )
    scale = 650 / max_seconds
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="24" y="30" font-size="20" font-family="sans-serif" font-weight="bold">Global sequence alignment runtime</text>',
        '<text x="24" y="54" font-size="12" font-family="sans-serif" fill="#555">Same inputs and Needleman–Wunsch linear-gap scoring; lower is faster</text>',
    ]
    for index, row in enumerate(rows):
        y = 82 + index * row_height
        native = float(row["molecularis_median_seconds"])
        bio = float(row["biopython_median_seconds"])
        parts.extend([
            f'<text x="24" y="{y + 17}" font-size="13" font-family="sans-serif">{int(row["sequence_length"])} symbols × {int(row["sequence_length"])} symbols</text>',
            f'<rect x="220" y="{y}" width="{max(1, native * scale):.2f}" height="20" fill="#3267a8"/>',
            f'<text x="{230 + native * scale:.2f}" y="{y + 15}" font-size="11" font-family="sans-serif">{native * 1000:.3f} ms</text>',
            f'<rect x="220" y="{y + 25}" width="{max(1, bio * scale):.2f}" height="20" fill="#29956b"/>',
            f'<text x="{230 + bio * scale:.2f}" y="{y + 40}" font-size="11" font-family="sans-serif">{bio * 1000:.3f} ms</text>',
            f'<text x="220" y="{y + 62}" font-size="11" font-family="sans-serif" fill="#555">Molecularis: blue  |  Biopython: green  |  speed ratio: {float(row["molecularis_over_biopython"]):.2f}×</text>',
        ])
    parts.append("</svg>")
    destination.write_text("\n".join(parts) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lengths", default="64,128,256,512")
    parser.add_argument("--repetitions", type=int, default=5)
    parser.add_argument("--seed", type=int, default=20261203)
    parser.add_argument("--fasta", type=Path, help="Optional FASTA file; benchmark its first two records.")
    parser.add_argument("--dataset-label", default=None, help="Caller-supplied dataset label.")
    parser.add_argument("--dataset-citation", default=None, help="Caller-supplied DOI, accession or URL.")
    parser.add_argument("--max-cells", type=int, default=4_000_000)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/publication-benchmarks"))
    args = parser.parse_args()
    try:
        lengths = [int(value) for value in args.lengths.split(",")]
    except ValueError:
        parser.error("--lengths must be comma-separated positive integers")
    if not lengths or any(value < 1 or value > 1000 for value in lengths):
        parser.error("each sequence length must be in 1..1000")
    if args.repetitions < 3 or args.repetitions > 100:
        parser.error("--repetitions must be in 3..100")
    if args.max_cells < 1:
        parser.error("--max-cells must be positive")

    try:
        import Bio
        from Bio.Align import PairwiseAligner
    except ImportError as error:
        raise SystemExit("Biopython is required: install Molecularis sequence extra") from error

    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2
    aligner.mismatch_score = -1
    aligner.open_gap_score = -2
    aligner.extend_gap_score = -2

    input_payload = None
    if args.fasta is not None:
        if not args.fasta.is_file():
            parser.error(f"FASTA file does not exist: {args.fasta}")
        input_payload = args.fasta.read_bytes()
        try:
            records = parse_fasta(input_payload.decode("utf-8"))
        except (UnicodeDecodeError, ValueError) as error:
            parser.error(f"Unable to parse FASTA input: {error}")
        if len(records) < 2:
            parser.error("--fasta must contain at least two records")
        pairs = [(records[0].identifier, records[1].identifier, records[0].sequence, records[1].sequence)]
    else:
        pairs = [(f"synthetic-{length}-A", f"synthetic-{length}-B", *make_pair(length, args.seed)) for length in lengths]

    rows = []
    for record_a, record_b, left, right in pairs:
        length = max(len(left), len(right))
        native_call = lambda: needleman_wunsch(left, right, match=2, mismatch=-1, gap=-2, max_cells=args.max_cells)
        reference_call = lambda: next(iter(aligner.align(left, right)))
        native_result = native_call()
        reference_result = reference_call()
        native_score = float(native_result["score"])
        reference_score = float(reference_result.score)
        if native_score != reference_score:
            raise RuntimeError(
                f"score mismatch at length {length}: Molecularis={native_score}, "
                f"Biopython={reference_score}"
            )
        aligned_a = str(native_result["aligned_a"])
        aligned_b = str(native_result["aligned_b"])
        if aligned_a.replace("-", "") != left or aligned_b.replace("-", "") != right:
            raise RuntimeError(f"invalid traceback reconstruction at length {length}")
        recomputed_score = sum(
            -2 if a == "-" or b == "-" else (2 if a == b else -1)
            for a, b in zip(aligned_a, aligned_b)
        )
        if recomputed_score != native_score:
            raise RuntimeError(f"traceback score mismatch at length {length}")
        native_timing = runtime_statistics(native_call, args.repetitions)
        reference_timing = runtime_statistics(reference_call, args.repetitions)
        native_seconds = native_timing["median"]
        reference_seconds = reference_timing["median"]
        native_peak_python_bytes = peak_python_bytes(native_call)
        rows.append({
            "sequence_length": length,
            "sequence_length_a": len(left),
            "sequence_length_b": len(right),
            "record_a": record_a,
            "record_b": record_b,
            "score": native_score,
            "score_parity": True,
            "molecularis_median_seconds": native_seconds,
            "molecularis_timing": native_timing,
            "molecularis_peak_python_bytes": native_peak_python_bytes,
            "native_traceback_validated": True,
            "biopython_median_seconds": reference_seconds,
            "biopython_timing": reference_timing,
            "molecularis_over_biopython": (
                native_seconds / reference_seconds if reference_seconds else None
            ),
            "repetitions": args.repetitions,
        })

    args.output_dir.mkdir(parents=True, exist_ok=True)
    usage = resource.getrusage(resource.RUSAGE_SELF)
    # Linux reports ru_maxrss in KiB; macOS reports bytes.
    process_peak_rss_bytes = int(
        usage.ru_maxrss if sys.platform == "darwin" else usage.ru_maxrss * 1024
    )
    report = {
        "schema": "molecularis.sequence-alignment-benchmark.v1",
        "benchmark_type": "task_specific_runtime_comparison",
        "scientific_validation": False,
        "task": "global pairwise sequence alignment",
        "algorithm": "Needleman-Wunsch",
        "scoring": {"match": 2, "mismatch": -1, "gap_open": -2, "gap_extend": -2},
        "comparator": "Biopython PairwiseAligner",
        "comparator_version": Bio.__version__,
        "molecularis_engine": "molecularis.sequence.needleman_wunsch",
        "python": sys.version,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "seed": args.seed if input_payload is None else None,
        "dataset": {
            "kind": "deterministic_synthetic" if input_payload is None else "external_fasta_caller_supplied",
            "label": args.dataset_label or ("synthetic seeded DNA" if input_payload is None else args.fasta.name),
            "citation": args.dataset_citation,
            "input_sha256": None if input_payload is None else hashlib.sha256(input_payload).hexdigest(),
            "record_ids": [rows[0]["record_a"], rows[0]["record_b"]],
        },
        "max_alignment_cells": args.max_cells,
        "process_memory": {
            "peak_rss_bytes": process_peak_rss_bytes,
            "measurement": "resource.getrusage(RUSAGE_SELF).ru_maxrss",
            "scope": "whole benchmark process including interpreter baseline and all benchmark cases",
            "limitation": "process high-water mark is not per-algorithm incremental memory; compare isolated runs on the same OS for task-level RSS",
        },
        "rows": rows,
        "interpretation": [
            "Synthetic deterministic workload." if input_payload is None else "External FASTA input; dataset provenance and redistribution rights must be independently verified by the caller.",
            "Runtime medians, quartiles/IQR, standard deviation, score parity, traceback reconstruction and Molecularis Python-managed peak allocations are measured.",
            "tracemalloc excludes native C/C++ allocations and process baseline; it is not total RSS or a fair native-library memory comparison.",
            "No biological accuracy claim is made from synthetic sequences.",
            "This compares one alignment task, not the full Molecularis product against Biopython.",
            "Repeat on the same hardware and environment before making performance claims.",
        ],
    }
    json_path = args.output_dir / "sequence-alignment-benchmark.json"
    svg_path = args.output_dir / "sequence-alignment-benchmark.svg"
    memory_svg_path = args.output_dir / "sequence-alignment-memory.svg"
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    render_svg(rows, svg_path)
    render_memory_svg(rows, memory_svg_path)
    print(json.dumps({"report": str(json_path), "chart": str(svg_path), "memory_chart": str(memory_svg_path), "rows": rows}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
