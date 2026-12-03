# Stage 3–7 verification evidence — 2026-12-03

This document records the current branch-head successful CI evidence after citation, workflow and documentation updates. See [Deep Audit](DEEP_AUDIT_2026-12-03.md) and [Stage 7 release-freeze audit](STAGE_7_RELEASE_FREEZE_AUDIT_2026-12-03.md).

## Historical tested commits and runs

| Snapshot | Tested commit | CI run | Full all-extras tests | Focused A–N + analytic/reference | Coverage |
|---|---|---|---:|---:|---:|
| CORE | `40342a3e58444b168650945cfba3b46d75b0c1d4` | [47101409106](https://github.com/AssayFlux/Molecularis/actions/runs/47101409106) | 1,033 passed, 0 skipped | 162 passed, 0 skipped | 83.35% |
| Publication-preparation historical snapshot | `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a` | [47101546985](https://github.com/AssayFlux/Molecularis/actions/runs/47101546985) | 1,030 passed, 0 skipped | 162 passed, 0 skipped | 83.34% |

Both runs completed all six jobs successfully. The focused result consists of 145 A–N service checks plus 17 analytic/reference checks. The workflow logs retain four warning notices per full-suite run; they are not failures.

The active branch names are `CORE` and `Publication/Software/001`. The lowercase branch name used in older documents is obsolete. The workflow filters target both active branches. Latest fully audited runs: CORE #924 at `fa0862a2cf7d0597cc3ed271308a718df4092e73` (1,035 tests, zero skips, 83.35% coverage, 6/6 jobs); Publication/Software/001 #922 at `4d89e35f10a7490029e89c6d8c23dc1a8d622877` (1,032 tests, zero skips, 83.34% coverage, 6/6 jobs). The independent Ubuntu 24.04 / Python 3.12.16 run #16 passed 1,032 tests, all 15 focused suites, seven references and three demos. No merge has been performed.

## Stage 3 — A–N integration and workflows

**Passed for the historical tested commits and declared engineering scope.**

- All fourteen A–N service suites passed.
- Full all-extras repository suites passed with zero skips.
- Clean-checkout Sequence and first-order Kinetics demonstrations completed and emitted hash-identified reports.
- Two typed, provenance-preserving handoffs passed: DNA/RNA (G) → Sequence (B), and Sequence (B) → Protein (E).
- The examples use synthetic records; the B→E protein payload is caller-supplied and is not evidence that Molecularis performs or validates translation.

## Stage 4 — Independent mathematical and algorithmic references

**Passed for the declared paper claim scope only.**

- 17 analytic/reference checks passed.
- Seven independent runners passed: Biopython genetic-code, structure and phylogeny comparisons; SciPy kinetics, NB2 and one-compartment oral PK comparisons; and RDKit molecular graph/SDF comparison.
- The results validate only the stated algorithms, semantics, fixtures and tolerances. They do not establish general biological validity or validate unsupported algorithms.

## Stage 5 — Biological truth-set validation

**Passed for the declared paper claim scope only.**

- Two pinned public PDB SEQRES records: 1CRN chain A (46 residues) and 1UBQ chain A (76 residues).
- Exact sequence, length and SHA-256 checks passed.
- Molecular-mass comparison against Biopython passed within the predeclared 0.05 Da tolerance.
- This does not validate all Protein features or the other A–N domains. No general biological or clinical accuracy claim is supported.

## Stage 6 — Performance, memory and scalability

**Passed as a bounded synthetic engineering-scaling profile.**

- All 14 A–N services; three workload sizes per service (42 points).
- One warm-up and three timed fresh-process repetitions per point (126 timed measurements per historical tested branch).
- Median, quartiles, IQR, standard deviation, min/max, per-child `ru_maxrss`, and separate Python `tracemalloc` reporting.
- Raw JSON and SVG emitted; workload specification SHA-256: `33b135a1ffdbdd168ea7741f0e0f385ecb57d0b7182630b698ddeb9697c52769`.
- The separate sequence-alignment comparison remains a negative result: Molecularis is substantially slower than Biopython on the tested synthetic task. No speed-superiority or product-wide performance claim is supported.

## Stage 7 — Reproducibility, provenance and release freeze

**Current-head reproducibility evidence is present; immutable release freeze is not complete.**

The current branch-head runs recorded clean GitHub checkouts, tracked-source-tree cleanliness before evidence generation, exact commit/branch/run metadata, Python 3.11.18 on Linux, resolved dependency freezes, installed-environment SBOMs, focused/full test reports, coverage, demo outputs, seven reference reports, raw benchmark JSON/SVG and SHA-256 manifests.

### Historical artifact identity and retention

| Active branch | Evidence artifact ID | ZIP SHA-256 | SBOM artifact ID | SBOM ZIP SHA-256 |
|---|---:|---|---:|---|
| CORE | 15725770355 | `72fc0b884f3b34d7b7f624ebf1a790f053ba13d4c4c73e09d00bb79c638f453c` | 15724655905 | `a35e6b3ebbe2d1f06c84c40eecd3afdb79afaeb55e50296066ae2cca0dd0d1df` |
| Publication/Software/001 | 15724203141 | `ce53bae7959045cc614b9e3d78a1640f96da55f97aeb6306fc71829dc302a574` | 15724660566 | `1198f483cb3b13877685ff0340bbedacd413f5ee999d5279c523b138b8767192` |

The latest CORE (#924) and Publication (#922) evidence ZIPs each passed their 19-entry internal manifests, seven reference reports and 14-domain benchmarks with zero failures; ZIP digests matched GitHub metadata. Independent Python 3.12 run #16 passed its separate 14-entry manifest. SPDX-2.3 SBOMs have 1,311 and 1,310 packages respectively, but every license field is `NOASSERTION`, so this is not a license-compatibility audit. Run metadata sets `scientific_validation: false`.

All listed Actions artifacts expire 2027-03-03. Their retention is temporary; they are not a persistent DOI archive.

### Outstanding release-freeze acceptance items

1. Latest all-extras CI: PASS on CORE run #924 and Publication/Software/001 run #922, 6/6 jobs each.
2. Independent second environment: PASS on Ubuntu 24.04 / Python 3.12.16, run #16.
2. Approved release-candidate commit and version number.
3. Immutable version tag and GitHub release.
4. Persistent archive / DOI and verification of every archived file against the internal SHA-256 manifest.
5. Independent second-environment rerun; GitHub-hosted Linux/Python 3.11.18 alone does not establish cross-environment reproducibility.
6. Post-tag CI and confirmation that the archive resolves to the exact tag commit.
7. Final manuscript citation with the approved version, tag, commit and DOI.

**Stage 7 remains PARTIAL.** The repository is not yet a permanently archived, tagged software release.

## Claim boundary and publication readiness

- Engineering verification: strong historical evidence for the defined tests and workflows.
- Algorithmic agreement: limited to the explicit Stage 4 reference matrix.
- Biological truth sets: limited to the two-record protein sequence/length/mass claim.
- Performance: bounded synthetic scaling passed, but sequence alignment is not performance-competitive against Biopython.
- Reproducibility: commit-pinned historical CI evidence exists; current-head reruns, immutable release and DOI archive are outstanding.
- Manuscript submission, peer review, journal acceptance and publication are not established by these software tests.


## Latest publication-candidate verification addendum — 2026-12-03

The latest publication branch candidate is `f502a3dc06aa5eb135fec676d45b02c8c724b088`. CI run [#942](https://github.com/AssayFlux/Molecularis/actions/runs/47129296414) completed successfully with all six jobs; the strict all-extras evaluator passed 1,032 tests with zero skips, 162 focused checks passed, and coverage was 83.34%. Independent Ubuntu 24.04 / Python 3.12 run [#33](https://github.com/AssayFlux/Molecularis/actions/runs/47129296442) passed on the same commit. The all-optional evidence artifact (ID 15734453280) has ZIP SHA-256 `8e87b2a732b3c91489e0e3f442d3e694b730f6cf0fe2e2840dbd469f443052ee` and 19/19 internal manifest entries verified. The independent artifact (ID 15733473132) has ZIP SHA-256 `23d5dd9c88dd6acd485dbf31f0f268747651d61dc56a9ace265f554839e89803` and 14/14 internal entries verified. Both run-metadata files set `scientific_validation: false`. The environment SBOM artifact (ID 15732967904) has ZIP SHA-256 `91bc78d5217c1f587de2552eb34c746d336a371d73a47d0666f4e6fdff19e32e` and lists 1,310 distributions with `NOASSERTION` for declared and concluded licenses. These CI artifacts expire 2027-03-03 and are not a permanent DOI archive.

The publication branch now contains `.zenodo.json` and a DOI deposit guide. Immutable tagging, GitHub Release publication, Zenodo deposit, post-tag CI, third-party license/data/model rights review, author affiliation confirmation and journal-specific policy checks remain open. Stage 7 remains PARTIAL.
