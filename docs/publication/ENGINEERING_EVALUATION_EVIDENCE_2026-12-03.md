# Engineering evaluation evidence — 2026-12-03

## User-reported Termux run

**Branch:** `publication/software-paper-prep`  
**Evaluated commit:** `eaa695aee892af1419c19266d6b3dc09bddb7079`  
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

- **Stage 4:** 17 analytic/reference checks are executable and passed in CI.
  Broader domain-specific parity and external reference datasets remain partial.
- **Stage 5:** biological truth-set validation remains pending. No dataset may be
  counted until source/version/license, fixture checksum, independently produced
  expected outputs, metrics and exclusions are documented and tests compare them.
- **Stage 6:** benchmark smoke and sequence-alignment comparison ran successfully.
  Full scaling curves, representative workload suites and process peak-RSS
  measurements remain partial.
- **Stage 7:** CI reports, environment SBOMs and hashes are archived. A second
  independent clean-room reproduction and immutable versioned release archive
  remain pending.

## Environment metadata still to attach for Termux

The exact Python patch version, package lock/freeze, Android build, device model,
CPU details and dirty-tree status should be captured from the original report or
a rerun. Do not infer them from this summary.

## Claim boundary

The evidence supports engineering test execution on the reported Termux
environment and successful all-extras CI on the two recorded Linux commits.
It does not establish independent biological validity, clinical performance,
security certification, regulatory compliance, or production readiness.
