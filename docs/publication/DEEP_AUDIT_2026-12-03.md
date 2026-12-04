> **Historical / deferred research note.** This document is retained for context and is not authoritative for the current software-only release. No manuscript, preprint or journal submission is in scope now. Use [the current software release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md) and [release preparation index](README.md) for current status.

# Molecularis deep repository and publication audit — 2026-12-03

## Executive result

**Current-head engineering verification: PASS on both active branches. Publication/release readiness: not complete (Stage 7 remains partial).**

This audit is based on the live GitHub repository state inspected on 2026-12-03. It separates historical CI evidence from the current branch heads and does not infer scientific validity from test success.

## 1. Repository and branch identity

- Repository: https://github.com/AssayFlux/Molecularis
- Default branch: `CORE`
- Active branches returned by GitHub: `CORE` and `Publication/Software/001`.
- The older documentation branch name `publication/software-paper-prep` is not in the current branch listing.
- A direct comparison of historical publication evidence commit `1cfa21f2153614a1599b32ecf3acc2fb3dd3890a` with the active `Publication/Software/001` branch reports the current branch **10 commits ahead and 0 behind**; the tested commit is an ancestor of the current branch. A direct comparison of CORE evidence commit `40342a3e58444b168650945cfba3b46d75b0c1d4` with `CORE` reports **9 commits ahead and 0 behind**. These are normal post-test commits, not divergent histories. No merge was performed.
- The CI workflow previously targeted the obsolete lowercase branch name. Its push and pull-request filters have now been corrected on both branches to target `CORE` and `Publication/Software/001`.

## 2. Author and citation metadata

- `CITATION.cff` now includes author **Md Safarujjaman** and ORCID **https://orcid.org/0009-0003-0132-332X** on both branches.
- Citation metadata retains software version `0.1.0` and Apache-2.0. This is package metadata, not proof of a tagged release.
- The manuscript draft now includes the ORCID. Its affiliation wording remains explicitly provisional and must be confirmed before submission.

## 3. Current-head CI evidence — both branches passed

