> **Historical / deferred research note.** This document is retained for context and is not authoritative for the current software-only release. No manuscript, preprint or journal submission is in scope now. Use [the current software release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md) and [release preparation index](README.md) for current status.

# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — latest publication-candidate CI, independent reproduction and evidence checksums PASS; immutable release, permanent archive and rights clearance remain OPEN.**

No branch merge was performed. The active branches remain separate.

## Exact branch-head verification

| Branch | Exact head | CI run | Result |
|---|---|---:|---|
| `CORE` | `5853bb322f1cc5f0087e0799e8d932afc790a3c8` | [#925](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657) | 6/6 jobs successful; strict repository evaluator: 1,035 passed; 162 focused A–N/reference checks passed; coverage 83.35% |
| `Publication/Software/001` last fully tested code/evidence head | `145900fb49d894b0bdea89630349546fb3e347e1` | [#933](https://github.com/AssayFlux/Molecularis/actions/runs/47115718762) | 6/6 jobs successful; strict repository evaluator: 1,032 passed; 162 focused A–N/reference checks passed; coverage 83.34% |
| `Publication/Software/001` independent runner | same commit | [#24](https://github.com/AssayFlux/Molecularis/actions/runs/47115718768) | completed successfully on the separate Ubuntu 24.04 / Python 3.12 workflow |
| `Publication/Software/001` latest tested candidate | `f502a3dc06aa5eb135fec676d45b02c8c724b088` | [#942](https://github.com/AssayFlux/Molecularis/actions/runs/47129296414), [#33](https://github.com/AssayFlux/Molecularis/actions/runs/47129296442) | CI 6/6 jobs; 1,032 strict tests, zero skips; 162 focused checks; 83.34% coverage; independent Ubuntu 24.04 / Python 3.12 reproduction passed |

The strict all-extras repository evaluator used `--require-no-skips` and passed on the latest publication candidate with 1,032 tests and zero skips. The separate baseline `python-engine` pytest invocation reports one skip when PyTorch is absent from that baseline job; the full optional-adapter integration installs the model profile and the strict all-extras evaluator passes without skips. The latest candidate's integration log confirms 17 analytic/reference checks and all fourteen A–N service suites passed.

## Latest publication-run artifacts

| Artifact | ID | GitHub SHA-256 digest | Retention |
|---|---:|---|---|
| `molecularis-python-environment-sbom` | 15732967904 | `91bc78d5217c1f587de2552eb34c746d336a371d73a47d0666f4e6fdff19e32e` | expires 2027-03-03 |
| `molecularis-all-optional-evidence` | 15734453280 | `8e87b2a732b3c91489e0e3f442d3e694b730f6cf0fe2e2840dbd469f443052ee` | expires 2027-03-03 |
| `molecularis-independent-reproducibility-python312` | 15733473132 | `23d5dd9c88dd6acd485dbf31f0f268747651d61dc56a9ace265f554839e89803` | expires 2027-03-03 |

These are temporary GitHub Actions artifacts, not a permanent archive. All three ZIPs were downloaded. Their SHA-256 values match GitHub's artifact digests. The all-optional evidence ZIP's 19/19 internal SHA-256 entries passed; the independent-runner ZIP's 14/14 entries passed. Both run-metadata files identify exact publication candidate `f502a3dc06aa5eb135fec676d45b02c8c724b088` and set `scientific_validation: false`. The SBOM ZIP contains 1,310 packages; every declared and concluded license is `NOASSERTION`.

## Licensing and rights review

The checked-in source SBOM `sbom/source-dependencies.spdx.json` contains 29 package/toolchain entries: 28 declare `NOASSERTION`; Biopython has a custom `LicenseRef-Biopython-License-Agreement`. The downloaded run #933 runtime SBOM contains 1,310 installed Python distributions; all 1,310 have both `licenseDeclared` and `licenseConcluded` set to `NOASSERTION`. Its package metadata records a non-empty License/License-Expression hint for 1,268 entries, while 42 lack those hints; 28 entries expose an OSI license classifier. These are unverified package metadata hints, not a validated SPDX conclusion or compatibility review.

Still requiring human/legal review:
- identify exact licenses and notices for direct and transitive Python packages, native libraries, Android/Gradle/Kotlin components and toolchains used in distributed builds;
- inspect the Biopython license agreement and confirm the intended use/redistribution terms;
- identify provenance, license, attribution and redistribution rights for every bundled image, diagram, logo, sequence/structure fixture, dataset, model weight and example;
- confirm rights for external adapters and any downloaded scientific reference data;
- add/verify third-party notices and preserve required upstream attribution.

No compatibility or data-rights clearance is claimed.

## Manuscript and submission readiness

The manuscript remains a working draft, not submission-ready. It still needs:
1. a final citation-to-code/data/algorithm audit, including exact implementations, reference versions, and dataset identifiers;
2. author confirmation of the final affiliation wording (the draft currently says “Independent Researcher” as a placeholder);
3. a final cross-check of all claims, figures, tables and metrics against the tagged source release;
4. target-journal selection and current scope, author eligibility, fees, formatting, preprint and prior-publication policy checks.

The repository records Md Safarujjaman and ORCID `0009-0003-0132-332X` in `CITATION.cff` and the manuscript. This verifies repository metadata only; it does not verify an external ORCID account connection.

## Release and archive gates

| Gate | Status | Evidence |
|---|---|---|
| Latest CORE and publication branch-head CI | PASS | Runs #925 and #933, 6/6 jobs each |
| Independent second-environment reproduction | PASS | Run #33 completed successfully on the exact latest publication candidate |
| Package version metadata | PRESENT, NOT APPROVED | `0.1.0` appears in `pyproject.toml` and `CITATION.cff` |
| Immutable `v0.1.0` tag | OPEN | No tag creation verified |
| GitHub Release | OPEN | Releases API currently returns an empty list |
| Persistent DOI archive | OPEN | No archive or DOI verified |
| Download and internal checksum verification of latest artifacts | PASS | Run #942 evidence ZIP 19/19; run #33 independent ZIP 14/14; SBOM ZIP SHA-256 verified |
| Third-party license/data/model rights review | OPEN | SBOM license metadata unresolved; bundled assets need provenance review |
| Post-tag CI and archive/source identity check | OPEN | Requires an approved tag and archive |

## Completion sequence

1. Confirm version `0.1.0` and exact candidate commit `f502a3dc06aa5eb135fec676d45b02c8c724b088`; the latest CI and independent reproduction pass on this commit.
2. Create immutable `v0.1.0` tag and GitHub Release only after that approval.
3. Deposit the exact tagged source and evidence bundle in a persistent archive, then record the DOI.
4. Download the archive and verify all internal checksums against the source evidence manifest.
5. Run CI against the immutable tag and prove the archive resolves to the same source commit.
6. Finish the third-party license/data/model rights review and update the manuscript/CITATION metadata with the tag, commit and DOI.
7. Complete author affiliation and target-journal-specific checks before submission.

**Do not mark Stage 7 complete until all applicable gates above are evidenced.** The current engineering test programme is green; that is not equivalent to a public release, permanent research archive, legal rights clearance, scientific validation or journal readiness.

## DOI deposit preparation update

The repository now contains a Zenodo-compatible `.zenodo.json` metadata file and a deposit guide at `docs/publication/DOI_DEPOSIT_GUIDE.md`. These prepare metadata but do not create a DOI. The next operator step is to enable the repository in the owner's Zenodo GitHub integration, publish the approved immutable release after rights review, and verify the resulting archive DOI and downloaded archive checksums. The DOI must not be guessed or placed in `CITATION.cff` before Zenodo assigns it.
