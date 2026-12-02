"""Local, bounded hardware/runtime discovery for Agentics Molecularis.

The probe performs no network access, package installation, or training.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _memory_bytes() -> dict[str, int | None]:
    result: dict[str, int | None] = {"total": None, "available": None}
    meminfo = Path("/proc/meminfo")
    if meminfo.is_file():
        values: dict[str, int] = {}
        for line in meminfo.read_text(encoding="utf-8").splitlines():
            key, _, raw = line.partition(":")
            parts = raw.strip().split()
            if parts and parts[0].isdigit():
                values[key] = int(parts[0]) * (1024 if len(parts) > 1 and parts[1] == "kB" else 1)
        result["total"] = values.get("MemTotal")
        result["available"] = values.get("MemAvailable")
    else:
        try:
            page_size = os.sysconf("SC_PAGE_SIZE")
            result["total"] = int(os.sysconf("SC_PHYS_PAGES") * page_size)
            result["available"] = int(os.sysconf("SC_AVPHYS_PAGES") * page_size)
        except (ValueError, OSError, AttributeError):
            pass
    return result


def _cpu_model() -> str | None:
    path = Path("/proc/cpuinfo")
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.lower().startswith(("model name", "hardware")):
                return line.split(":", 1)[-1].strip()
    return platform.processor() or None


def _disk_free(path: Path) -> int | None:
    try:
        return shutil.disk_usage(path).free
    except OSError:
        return None


def _nvidia_smi() -> dict[str, Any]:
    executable = shutil.which("nvidia-smi")
    if not executable:
        return {"available": False, "reason": "nvidia-smi not found"}
    try:
        completed = subprocess.run(
            [executable, "--query-gpu=name,memory.total,driver_version",
             "--format=csv,noheader,nounits"],
            check=False, capture_output=True, text=True, timeout=5,
        )
        if completed.returncode != 0:
            return {"available": False, "reason": "nvidia-smi query failed"}
        devices = []
        for line in completed.stdout.splitlines():
            fields = [part.strip() for part in line.split(",")]
            if len(fields) == 3:
                devices.append({"name": fields[0], "memory_total_mib": fields[1],
                                "driver_version": fields[2]})
        return {"available": bool(devices), "devices": devices}
    except (OSError, subprocess.TimeoutExpired):
        return {"available": False, "reason": "nvidia-smi unavailable or timed out"}


def _torch_info(run_gpu_benchmark: bool) -> dict[str, Any]:
    try:
        import torch  # type: ignore[import-not-found]
    except Exception as exc:  # optional dependency; retain probe availability
        return {"installed": False, "reason": type(exc).__name__}
    info: dict[str, Any] = {
        "installed": True,
        "version": str(torch.__version__),
        "cuda_build": getattr(torch.version, "cuda", None),
        "cuda_available": bool(torch.cuda.is_available()),
        "device_count": int(torch.cuda.device_count()) if torch.cuda.is_available() else 0,
    }
    if info["cuda_available"]:
        info["devices"] = [
            {"index": index, "name": torch.cuda.get_device_name(index),
             "memory_total_bytes": int(torch.cuda.get_device_properties(index).total_memory)}
            for index in range(info["device_count"])
        ]
        if run_gpu_benchmark:
            try:
                device = torch.device("cuda:0")
                left = torch.randn((256, 256), device=device)
                right = torch.randn((256, 256), device=device)
                for _ in range(2):
                    torch.matmul(left, right)
                torch.cuda.synchronize()
                started = time.perf_counter()
                for _ in range(5):
                    torch.matmul(left, right)
                torch.cuda.synchronize()
                info["bounded_matmul_256_mean_ms"] = round(
                    (time.perf_counter() - started) * 1000 / 5, 3
                )
                del left, right
                torch.cuda.empty_cache()
            except Exception as exc:
                info["gpu_benchmark_error"] = type(exc).__name__
    return info


def _benchmarks(directory: Path) -> dict[str, Any]:
    start = time.perf_counter()
    accumulator = 0
    for index in range(250_000):
        accumulator = (accumulator + index * 31) % 1_000_003
    elapsed = time.perf_counter() - start

    payload = b"Molecularis-T0" * (256 * 1024)  # 3.5 MiB, bounded temporary write
    write_seconds: float | None = None
    read_seconds: float | None = None
    try:
        with tempfile.NamedTemporaryFile(prefix="molecularis-t0-", dir=directory) as handle:
            started = time.perf_counter()
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
            write_seconds = time.perf_counter() - started
            handle.seek(0)
            started = time.perf_counter()
            read_back = handle.read()
            read_seconds = time.perf_counter() - started
            if read_back != payload:
                raise OSError("temporary storage read-back mismatch")
    except OSError as exc:
        return {"cpu_integer_loop": {"iterations": 250_000, "seconds": round(elapsed, 6),
                                     "operations_per_second": round(250_000 / elapsed, 2),
                                     "checksum": accumulator},
                "storage": {"error": type(exc).__name__}}
    size = len(payload)
    return {
        "cpu_integer_loop": {"iterations": 250_000, "seconds": round(elapsed, 6),
                             "iterations_per_second": round(250_000 / elapsed, 2),
                             "checksum": accumulator},
        "storage": {
            "bytes": size,
            "write_mib_per_second": round(size / 1024**2 / write_seconds, 2) if write_seconds else None,
            "read_mib_per_second": round(size / 1024**2 / read_seconds, 2) if read_seconds else None,
            "method": "temporary file with fsync; filesystem/cache dependent",
        },
    }


def collect_hardware_report(*, benchmarks: bool = True, include_torch: bool = True) -> dict[str, Any]:
    """Collect a privacy-conscious local inventory and bounded benchmark report."""
    cwd = Path.cwd()
    report: dict[str, Any] = {
        "schema_version": "1.0",
        "probe": "Agentics Molecularis T0",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "privacy": "No hostname, usernames, serial numbers, MAC addresses or network calls collected.",
        "runtime": {
            "os": platform.system(), "os_release": platform.release(),
            "architecture": platform.machine(), "python": sys.version.split()[0],
            "python_implementation": platform.python_implementation(),
        },
        "cpu": {"model": _cpu_model(), "logical_cores": os.cpu_count()},
        "memory": _memory_bytes(),
        "storage": {"working_directory_free_bytes": _disk_free(cwd),
                    "temporary_directory_free_bytes": _disk_free(Path(tempfile.gettempdir()))},
        "gpu": {"nvidia_smi": _nvidia_smi(),
                "pytorch": _torch_info(benchmarks) if include_torch else {"checked": False}},
        "benchmarks": _benchmarks(Path(tempfile.gettempdir())) if benchmarks else {"skipped": True},
        "interpretation": [
            "This is a local inventory, not a hardware certification.",
            "Storage throughput is a short filesystem/cache-sensitive probe, not a sustained disk benchmark.",
            "The CPU loop is a reproducible smoke benchmark, not a model-training throughput estimate.",
            "GPU availability is not inferred from a device name alone; inspect CUDA runtime status.",
            "No training, model download, package installation or network access is performed.",
        ],
    }
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the local Agentics Molecularis T0 hardware probe.")
    parser.add_argument("--output", type=Path, help="Optional path for a JSON report.")
    parser.add_argument("--skip-benchmarks", action="store_true", help="Collect inventory only.")
    parser.add_argument("--skip-torch", action="store_true", help="Do not import optional PyTorch.")
    args = parser.parse_args(argv)
    report = collect_hardware_report(benchmarks=not args.skip_benchmarks,
                                     include_torch=not args.skip_torch)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"T0 report written: {args.output}")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
