#!/usr/bin/env python3
"""Reproducible global-alignment benchmark: Molecularis native vs Biopython.

Both engines use Needleman-Wunsch with identical linear-gap scoring. This is a
task-specific microbenchmark, not a ranking of whole products or scientific validity.
"""
from __future__ import annotations

import argparse
import json
import platform
import random
import statistics
import sys
import time
from pathlib import Path
from typing import Callable

from molecularis.sequence import needleman_wunsch


def make_pair(length: int, seed: int) -> tuple[str, str]:
    rng = random.Random(seed + length)
    alphabet = "ACGT"
    left = "".join(rng.choice(alphabet) for _ in range(length))
    right = list(left)
    for index in range(7, length, 19):
        right[index] = alphabet[(alphabet.index(right[index]) + 1) % 4]
    return left, "".join(right)


def median_runtime(function: Callable[[], object], repetitions: int) -> float:
    function()  # warm-up
    samples = []
    for _ in range(repetitions):
        started = time.perf_counter()
        function()
        samples.append(time.perf_counter() - started)
    return statistics.median(samples)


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
            f'<text x="24" y="{y + 17}" font-size="13" font-family="sans-serif">{int(row["sequence_length"])} bp × {int(row["sequence_length"])} bp</text>',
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

    rows = []
    for length in lengths:
        left, right = make_pair(length, args.seed)
        native_call = lambda: needleman_wunsch(left, right, match=2, mismatch=-1, gap=-2)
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
        native_seconds = median_runtime(native_call, args.repetitions)
        reference_seconds = median_runtime(reference_call, args.repetitions)
        rows.append({
            "sequence_length": length,
            "score": native_score,
            "score_parity": True,
            "molecularis_median_seconds": native_seconds,
            "biopython_median_seconds": reference_seconds,
            "molecularis_over_biopython": (
                native_seconds / reference_seconds if reference_seconds else None
            ),
            "repetitions": args.repetitions,
        })

    args.output_dir.mkdir(parents=True, exist_ok=True)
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
        "seed": args.seed,
        "rows": rows,
        "interpretation": [
            "Synthetic deterministic workloads; not a representative biological benchmark corpus.",
            "Only runtime and score parity are measured; memory and biological accuracy are not assessed.",
            "This compares one alignment task, not the full Molecularis product against Biopython.",
            "Repeat on the same hardware and environment before making performance claims.",
        ],
    }
    json_path = args.output_dir / "sequence-alignment-benchmark.json"
    svg_path = args.output_dir / "sequence-alignment-benchmark.svg"
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    render_svg(rows, svg_path)
    print(json.dumps({"report": str(json_path), "chart": str(svg_path), "rows": rows}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
