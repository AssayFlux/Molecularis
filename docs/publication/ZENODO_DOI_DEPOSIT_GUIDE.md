# Zenodo deposit procedure — software-only release

**Scope:** archive the Molecularis software release only. No paper, preprint or manuscript is included. Scientific validation and future manuscripts are separate later work.

**Status:** preparation guide only. No Zenodo deposit or DOI exists. Never invent or claim a DOI before Zenodo publishes the record.

## Release gates

Do not publish until:
1. The exact release commit and version are frozen.
2. Engine CI, all seven optional profiles, independent reproduction and package-build jobs pass on the same immutable tag.
3. The wheel, sdist and curated ZIP have been inspected; the wheel and sdist contain LICENSE and THIRD_PARTY_NOTICES.
4. Full repository material and third-party dependency rights/provenance have been reviewed. Environment SBOMs with `NOASSERTION` are not legal clearance.
5. The curated ZIP is rebuilt, its root README links are valid, every SHA256SUMS entry verifies, and the archive contains no secrets, private data, local paths or unlicensed material.
6. README, CITATION.cff, .zenodo.json, package metadata, version and release contents agree. Preserve `scientific_validation: false`.

If any gate remains open, do not publish the Zenodo record or create a public DOI.

## Curated archive

The CI package-build job runs `scripts/publication/build_software_release_bundle.py`. The verified checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c` built artifact `molecularis-package-build` (workflow run #47270044869, artifact ID 15810945996); the curated ZIP contains 13 payload entries and all 13 checksum entries verify. The archive contains:
- a purpose-written archive README;
- the version-matched wheel and source distribution;
- LICENSE, THIRD_PARTY_NOTICES, CITATION.cff and .zenodo.json;
- software-release checklist, dependency review, Zenodo procedure and fixture provenance notes;
- SHA256SUMS.

The bundle excludes the repository logo/artwork, raw PDB/PDBQT/FASTA fixtures and unrelated development files. Inspect the ZIP listing and verify every entry against SHA256SUMS before upload. Attach the wheel and sdist separately to the GitHub Release.

## Immutable GitHub release

After all gates pass:
1. Freeze the exact reviewed commit and create the approved immutable `v0.1.0` tag.
2. Run CI on the tag and retain run URLs, commit SHA and artifact checksums.
3. Create the GitHub Release from that tag.
4. Attach the exact wheel, sdist and curated software-only ZIP from the successful tagged CI run. Do not attach temporary test reports as permanent archives.

## Manual Zenodo deposit

Use a manual Zenodo software deposit for the curated ZIP rather than relying on GitHub integration to archive the entire repository.

1. Sign in to Zenodo and create a new upload of type **Software**.
2. Upload the exact `molecularis-software-release-<version>.zip` from the successful tagged CI run.
3. Enter metadata consistent with `.zenodo.json` and `CITATION.cff`:
   - Title: Molecularis: A Modular Foundation for Reproducible Scientific Computing
   - Version: exact immutable tag
   - Creator: Md Safarujjaman
   - ORCID: 0009-0003-0132-332X
   - Affiliation: Independent Researcher
   - License: Apache-2.0 only after project-authored and included materials are cleared
   - Related identifier: GitHub repository URL, relation `isVersionOf`
4. Describe software features and engineering evidence only. Do not claim broad biological, clinical, security or scientific validation.
5. Review the actual uploaded file, metadata, version and license before publishing.

## Verify the DOI and archive

1. Publish only after all gates are complete.
2. Record the version-specific DOI and concept DOI exactly as Zenodo displays them.
3. Open the public DOI landing page and verify title, creator, ORCID, affiliation, version, license, description and archive download.
4. Download the public archive and independently calculate SHA-256. Compare it with the original curated bundle checksum and record DOI URL, Zenodo record ID, GitHub tag, release URL and commit SHA.
5. Update CITATION.cff, README and release evidence only after DOI resolution and checksum verification.
6. Confirm post-tag CI remains successful. Keep CORE and the publication branch separate; do not merge them as part of release preparation.

## Current status

No immutable tag, GitHub Release, Zenodo deposit or DOI has been created. Repository description correction, default-branch decision, final immutable tag/GitHub Release and user-authenticated Zenodo publication remain outstanding. Exact optional dependency license review remains open for any future bundling; the current core artifacts do not bundle those dependencies. Manuscript, journal/preprint policy and broad scientific validation are deferred and are not software-only release gates.
