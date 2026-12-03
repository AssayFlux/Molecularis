# Molecularis comparative benchmark protocol

## Scope

Molecularis is a multi-domain workbench, so one aggregate score against a single
competitor would be misleading. Comparisons must be task-specific, use identical
inputs and equivalent algorithm settings, and disclose hardware, software versions,
warm-up, repetitions, and limitations.

## First executable comparison: global pairwise alignment

The first benchmark compares:

- Molecularis native `needleman_wunsch` implementation.
- Biopython `PairwiseAligner` (a widely used scientific Python sequence toolkit).

Both use global Needleman–Wunsch alignment with the same linear-gap scoring:
match +2, mismatch -1, gap -2. The runner verifies score parity before timing.
It uses deterministic synthetic DNA sequences at configurable lengths, one warm-up,
and at least three timed repetitions; it reports median runtime and process peak RSS.

Run:

```bash
PYTHONPATH=python python scripts/publication/benchmark_sequence_alignment.py \
  --lengths 64,128,256,512 --repetitions 5
```

Outputs:

- `artifacts/publication-benchmarks/sequence-alignment-benchmark.json`
- `artifacts/publication-benchmarks/sequence-alignment-benchmark.svg`
- `artifacts/publication-benchmarks/sequence-alignment-memory.svg`

The SVG is a task-specific runtime chart, not a whole-product leaderboard. A second SVG reports Molecularis Python-managed peak allocations using tracemalloc; it excludes native C/C++ allocations and process baseline, so it is not total RSS or a fair native-library memory comparison. The JSON also records process `ru_maxrss` as a whole-process high-water mark (including interpreter baseline and all benchmark cases); it is not per-algorithm incremental RSS. For fair per-task RSS comparisons, run each workload in a fresh isolated process on the same OS and hardware.

For caller-supplied biological FASTA records, pass `--fasta path/to/pair.fasta --dataset-label "dataset name" --dataset-citation "DOI or accession"`. The runner uses the first two records, records the input SHA-256 and identifiers, and verifies alignment traceback reconstruction and score parity. Provenance and redistribution rights remain the caller's responsibility; a label or URL is not independently verified by the script. The native algorithm's configured cell ceiling still applies.
No benchmark values are pre-filled or fabricated; the graph is generated from
measurements on the machine that runs the script.

## Follow-on comparators

Add separate benchmark protocols only when workloads and semantics can be aligned:

| Molecularis area | Candidate established comparator | Required fairness condition |
|---|---|---|
| Sequence mapping | minimap2 or BWA | Same reference, reads, mapping mode and scoring; mapping is not global pairwise alignment |
| RNA folding | ViennaRNA | Same thermodynamic model, temperature, constraints and sequence |
| Molecular descriptors | RDKit | Treat as an adapter/backend parity test, not an independent competitor if Molecularis calls RDKit internally |
| BAM/CRAM access | htslib via pysam | Same indexed fixture, region and reference; compare decoded records and throughput |
| Kinetics ODE | SciPy `solve_ivp` | Same equations, tolerances, time grid and reference solution |

Do not combine unlike tasks into a pie chart or a single score. Prefer separate
runtime and quality charts per task. Report peak memory and quality/error metrics
when the comparator exposes them. Any published claim must cite the exact tool
version, input fixture hash, command, environment and raw JSON.

## Interpretation

This benchmark measures software runtime, score parity, traceback reconstruction, and Molecularis Python-managed peak allocation on synthetic inputs.
It does not establish biological accuracy, clinical utility, scientific validity,
or overall superiority. Independent datasets and expert review are required for
those claims.


## A–N synthetic scaling profile — 2026-12-03

The clean-checkout runner `scripts/publication/benchmark_domain_suite.py` provides an engineering-scaling profile for all fourteen A–N services. Each domain has three deterministic synthetic workload sizes, one warm-up and three timed fresh-process repetitions per size (42 workload points and 126 timed measurements). The raw JSON records median, Q1, Q3, IQR, standard deviation, minimum/maximum, per-child-process `ru_maxrss`, Python/platform, commit and workload-spec SHA-256. The SVG presents each domain with an independent axis and Q1–Q3 error bars; it is not a cross-domain ranking.

The process RSS value is the child process high-water mark and includes interpreter/import baseline; it is not incremental memory used only by the benchmarked operation. It is recorded separately from `tracemalloc` and must not be interpreted as native allocation attributable solely to the task.

The latest recorded historical CI runs passed the full suite; these are not current-head certification:
- CORE: [47101409106](https://github.com/AssayFlux/Molecularis/actions/runs/47091267027)
- Publication/Software/001: [47101546985](https://github.com/AssayFlux/Molecularis/actions/runs/47091286742)

The separate sequence comparator remains a negative result: Molecularis was approximately 57–74× slower than Biopython on CORE and 57–87× slower on the publication branch at the tested lengths. The scaling profile does not establish product-wide performance competitiveness or scientific validity.