| Active branch | Tested head commit | Workflow run | Full all-extras tests | Focused A–N + references | Coverage | Jobs |
|---|---|---:|---:|---:|---:|---:|
| CORE | `fa0862a2cf7d0597cc3ed271308a718df4092e73` | [47114222039](https://github.com/AssayFlux/Molecularis/actions/runs/47114222039) | 1,035 passed, 0 skipped | 162 passed | 83.35% | 6/6 passed |
| Publication/Software/001 | `4d89e35f10a7490029e89c6d8c23dc1a8d622877` | [47114147036](https://github.com/AssayFlux/Molecularis/actions/runs/47114147036) | 1,032 passed, 0 skipped | 162 passed | 83.34% | 6/6 passed |

Both runs passed all six jobs, including strict no-skip full-suite evaluation, the model/sequence/genomics/chemistry profiles, seven independent reference runners, three demonstrations, sequence benchmark, 14-domain scaling and evidence upload. Four Biotite parser warnings were retained in each run; no test failed or skipped in the all-extras evaluation.

The run metadata records the exact branch and commit, Python 3.11.18/Linux environment, and a clean tracked source tree before evidence generation. The metadata explicitly sets `scientific_validation: false`.

### Current evidence artifact identity

| Branch | Evidence artifact ID | Evidence ZIP SHA-256 | SBOM artifact ID | SBOM ZIP SHA-256 | SBOM packages |
|---|---:|---|---:|---|---:|
| CORE | 15725770355 | `72fc0b884f3b34d7b7f624ebf1a790f053ba13d4c4c73e09d00bb79c638f453c` | 15724655905 | `a35e6b3ebbe2d1f06c84c40eecd3afdb79afaeb55e50296066ae2cca0dd0d1df` | 1,311 |
| Publication/Software/001 | 15724203141 | `ce53bae7959045cc614b9e3d78a1640f96da55f97aeb6306fc71829dc302a574` | 15724660566 | `1198f483cb3b13877685ff0340bbedacd413f5ee999d5279c523b138b8767192` | 1,310 |

Both evidence ZIPs matched the GitHub SHA-256 digests and passed all 19 internal manifest entries with zero mismatches. Each contained seven of seven passing independent-reference reports and a 14-domain benchmark with 42 workload points and zero failures. Both SBOMs parsed as SPDX-2.3. Actions artifacts expire 2027-03-03; they are not permanent archives.

## 4. Seven-stage evidence boundary

- **Stages 1–3:** the historical all-extras CI and A–N integration evidence passed for the exact tested commits, including zero skips in the full suites and the documented demonstrations/handoffs.
- **Stage 4:** 17 analytic/reference checks and seven independent reference runners passed for the explicitly mapped algorithms, fixtures, semantics and tolerances only.
- **Stage 5:** the biological truth-set claim is restricted to two PDB SEQRES records: 1CRN chain A (46 residues) and 1UBQ chain A (76 residues), with sequence/hash/length checks and molecular-mass agreement within 0.05 Da. No broader biological or clinical validation is established.
- **Stage 6:** bounded synthetic scaling covered 14 domains, three workload sizes and three timed repetitions per point. Sequence alignment remains substantially slower than Biopython in the measured workloads; no performance-superiority claim is supported.
- **Stage 7:** **PARTIAL**. Commit-pinned CI artifacts exist, but the release/archive/reproducibility acceptance gate is not closed.

## 5. Remaining release blockers

1. **Latest fully audited CI:** PASS on CORE run #924 and Publication/Software/001 run #922, with 6/6 jobs passing on each.
2. **Release approval:** select and approve the version/tag and exact release-candidate commit after current-head CI passes. Do not guess a version or tag.
3. **Immutable tag and GitHub release:** neither is present in the audited repository state. The available connected GitHub actions expose repository reads and source commits but not tag creation, release creation or workflow dispatch; these operations cannot be performed through the current connection.
4. **Persistent archive and DOI:** no DOI archive has been created. Plugin discovery did not surface an available Zenodo/archive integration or upload action.
5. **Archive integrity:** after depositing the source and evidence bundle, download it and verify all internal SHA-256 manifest entries; record the DOI and archive checksum.
6. **Independent second environment:** PASS. Separate Ubuntu 24.04 / Python 3.12.16 clean-runner workflow [#16](https://github.com/AssayFlux/Molecularis/actions/runs/47114147044) reproduced 1,032 tests, 15 focused suites, seven reference scripts and three demos; all 14 evidence checksums passed.
7. **Post-tag verification:** run CI against the immutable tag and confirm the archived source matches the tag commit.
8. **Manuscript completion:** primary method/data/software citations have been added. Final citation audit, affiliation confirmation, journal-specific formatting, figures/tables and claim-to-release checks remain.
9. **Rights and submission review:** complete Apache-2.0 and third-party license/data/model review, then check the chosen journal/preprint server's current scope, author requirements, fees and prior-publication policy. The current SPDX SBOM records `NOASSERTION` for all 1,310/1,311 packages, so it is an inventory, not a license-compatibility clearance.

## 6. Other project acceptance boundaries

- P0 platform acceptance remains **NOT ACCEPTED / OPEN**. Engineering controls in CI are not a security certification or institutional approval.
- P5 remains outside Paper 01 claims: no dataset bytes have been acquired/ingested and no real training run is claimed.
- The two-record protein check must not be generalized to all Protein features or other A–N domains.
- Synthetic benchmark results do not establish real-world workload performance.
- No journal submission, peer review, acceptance or publication is established by these repository tests.

## 7. Actions completed during this audit

- Added the confirmed ORCID to `CITATION.cff` on both active branches.
- Added the ORCID to the manuscript author metadata and removed the unsupported AssayFlux-as-affiliation wording, leaving affiliation confirmation open.
- Added primary citations for workflow/provenance systems, Needleman–Wunsch, PDB and the 1CRN/1UBQ entries, Kabsch RMSD, neighbor-joining, negative-binomial count modelling, Michaelis–Menten kinetics, Biopython, SciPy, Biotite and RDKit. Final citation-to-implementation audit remains open.
- Corrected the CI branch filters on both branches to the actual active branch name.
- Updated the publication-package README to distinguish historical test evidence from current branch-head verification.
- Corrected the publication evaluation runner to distinguish tracked source edits from untracked CI evidence output, and added regression tests for both states. The correction passed the publication all-extras CI run #905; the latest all-extras run #908 also passed 6/6 jobs.
- Preserved branch separation; no merge, tag, release or DOI was fabricated.

## Final status

The repository has successful all-extras verification on CORE and Publication/Software/001, plus a passing independent Python 3.12 clean-runner reproduction. It is **not yet publication-ready or release-frozen**. Project metadata already declares version `0.1.0`, but the exact tag/release commit still requires approval; the remaining blockers are immutable tag/GitHub release, persistent DOI archive, third-party license/data rights review and post-tag CI.
