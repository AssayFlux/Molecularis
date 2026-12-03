#!/usr/bin/env python3
"""Repeated, multi-size, per-process benchmark suite for Molecularis A–N services.

This is an engineering scaling profile, not a cross-domain leaderboard: each
domain has its own workload and y-axis. Workloads are deterministic synthetic
inputs. Three sizes and repeated fresh-process measurements are recorded.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import statistics
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PYTHON = sys.executable

# Each entry supplies three bounded workload sizes and the benchmark's
# elapsed-time field. Values are intentionally independent across domains.
SPECS: dict[str, dict[str, Any]] = {
    "molecular": {"script":"services/molecular/benchmarks/graph_benchmark.py","sizes":[1000,5000,10000],"arg":"--atoms","time":"combined"},
    "structure": {"script":"services/structure/benchmarks/structure_benchmark.py","sizes":[100,500,1000],"arg":"--atoms","time":"elapsed_seconds"},
    "genomics": {"script":"services/genomics/benchmarks/genomics_benchmark.py","sizes":[10,50,100],"arg":"--contigs","extra":["--bases-per-contig","1000"],"time":"elapsed_seconds"},
    "simulation": {"script":"services/simulation/benchmarks/simulation_benchmark.py","sizes":[1000,5000,10000],"arg":"--samples","time":"seconds"},
    "dna_rna": {"script":"services/dna-rna/benchmarks/dna_rna_benchmark.py","sizes":[40,80,120],"arg":"--length","time":"seconds"},
    "kinetics": {"script":"services/kinetics/benchmarks/kinetics_benchmark.py","sizes":[100,1000,5000],"arg":"--steps","time":"elapsed_seconds"},
    "omics": {"script":"services/omics/benchmarks/omics_benchmark.py","sizes":[100,500,1000],"arg":"--features","extra":["--samples","12"],"time":"elapsed_seconds"},
    "phylogeny": {"script":"services/phylogeny/benchmarks/phylogeny_benchmark.py","sizes":[5,10,20],"arg":"--taxa","extra":["--sites","1000"],"time":"elapsed_seconds"},
    "pharmacogenomics": {"script":"services/pharmacogenomics/benchmarks/pharmacogenomics_benchmark.py","sizes":[10,50,100],"arg":"--calls","time":"elapsed_seconds"},
    "cohorts": {"script":"services/cohorts/benchmarks/cohorts_benchmark.py","sizes":[100,1000,5000],"arg":"--members","time":"elapsed_seconds"},
    "workflows": {"script":"services/workflows/benchmarks/workflows_benchmark.py","sizes":[10,25,50],"arg":"--steps","time":"elapsed_seconds"},
    "protein": {"script":"services/protein/benchmarks/protein_benchmark.py","sizes":[1000,5000,10000],"arg":"--residues","time":"elapsed_seconds"},
    "chemistry": {"script":"services/chemistry/benchmarks/chemistry_benchmark.py","sizes":[50,100,250],"arg":"--atoms","time":"elapsed_seconds"},
    "sequence": {"script":"services/sequence/benchmarks/sequence_benchmark.py","sizes":[100,500,1000],"arg":"--records","extra":["--bases-per-record","1000"],"time":"elapsed_seconds"},
}

# A fresh Python wrapper process measures the benchmark child's own ru_maxrss.
# On Linux ru_maxrss is KiB; the raw unit and platform are recorded explicitly.
RSS_WRAPPER = r"""
import json, resource, subprocess, sys
p = subprocess.run(sys.argv[1:], capture_output=True, text=True)
try:
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
except (AttributeError, OSError):
    rss = None
print(json.dumps({"returncode": p.returncode, "stdout": p.stdout,
                  "stderr": p.stderr, "child_peak_rss_raw": rss}))
