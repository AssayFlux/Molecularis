# Zenodo DOI deposit procedure — software-only release

**Scope:** archive the Molecularis software release only. No paper/preprint is included. Scientific validation and future manuscripts are separate later work.

**Status:** preparation guide only. No Zenodo deposit or DOI exists. A DOI must never be invented or claimed before Zenodo publishes the record.

## Release gates

Do not publish until:
1. The exact release commit and version are frozen.
2. Engine CI, all seven isolated optional-extra profiles, independent reproduction and the package-build job pass on the same exact tag.
3. The built wheel and sdist have been inspected; the LICENSE and THIRD_PARTY_NOTICES are present in both distributions.
4. Source/asset rights, PDB fixture provenance, optional dependency notices and all included material have been reviewed. A CI environment SBOM with NOASSERTION fields is not legal clearance.
5. The curated software-only bundle is built, checksum-verified and inspected for secrets, private data, local paths, unrelated assets and unlicensed content.
6. The release README, citation metadata, version and package contents agree. Preserve `scientific_validation: false`.

If any gate remains open, do not publish the Zenodo record or create a public DOI.

## Build and inspect the curated archive

The CI package job runs `scripts/publication/build_software_release_bundle.py`. It creates `molecularis-software-release-<version>.zip` containing:
- the exact version-matched wheel and source distribution;
- README, LICENSE, THIRD_PARTY_NOTICES, CITATION.cff and .zenodo.json;
- the software-only release checklist, dependency inventory, Zenodo guide and fixture provenance note;
- a SHA256SUMS manifest.

The bundle intentionally excludes repository artwork, signature artwork, raw PDB/PDBQT/FASTA fixtures and unrelated development material. Inspect the ZIP listing and verify every entry against SHA256SUMS before upload. The wheel and sdist are separately attached to the GitHub Release.

## Create the immutable GitHub release

After every gate passes:
1. Freeze the exact reviewed commit and create the approved immutable version tag.
2. Run CI on the tag; retain run URLs, commit SHA and artifact checksums.
3. Create the GitHub Release from that tag.
4. Attach the exact wheel, sdist and curated software-only ZIP from the successful tagged CI run. Do not attach temporary test reports as permanent archives.

## Create the Zenodo deposit manually

Use a manual Zenodo software deposit for the curated ZIP rather than relying on the GitHub integration to archive the entire repository. The repository contains additional artwork and development/validation material that is intentionally excluded from the curated software-only archive.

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
4. Description must describe the software and engineering evidence only. Do not claim broad biological, clinical, security or scientific validation.
5. Review the actual uploaded file, metadata, version and license before publishing.

## Verify the DOI and archive

1. Publish only after the draft review and all gates are complete.
2. Record the version-specific DOI and concept DOI exactly as Zenodo displays them.
3. Open the public DOI landing page and verify title, creator, ORCID, affiliation, version, license, description and archive download.
4. Download the public archive and independently calculate SHA-256. Compare it with the original bundle checksum and record the DOI URL, Zenodo record ID, GitHub tag, release URL and commit SHA.
5. Update `CITATION.cff`, README and release evidence only after DOI resolution and checksum verification.
6. Confirm post-tag CI remains successful. Keep CORE and the publication branch separate; do not merge them as part of release preparation.

## Current status

No immutable tag, GitHub Release, Zenodo deposit or DOI has been created. Third-party rights review, final package/profile verification, final tag CI and user-authenticated Zenodo publication remain outstanding. Manuscript, journal/preprint policy and broad scientific validation are deferred and are not software-only release gates.


## Latest verified engineering checkpoint

The current branch checkpoint `ed091785edc4fd2c39e92ba581fceac8f9fb5d17` passed Engine CI [#47262221823](https://github.com/AssayFlux/Molecularis/actions/runs/47262221823) (13/13 jobs) and independent Ubuntu 24.04 / Python 3.12 reproduction [#47262221872](https://github.com/AssayFlux/Molecularis/actions/runs/47262221872). The package job built and smoke-tested the wheel/sdist and created the curated 13-entry software-only bundle. These are pre-tag branch checks; post-tag CI is still required.

The current remaining publication steps are full-repository asset/rights review, correcting the GitHub repository description, freezing the immutable tag, creating the GitHub Release, and user-authenticated manual Zenodo deposit/DOI verification. No DOI is currently claimed.
