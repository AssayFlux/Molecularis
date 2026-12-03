# Historical evaluation note

This report preserves an earlier evaluation snapshot. For current branch identity, latest historical all-extras CI results, and release status, see [Deep Audit](DEEP_AUDIT_2026-12-03.md) and [Stage 3–7 completion evidence](STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md).

# Engineering evaluation evidence — 2026-12-03

## Latest verified source/test commit CI (2026-12-03)

This section records the latest measured source/test commits before the subsequent status-documentation-only commits. The two branches were checked independently; no merge was performed. The documentation-only commits require their own CI confirmation and are not represented as already green.

| Branch | Tested commit | CI run | Full all-extras suite | Focused A–N + analytic references | Coverage | Jobs |
|---|---|---|---:|---:|---:|---:|
| `publication/software-paper-prep` | `82320e31681d47d8a8f2f05ff6d310125e18c925` | [47083456503](https://github.com/AssayFlux/Molecularis/actions/runs/47083456503) | 1,030 passed · 0 skipped | 162 passed · 0 skipped | 83.34% | 6/6 passed |

The successful run includes clean Python 3.11 setup, all declared scientific adapters, dependency vulnerability audit, SPDX SBOM generation, registry/schema checks, Ruff, compilation, service benchmark smoke checks, focused reference evaluation, full repository evaluation with strict no-skip policy, coverage and the repeated sequence-alignment comparison. All six CI jobs completed successfully.

- All-optional evidence artifact ID: `15707432511` (retained until 2027-03-03)
- Environment SBOM artifact ID: `15707582045` (retained until 2027-03-03)

These are engineering results for the listed source/test commit and Linux/Python 3.11 environment. They do not establish general biological validity, clinical utility, or product-wide performance. The later documentation-only commits must pass their own CI before those newer heads are called verified.

## User-reported Termux run

**Branch at time of this historical evaluation:** `publication/software-paper-prep` (now named `Publication/Software/001`)  
**Evaluated commit:** `eaa695aee892af1419c19266d6b3dc09bddb7079` (historical; superseded by the later evidence summarized in `STAGE_3_7_COMPLETION_EVIDENCE_2026-12-03.md`)  
**Evaluation type:** engineering tests only  
**Scientific validation:** not performed

| Profile | Result |
|---|---|
| Focused A–N domains | 14/14 domains passed |
| Full repository suite | 981 passed, 0 failed, 13 skipped |
| Galaxy adapter tests | 13 passed |

Repository report:
- Path: `artifacts/publication-evaluation/repository-tests.json`
- SHA-256: `aa6c1c158014286b9fec85251ed04bfbbba680af10937520bc8e798d72d072fc`

Focused domain report:
- Path: `artifacts/publication-evaluation/domain-evaluation.json`
- SHA-256: `91b34d586987213e74a26e42cf242bd69765cc47c3b793c6198a18bf4dfaaf88`

The 13 skips were optional scientific packages not installed in that Termux
environment. Preserve the original JSON reports as primary evidence.

## GitHub Actions all-extras verification

Both maintained branches completed the full CI workflow successfully on
2026-12-03. Every job and every step in the all-optional integration job
completed with conclusion `success`.

| Branch | Commit | Workflow run |
|---|---|---|
| `CORE` | `c39d87f9a49ed5c308ecef333b297baf8b3af02a` | [47072286951](https://github.com/AssayFlux/Molecularis/actions/runs/47072286951) |
| `publication/software-paper-prep` | `238201b0d80c022708e690db3882e617a88f1b82` | [47072295081](https://github.com/AssayFlux/Molecularis/actions/runs/47072295081) |

For each branch the successful workflow included:
- clean Python 3.11 setup and installation of all declared scientific extras;
- import assertions for Biopython, Biotite, Parasail, pysam, PyTorch and RDKit;
- focused A–N and analytic reference evaluation with `--require-no-skips`;
- complete repository evaluation with `--require-no-skips`;
- pytest coverage XML/JSON generation;
- repeated sequence-alignment comparator benchmark and caller-supplied FASTA smoke test;
- upload of the reports, benchmark outputs and environment SBOM.

The workflow artifacts are retained by GitHub through 2027-03-03:
- CORE all-optional evidence artifact ID: `15702572667`
- CORE environment SBOM artifact ID: `15703535662`
- publication all-optional evidence artifact ID: `15701489944`
- publication environment SBOM artifact ID: `15700694544`

Artifact SHA-256 digests:
- CORE all-optional: `073f48b1e286b94dc4cce0503bef759ef5c6a2212240c54204c6f749fbc0cf70`
- CORE SBOM: `7c6eac0b0dd5d67826099bb81e781220fd2c033e9ffd73a8e1460e116dde924d`
- publication all-optional: `05eba710f4cdfa1e40e92e2710a64a62032ff4e7db083ba29c10c7691c3b78f6`
- publication SBOM: `f0ee134050dd9a05c99ef3f65d5a8d210f70517ec98e8d40819f1d4faa10ee17`

These workflow results establish that the configured engineering and optional
adapter tests passed on the recorded Linux/Python 3.11 CI environments. They do
not establish that every scientific model is biologically accurate.

## Remaining stage gates — do not mark as passed

- **Stage 3:** A–N service suites and the strict all-extras full-suite gate pass. The publication branch also has owner-reported Termux sequence and kinetics demonstrations, but their raw JSON outputs are not in the repository evidence archive; CORE has not yet recorded the same two demonstrations on its branch head. Therefore the publication-grade end-to-end gate remains partial.
- **Stage 4:** analytic checks and selected independent comparisons are executable and passed in CI, including pinned Biopython, RDKit and Biotite comparisons. The stage remains partial until every algorithmic claim in the manuscript is mapped to exact reference semantics, fixtures, parameters and tolerances.
- **Stage 5:** a protein truth-set sub-scope is demonstrated on two pinned PDB SEQRES records (exact sequence/hash, sequence length and molecular mass against Biopython within 0.05 Da). The full A–N truth-set gate remains partial; other domains are not independently validated.
- **Stage 6:** the sequence-alignment benchmark ran with repeated measurements at four input sizes. Molecularis remains approximately 56–80× slower than Biopython in this synthetic task. Cross-domain scaling, isolated per-task RSS and broader representative workloads remain incomplete; do not claim performance-competitive status.
- **Stage 7:** current CI reports and environment SBOMs are archived as GitHub Actions artifacts. A second independent clean-room reproduction, clean-tree release proof, immutable versioned tag and persistent DOI/release evidence archive remain pending.

## Environment metadata still to attach for Termux

The exact Python patch version, package lock/freeze, Android build, device model,
CPU details and dirty-tree status should be captured from the original report or
a rerun. Do not infer them from this summary.

## Claim boundary

The evidence supports engineering test execution on the reported Termux
environment and successful all-extras CI on the two recorded Linux commits.
It does not establish independent biological validity, clinical performance,
security certification, regulatory compliance, or production readiness.
