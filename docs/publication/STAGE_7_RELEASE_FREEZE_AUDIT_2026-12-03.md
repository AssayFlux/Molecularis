# Stage 7 release-freeze audit — 2026-12-03

## Result

**PARTIAL — current-head engineering CI and independent reproduction PASS; release, permanent archive, and rights clearance remain OPEN.**

No branch merge was performed. The active branches remain separate.

## Exact branch-head verification

| Branch | Exact head | CI run | Result |
|---|---|---:|---|
| `CORE` | `5853bb322f1cc5f0087e0799e8d932afc790a3c8` | [#925](https://github.com/AssayFlux/Molecularis/actions/runs/47115400657) | 6/6 jobs successful; strict repository evaluator: 1,035 passed; 162 focused A–N/reference checks passed; coverage 83.35% |
| `Publication/Software/001` last fully tested code/evidence head | `145900fb49d894b0bdea89630349546fb3e347e1` | [#933](https://github.com/AssayFlux/Molecularis/actions/runs/47115718762) | 6/6 jobs successful; strict repository evaluator: 1,032 passed; 162 focused A–N/reference checks passed; coverage 83.34% |
| `Publication/Software/001` independent runner | same commit | [#24](https://github.com/AssayFlux/Molecularis/actions/runs/47115718768) | completed successfully on the separate Ubuntu 24.04 / Python 3.12 workflow |
| `Publication/Software/001` documentation-refresh head | `cf5846e3f727dc0af7740dd71cad0b4d4a9daa87` | [#939](https://github.com/AssayFlux/Molecularis/actions/runs/47124326062), [#30](https://github.com/AssayFlux/Molecularis/actions/runs/47124326025) | both workflows triggered; verification pending at audit time |

The strict all-extras repository evaluator used `--require-no-skips` and passed on both branch heads. A separate baseline `python-engine` pytest invocation on the publication run reported 1,031 passed and one skipped because PyTorch was not installed in that baseline job; the full optional-adapter integration job installed the model profile and its strict 1,032-test evaluator passed. This distinction is recorded to avoid describing every individual job's raw pytest output as skip-free.

The six successful jobs on each previously tested branch head comprise the Python engine, optional sequence/model/genomics/chemistry profiles, and full optional scientific-adapter integration. The documentation-refresh head is a newer documentation-only commit; its CI and independent reproduction are pending and must pass before treating it as the final release candidate. The publication integration log also confirms 17 analytic/reference checks and all fourteen A–N service suites passed.

## Latest publication-run artifacts

| Artifact | ID | GitHub SHA-256 digest | Retention |
|---|---:|---|---|
| `molecularis-python-environment-sbom` | 15726056833 | `57abc926cc5f32d800224dedea2d1ca35f14234bf2d6b656e8bc6b1c95d28cd1` | expires 2027-03-03 |
| `molecularis-all-optional-evidence` | 15725942239 | `a953492d86d3d0a9216c9967658dc1a899b3ff616cd0fd05b1eb18d54f5740d4` | expires 2027-03-03 |
| `molecularis-independent-reproducibility-python312` | 15726896817 | `e7ca98786c9b5393f4872b6b00fe49ad17d4624638ca2cf2337f7d630f96f264` | expires 2027-03-03 |

These are temporary GitHub Actions artifacts, not a permanent archive. The three ZIPs were downloaded and verified in this audit. Each ZIP's SHA-256 matched the GitHub artifact digest. The all-optional evidence ZIP's 19/19 internal SHA-256 entries passed; the independent-runner ZIP's 14/14 entries passed. Both run-metadata files identify the exact publication commit `145900fb49d894b0bdea89630349546fb3e347e1`. These results belong to runs #933 and #24, not the historical #922/#924 runs.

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
| Independent second-environment reproduction | PASS | Run #24 completed successfully |
| Package version metadata | PRESENT, NOT APPROVED | `0.1.0` appears in `pyproject.toml` and `CITATION.cff` |
| Immutable `v0.1.0` tag | OPEN | No tag creation verified |
| GitHub Release | OPEN | Releases API currently returns an empty list |
| Persistent DOI archive | OPEN | No archive or DOI verified |
| Download and internal checksum verification of latest artifacts | OPEN | Only GitHub artifact digests verified in this audit |
| Third-party license/data/model rights review | OPEN | SBOM license metadata unresolved; bundled assets need provenance review |
| Post-tag CI and archive/source identity check | OPEN | Requires an approved tag and archive |

## Completion sequence

1. Confirm version `0.1.0` and exact candidate commit `145900fb49d894b0bdea89630349546fb3e347e1`.
2. Create immutable `v0.1.0` tag and GitHub Release only after that approval.
3. Deposit the exact tagged source and evidence bundle in a persistent archive, then record the DOI.
4. Download the archive and verify all internal checksums against the source evidence manifest.
5. Run CI against the immutable tag and prove the archive resolves to the same source commit.
6. Finish the third-party license/data/model rights review and update the manuscript/CITATION metadata with the tag, commit and DOI.
7. Complete author affiliation and target-journal-specific checks before submission.

**Do not mark Stage 7 complete until all applicable gates above are evidenced.** The current engineering test programme is green; that is not equivalent to a public release, permanent research archive, legal rights clearance, scientific validation or journal readiness.
