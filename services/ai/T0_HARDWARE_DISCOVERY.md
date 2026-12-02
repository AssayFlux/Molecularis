# Agentics Molecularis T0 — Hardware Discovery

**Status:** Probe implementation added; target-machine scan and review are still pending.

## Purpose

T0 measures the actual execution environment before model size, batch size, precision, accelerator strategy or training duration are selected. It does not train a model and does not certify scientific performance.

## Run

From the repository root:

```bash
PYTHONPATH=python python -m molecularis.hardware_probe --output t0-hardware-report.json
```

Inventory only (no benchmark or PyTorch import):

```bash
PYTHONPATH=python python -m molecularis.hardware_probe --skip-benchmarks --skip-torch
```

The probe uses the Python standard library. PyTorch is detected only if already installed; it is never installed or downloaded. NVIDIA information is queried only when `nvidia-smi` is present. A small CUDA matrix-multiplication smoke benchmark runs only when an existing PyTorch installation reports CUDA available.

## Collected evidence

- OS/runtime and architecture; CPU model and logical core count.
- RAM total/available where the OS exposes it.
- Free bytes on working and temporary filesystems.
- NVIDIA device/driver summary when `nvidia-smi` is available.
- Existing PyTorch version, CUDA build/runtime availability and device memory.
- A bounded 250,000-iteration CPU loop and a 3.5 MiB temporary-file read/write probe.
- Optional bounded 256×256 CUDA matrix multiplication, only on a detected CUDA device.

## Safety and interpretation

- No network access, downloads, package installation, training, persistent benchmark files or arbitrary code execution.
- No hostname, username, serial number, MAC address or other machine-unique identifier is collected.
- Temporary storage data is removed automatically.
- Storage numbers are cache/filesystem-sensitive; the CPU loop is not a model throughput estimate.
- Missing GPU tooling is reported as unavailable, not as proof that no accelerator exists.
- Review the JSON locally before sharing it; environment metadata can still reveal system configuration.

## T0 exit checklist

1. Run the probe on the intended training machine(s).
2. Review CPU, RAM, GPU/VRAM, driver/CUDA/PyTorch, storage and benchmark results.
3. Record the target environment and constraints in the training decision.
4. Select a small, measurable model configuration only after reviewing the report.
5. Keep P0 institutional acceptance and per-dataset permission as separate hard gates; T0 completion does not authorize training.

**Current exit state:** Not complete until a real target-machine report has been generated and reviewed.
