# Zenodo DOI deposit procedure

**Status:** preparation guide only. Molecularis has not been deposited in Zenodo and has no DOI. Do not state that a DOI exists until Zenodo confirms publication and provides the record.

## Release gates before enabling publication

Do not create or publish a public software release until all of the following are true:

1. The author has confirmed ownership or permission for every source contribution and bundled material.
2. Third-party source, dependency, data, model-weight, example and external-adapter terms have been inventoried and reviewed. The current SPDX SBOM contains unresolved `NOASSERTION` entries; it is not a license-compatibility opinion.
3. The chosen outbound license is compatible with every included contribution and redistributed asset. The current repository metadata says Apache-2.0; that metadata alone does not establish rights.
4. The final manuscript claims, citations, tables, figures and dependency versions have been checked against the exact release candidate.
5. The exact release commit has passed the required CI and independent reproduction gates. A moving branch name is not a release identifier.
6. The release archive has been inspected for secrets, private data, accidental caches, local paths and files that should not be redistributed.

If any gate is open, keep the record private/unpublished and do not mint a public DOI.

## Connect GitHub to Zenodo

1. Sign in to the appropriate Zenodo service and authorize its GitHub integration.
2. In Zenodo's GitHub repository list, enable only `AssayFlux/Molecularis`.
3. Confirm that the connected repository is the intended public repository and that the integration can see the approved release.
4. Do not trigger a release merely to test the integration. Use a non-public test repository if a dry run is needed.

The integration is external to this repository. A checked-in `.zenodo.json` file does not connect an account, upload an archive or create a DOI.

## Prepare the immutable GitHub release

After all release gates pass:

1. Freeze the exact reviewed commit and create an immutable version tag following the project's approved versioning policy (for example, `v0.1.0` only if that version is actually approved).
2. Run CI against the tag and record the exact commit SHA, run URLs, environment and evidence-artifact checksums.
3. Create the GitHub Release from that tag. Attach only approved release assets; do not attach temporary CI artifacts as though they were permanent archival evidence.
4. Confirm Zenodo detects the release and creates a draft deposit. If it does not, inspect the repository integration settings before retrying; do not create duplicate deposits.

## Review the Zenodo draft

Compare the draft with `.zenodo.json`, `CITATION.cff` and the release tag:

- **Upload type:** Software.
- **Title:** Molecularis: A Modular Foundation for Reproducible Scientific Computing.
- **Version:** exact tagged version.
- **Creator:** Md Safarujjaman.
- **ORCID:** 0009-0003-0132-332X.
- **Affiliation:** Independent Researcher (author-confirmed).
- **License:** only the license cleared by the completed rights review.
- **Description:** accurately state the bounded engineering/reference evidence and limitations; preserve `scientific_validation: false` and do not imply general biological, clinical, security or journal validation.
- **Related identifier:** the GitHub repository/release URL with the appropriate relation.
- **Keywords:** scientific computing, computational biology, molecular science, reproducible research, software provenance and Python.

Inspect the actual archive file list and download/open the archive before publication. Check that it contains the intended source and documentation and excludes secrets, private data, irrelevant generated files and unlicensed material. Confirm that the release version, commit, license and metadata agree. Do not use the current Apache-2.0 metadata as a substitute for the rights review.

## Publish and verify the DOI

1. Publish the Zenodo deposit only after the draft review and release gates are complete.
2. Record the version-specific DOI and concept DOI exactly as Zenodo displays them. Never invent or pre-fill a DOI.
3. Open the public DOI landing page and verify title, authors, ORCID, affiliation, version, license, description, publication date and downloadable archive.
4. Download the archived file and independently calculate SHA-256. Record the digest, file size, DOI URL, Zenodo record ID, GitHub tag, release URL and commit SHA in the repository's release evidence.
5. Confirm the DOI resolves from a clean browser session and that the archive is the intended tagged source.
6. Update `CITATION.cff`, manuscript Availability section, README and release checklist with the real DOI and exact tag only after verification.
7. Run post-tag CI and confirm that the tagged source still passes. Keep the branch and CORE separate; do not merge them as part of publication preparation.

## Current Molecularis status

As of the current publication preparation, no immutable tag, GitHub Release, Zenodo deposit or DOI has been created. Third-party license/data/model rights review and the final citation-to-code audit remain open. Stage 7 is therefore partial. The latest previously verified branch-head runs are CI #948 and independent reproduction #39 on commit `8b2cd15007029493dceedbbc999f7da80cc3fb6a`; later documentation edits must not be described as tested until new runs confirm them.
