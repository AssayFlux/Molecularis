# Molecularis deep audit — 2026-12-04

## Scope and decision

This audit covers the software-only publication branch `Publication/Software/001`. The intended release is the Python workbench only. Manuscript, preprint, journal submission, broad scientific validation, clinical evaluation and P0 acceptance are deferred. No claim of general biological or clinical validity is made; CI metadata continues to set `scientific_validation: false`.

**Result:** engineering and package verification pass on checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`. Package artifacts are prepared and internally checksummed. No immutable GitHub/Zenodo release has been published.

## 1. Exact verification

- Engine CI [#47270044869](https://github.com/AssayFlux/Molecularis/actions/runs/47270044869): **14/14 jobs successful**.
- Independent Ubuntu 24.04 / Python 3.12 reproduction [#47270044826](https://github.com/AssayFlux/Molecularis/actions/runs/47270044826): successful on the same commit.
- Strict all-extras repository suite: **1,032 passed, zero skipped**.
- Focused A–N and analytic/reference checks: **162 passed** (145 domain checks + 17 reference checks; 15 suites total).
- Coverage: **83.3414%**.
- All seven optional-profile install/test jobs and `pip-audit --strict` steps passed.
- Core install and CLI smoke checks passed on Python 3.10, 3.11 and 3.12.
- Remote Node worker contract tests passed on Node 22.
- No known vulnerability finding was reported by strict pip-audit jobs at run time. This is not a license audit or security certification.

## 2. Package artifact inspection

Package build: workflow run #47270044869, artifact `molecularis-package-build`, ID `15810945996`.

| Artifact | Size | SHA-256 |
|---|---:|---|
| `molecularis-software-release-0.1.0.zip` | 789,127 bytes | `2001b3c60c3039270c3397e711acadbc2c36b8b8c10f13e952af54590c225887` |
| `molecularis_workbench-0.1.0-py3-none-any.whl` | 359,540 bytes | `ab9ac528824821bb69345671e9c941d485b504b60e77bd2fe8d0fef4d9f15eaf` |
| `molecularis_workbench-0.1.0.tar.gz` | 413,949 bytes | `03047fd43f282a13670189d4470f96cf086802c509241c0ff2a9e6928a1a799b` |

- Curated ZIP: 13 payload entries; 13/13 internal SHA256 entries verify; root README has no links to excluded artwork.
- Wheel: 116 entries; includes `LICENSE` and `THIRD_PARTY_NOTICES.md`.
- Source distribution: 233 entries; includes `LICENSE` and `THIRD_PARTY_NOTICES.md`; excludes raw PDB/PDBQT/FASTA fixtures and `Assets/`.
- Neither wheel nor sdist vendors optional scientific dependencies or native libraries.
- The curated ZIP excludes the repository logo/artwork, raw validation data and unrelated development material.

## 3. Evidence archive integrity

- All-optional evidence artifact ID `15811160960`: 25 uploaded files, **25/25** SHA256 manifest coverage and digest verification.
- Independent reproduction artifact ID `15810153143`: 14 uploaded files, **14/14** SHA256 manifest coverage and digest verification.
- Declared source-dependency SBOM artifact ID `15811480052`: 27 declared package records; no retired Android/Gradle/Kotlin toolchain entries. SPDX license conclusions remain `NOASSERTION`.
- Environment SBOM is a separate resolved-environment inventory; its license conclusions are not legal clearance.

Two evidence-integrity defects were found and fixed:
1. GitHub artifact upload strips the common `artifacts/` prefix, while earlier manifests recorded it. Both main and independent workflows now write archive-relative paths and verify exact file coverage before upload.
2. The main evidence manifest initially omitted six FASTA/sequence-alignment benchmark outputs. The workflow now hashes and uploads the complete evaluation and benchmark directories, then checks that the manifest covers every uploaded file except itself.

## 4. Rights and provenance

- The project owner confirmed rights/permission for Molecularis-authored contributions under the intended Apache-2.0 terms.
- The sole remaining `Assets/` file is `Molecularis Guilloche Logo.svg`. It has no external `href`, linked image, `<use>`, font face or embedded raster image; its CSS URL is an internal SVG fragment reference. Project-authored rights were confirmed by the owner.
- PDB 1CRN/1UBQ sequence references are documented as RCSB PDB CC0 1.0 source data, with attribution links.
- The 1IEP receptor/ligand PDBQT files are byte-for-byte copies of AutoDock Vina v1.2.7 commit `8eb40404f4f45608acb3b01427587ac049f27c1f`, under `example/basic_docking/solution/`. Git blob IDs match upstream exactly. Upstream license: Apache-2.0; underlying PDB 1IEP data: CC0 1.0. Source and hashes are recorded in `validation/fixtures/README.md` and `THIRD_PARTY_NOTICES.md`.
- Other molecular examples are project-authored illustrative fixtures; synthetic sequence/structure examples identify themselves as synthetic and make no biological-reference claim.
- Public dataset/ADMET catalogs are metadata-only, with no acquired data entries. No patient records, model weights or binary datasets were found in the repository file inventory.
- A targeted search for common private-key, GitHub-token, AWS-key, Slack-token and password-assignment patterns returned no matches. This limited search is not a substitute for GitHub secret scanning.

## 5. Documentation and workflow changes

- Replaced the long historical root README with a software-only overview, install/CLI instructions, optional extras, accurate limitations and current evidence.
- Corrected the last-commit badge to target `Publication/Software/001`.
- Added an archive-specific README and builder checks for excluded artwork, relative links, exact manifest coverage and payload hashes.
- Corrected evidence-manifest paths and expanded the main manifest to cover every uploaded benchmark/evaluation file.
- Added declared-dependency SBOM generation; removed the stale checked-in Android/Gradle/Kotlin SBOM.
- Added Node 22 tests for the separate remote worker.
- Marked older manuscript, paper-scope and pre-test documents as deferred/historical.
- Kept `CORE` separate; no merge or default-branch change was performed.

## 6. Remaining user-controlled publication actions

1. Change the GitHub repository description from its current medical/clinical wording to: “A modular Python scientific-computing workbench for reproducible computational biology and molecular-science workflows.”
2. **Resolved by author (2026-12-04):** keep `CORE` as the repository default branch. Keep `Publication/Software/001` separate; do not merge or replace either branch. The publication branch remains directly accessible by its branch URL.
3. After the remaining repository-description review and final documentation freeze, create the immutable `v0.1.0` tag on the publication branch and matching GitHub Release; run post-tag CI and attach the exact wheel, sdist and curated ZIP. Do not change the default branch or merge.
4. Manually deposit the curated software ZIP in Zenodo, verify the public archive/checksum and record the actual DOI. No Zenodo integration was found in the connected plugin directory.

The connected GitHub action set does not expose repository-description editing or tag/release creation. The author has explicitly retained `CORE` as default, so no default-branch change is required. No Zenodo connector is available. No tag, GitHub Release, Zenodo deposit or DOI has been created.

## 7. Release boundary

The current core wheel, sdist and curated ZIP do not bundle optional scientific dependencies; they remain pip extras installed separately under their own licenses. Their exact transitive/native license review remains an advisory follow-up and is required before bundling them or making a blanket all-extras Apache-2.0 claim. The core distribution's project-authored code and included notices are prepared under Apache-2.0.

**Final status: engineering/package verification passed; external repository settings and immutable publication remain outstanding.**