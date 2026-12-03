# Stage 3–7 verification and Stage 7 release-freeze audit — 2026-12-03

This report records the latest independently executed branch-head CI evidence and the release-freeze audit. Branches are verified separately; no merge is implied.

## Exact branch-head evidence

| Branch | Tested commit | CI run | Full all-extras tests | Focused A–N + analytic/reference | Coverage |
|---|---|---|---:|---:|---:|
| CORE | `cef8e8e7c5fd4f166da91bbebb832f0cb294f5f3` | [47094867288](https://github.com/AssayFlux/Molecularis/actions/runs/47094867288) | 1,033 passed, 0 skipped | 162 passed, 0 skipped | 83% |
| publication/software-paper-prep | `dc19ee124035751c0a5e59fa2fb7965b44912f9d` | [47094888146](https://github.com/AssayFlux/Molecularis/actions/runs/47094888146) | 1,030 passed, 0 skipped | 162 passed, 0 skipped | 83% |

Both runs completed all six jobs successfully. The four warning notices in each full-suite run are retained in the workflow logs; they are not failures. The focused result consists of 145 A–N service checks plus 17 analytic/reference checks.

## Stage 3 — A–N integration and workflows

**Passed for the recorded engineering scope on both branch heads.**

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
- One warm-up and three timed fresh-process repetitions per point (126 timed measurements per branch).
- Median, quartiles, IQR, standard deviation, min/max, per-child `ru_maxrss`, and separate Python `tracemalloc` reporting.
- Raw JSON and SVG emitted; workload specification SHA-256: `33b135a1ffdbdd168ea7741f0e0f385ecb57d0b7182630b698ddeb9697c52769`.
- The separate sequence-alignment comparison remains a negative result: Molecularis is substantially slower than Biopython on the tested synthetic task. No speed-superiority or product-wide performance claim is supported.

## Stage 7 — Reproducibility, provenance and release freeze

**Reproducibility evidence is present; release freeze is not complete.**

Verified on each exact branch-head CI run:

- Clean GitHub checkout and tracked-source-tree cleanliness recorded before evidence generation.
- Exact repository, branch, commit and workflow run ID recorded.
- Python 3.11.18, Linux platform and resolved dependency freeze recorded.
- Installed-environment SBOM generated and uploaded separately.
- Focused/full test reports, coverage, demo outputs, seven reference reports, raw benchmark JSON/SVG and SHA-256 manifest generated.
- Workflow logs confirm all evidence-generation and upload steps succeeded.

### Artifact identity and retention

| Branch | Evidence artifact ID | ZIP SHA-256 | SBOM artifact ID | SBOM ZIP SHA-256 |
|---|---:|---|---:|---|
| CORE | 15713146068 | `b68c221ff37ebe26164fc0a00db97f7ed2399e503dfca0c9dbd7b3b9d8342461` | 15711228783 | `113952f9e40186fd2a00782d482844c28cdb28a4dd0b25a4eee1bf1f509b25a5` |
| publication/software-paper-prep | 15711149309 | `6e2cf8a621733348c226f7f4a6846c15c7b7fe9e961af686f309a647dc014379` | 15713425809 | `0bb309efbffde1380da3db73f76b9ea48c0e4b812242324a930258937de091a` |

All listed Actions artifacts are currently unexpired and have an expiry date of **2027-03-03**. Their retention is temporary; these artifacts are not a permanent archive or DOI. The four downloaded ZIPs passed CRC checks and their SHA-256 digests matched GitHub metadata. Both evidence archives passed all 19 internal manifest entries with zero mismatches; all seven independent reference reports passed, and the 14-domain benchmark JSON recorded zero failures. Both SBOM archives parsed as SPDX-2.3 with 1,310 package records. The run metadata sets `scientific_validation: false`.

### Outstanding release-freeze acceptance items

1. **Immutable version tag / GitHub release:** not created. The connected GitHub action set available in this session supports branch/commit/file operations but exposes no create-tag or create-release operation. The repository currently has no tags and no releases.
2. **Persistent archive / DOI:** not created. No DOI repository connection or archive upload operation is available in this session.
3. **Post-tag verification:** cannot run until a tag/release exists.
4. **Independent second-environment rerun:** the recorded CI runs are clean GitHub-hosted Linux/Python 3.11.18 checkouts; a separately provisioned second environment was not evidenced. Do not claim cross-environment reproducibility.
5. **Release approval and citation metadata:** final version number, release date, archive DOI and manuscript citation must be fixed against the approved release.

**Stage 7 status remains PARTIAL** until these items are satisfied. The repository is not yet a permanently archived, tagged software release.

## Claim boundary and publication readiness

- Engineering verification: strong, branch-head evidence for the defined tests and workflows.
- Algorithmic agreement: limited to the explicit Stage 4 reference matrix.
- Biological truth sets: limited to the two-record protein sequence/length/mass claim.
- Performance: bounded synthetic scaling passed, but sequence alignment is not performance-competitive against Biopython.
- Reproducibility: commit-pinned CI evidence exists; immutable release and DOI archive are outstanding.
- Manuscript submission, peer review, journal acceptance and publication are not established by these software tests.

## Canonical links

- [Stage 7 release-freeze audit](STAGE_7_RELEASE_FREEZE_AUDIT_2026-12-03.md)

- [CORE CI run 47094867288](https://github.com/AssayFlux/Molecularis/actions/runs/47094867288)
- [Publication CI run 47094888146](https://github.com/AssayFlux/Molecularis/actions/runs/47094888146)
- [Seven-stage strategy](SEVEN_STAGE_TEST_STRATEGY.md)
- [Scientific validation matrix](SCIENTIFIC_VALIDATION_MATRIX.md)
- [Release and preprint checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