sys.exit(p.returncode)
"""


def percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    position = (len(ordered) - 1) * fraction
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)


def elapsed_for(domain: str, payload: dict[str, Any]) -> float:
    if domain == "molecular":
        return float(payload["construction_seconds"]) + float(payload["connected_components_seconds"])
    return float(payload[SPECS[domain]["time"]])


def render_svg(summary: dict[str, Any], output: Path) -> None:
    width, height = 1400, 1000
    cols, rows = 2, 7
    cell_w, cell_h = width / cols, height / rows
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<text x="28" y="32" font-family="sans-serif" font-size="22" font-weight="bold">Molecularis A–N synthetic scaling profile</text>',
        '<text x="28" y="54" font-family="sans-serif" font-size="12" fill="#444">Median wall time; each panel has an independent y-axis. Error bars show Q1–Q3. Not a cross-domain ranking.</text>',
    ]
    for index, (domain, item) in enumerate(summary["domains"].items()):
        col, row = index % cols, index // cols
        x0, y0 = col * cell_w + 30, row * cell_h + 72
        plot_w, plot_h = cell_w - 75, cell_h - 112
        points = item["points"]
        max_y = max((p["median_seconds"] for p in points), default=1.0) or 1.0
        parts.append(f'<text x="{x0}" y="{y0-12}" font-family="sans-serif" font-size="15" font-weight="bold">{domain.replace("_"," ").title()}</text>')
        parts.append(f'<path d="M {x0} {y0+plot_h} H {x0+plot_w} M {x0} {y0} V {y0+plot_h}" stroke="#555" fill="none"/>')
        coords=[]
        for j,p in enumerate(points):
            px=x0 + (j/(max(1,len(points)-1)))*plot_w
            py=y0+plot_h-(p["median_seconds"]/max_y)*(plot_h*0.82)
            low=y0+plot_h-(p["q1_seconds"]/max_y)*(plot_h*0.82)
            high=y0+plot_h-(p["q3_seconds"]/max_y)*(plot_h*0.82)
            coords.append((px,py))
            parts.append(f'<path d="M {px:.1f} {low:.1f} V {high:.1f}" stroke="#444" stroke-width="2"/>')
            parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="#2563eb"/>')
            parts.append(f'<text x="{px:.1f}" y="{y0+plot_h+18}" text-anchor="middle" font-family="sans-serif" font-size="10">{p["size"]}</text>')
        if coords:
            path=" ".join(("M" if j==0 else "L")+f" {x:.1f} {y:.1f}" for j,(x,y) in enumerate(coords))
            parts.append(f'<path d="{path}" stroke="#2563eb" stroke-width="2" fill="none"/>')
    parts.append("</svg>")
    output.write_text("\n".join(parts)+"\n",encoding="utf-8")


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions",type=int,default=3)
    parser.add_argument("--output-dir",type=Path,default=Path("artifacts/publication-benchmarks/domain-suite"))
    args=parser.parse_args()
    if args.repetitions < 3 or args.repetitions > 20:
        parser.error("--repetitions must be 3..20")
    out=args.output_dir if args.output_dir.is_absolute() else ROOT/args.output_dir
    out.mkdir(parents=True,exist_ok=True)
    workload_hash=hashlib.sha256(json.dumps(SPECS,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    report: dict[str,Any]={
        "schema":"molecularis.domain-benchmark-suite.v1",
        "benchmark_id":"molecularis-a-n-synthetic-scaling-2026-12-03",
        "repository":"AssayFlux/Molecularis",
        "git_commit":subprocess.run(["git","rev-parse","HEAD"],cwd=ROOT,capture_output=True,text=True).stdout.strip() or None,
        "git_branch":subprocess.run(["git","branch","--show-current"],cwd=ROOT,capture_output=True,text=True).stdout.strip() or None,
        "started_at_utc":datetime.now(timezone.utc).isoformat(),
        "environment":{"python":sys.version,"platform":platform.platform(),"machine":platform.machine(),"processor":platform.processor(),"cpu_count":os.cpu_count(),"rss_metric":"child process ru_maxrss; raw platform unit recorded","rss_raw_unit":"KiB on Linux; bytes on macOS; null if unavailable"},
        "repetitions":args.repetitions,"warmups":1,"workload_spec_sha256":workload_hash,
        "workload_type":"deterministic synthetic engineering workloads; not biological truth sets",
        "domains":{},"failures":[]
    }
    for domain,spec in SPECS.items():
        script=ROOT/spec["script"]
        if not script.is_file():
            report["failures"].append({"domain":domain,"error":"benchmark script missing","path":spec["script"]})
            continue
        domain_result={"script":spec["script"],"points":[]}
        for size in spec["sizes"]:
            cmd=[PYTHON,str(script),spec["arg"],str(size),*spec.get("extra",[])]
            samples=[]
            for repetition in range(args.repetitions+1):
                wrapper=[PYTHON,"-c",RSS_WRAPPER,*cmd]
                process=subprocess.run(wrapper,cwd=ROOT,capture_output=True,text=True)
                if process.returncode:
                    report["failures"].append({"domain":domain,"size":size,"repetition":repetition,"exit_code":process.returncode,"stderr":process.stderr[-4000:]})
                    break
                try:
                    wrapped=json.loads(process.stdout)
                    payload=json.loads(wrapped["stdout"])
                    elapsed=elapsed_for(domain,payload)
                    if repetition>0:
                        samples.append({"elapsed_seconds":elapsed,"peak_rss_raw":wrapped.get("child_peak_rss_raw"),"payload":payload})
                except (ValueError,KeyError,TypeError) as exc:
                    report["failures"].append({"domain":domain,"size":size,"repetition":repetition,"error":str(exc),"stdout":process.stdout[-4000:]})
                    break
            if len(samples)==args.repetitions:
                times=[s["elapsed_seconds"] for s in samples]
                domain_result["points"].append({
                    "size":size,"repetitions":len(samples),
                    "median_seconds":statistics.median(times),
                    "q1_seconds":percentile(times,0.25),"q3_seconds":percentile(times,0.75),
                    "iqr_seconds":percentile(times,0.75)-percentile(times,0.25),
                    "stdev_seconds":statistics.stdev(times),
                    "min_seconds":min(times),"max_seconds":max(times),
                    "peak_rss_raw_max":max((s["peak_rss_raw"] for s in samples if s["peak_rss_raw"] is not None),default=None),
                    "raw_samples":samples,
                })
        report["domains"][domain]=domain_result
    report["finished_at_utc"]=datetime.now(timezone.utc).isoformat()
    report["overall_status"]="passed" if not report["failures"] and len(report["domains"])==len(SPECS) and all(len(v["points"])==3 for v in report["domains"].values()) else "failed"
    json_path=out/"domain-benchmark-suite.json"
    json_path.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    svg_path=out/"domain-benchmark-scaling.svg"
    render_svg(report,svg_path)
    print(json.dumps({"status":report["overall_status"],"domains":len(report["domains"]),"failures":len(report["failures"]),"json":str(json_path),"svg":str(svg_path),"workload_spec_sha256":workload_hash},indent=2))
    return 0 if report["overall_status"]=="passed" else 1


if __name__=="__main__":
    raise SystemExit(main())
