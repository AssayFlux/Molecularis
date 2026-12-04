# Zenodo deposit procedure — software-only release 0.1.0

**Scope:** archive the Molecularis software release only. No paper, preprint or manuscript is included. Scientific validation and future manuscripts are separate work.

**Current status:** 0.1.0 is published on GitHub. Version 0.1.0 is a documentation-refreshed archive candidate. No Zenodo record or DOI has been published. Never invent or claim a DOI before the Zenodo record is public.

## Deposit gates for 0.1.0

Do not publish until:
1. The exact 0.1.0 candidate commit is frozen.
2. Engine CI and independent reproduction pass on that commit.
3. The immutable `Software-v0.1.0` tag is created at that exact commit and both workflows pass on the tag.
4. The ZIP, wheel and sdist are from that tagged CI run; wheel and sdist include LICENSE and THIRD_PARTY_NOTICES.
5. The curated ZIP README, complete SHA256SUMS manifest and archive contents are inspected.
6. `pyproject.toml`, `CITATION.cff`, `.zenodo.json`, archive README, tag and release all agree on version 0.1.0.
7. Project-authored and included materials are cleared for the stated license. SBOM `NOASSERTION` fields are not legal clearance.

If a gate remains open, do not publish a DOI.

## Curated archive

The CI package-build job runs `scripts/publication/build_software_release_bundle.py`. It includes the version-matched wheel and sdist, LICENSE, THIRD_PARTY_NOTICES, CITATION.cff, .zenodo.json, publication documents, fixture provenance and SHA256SUMS. It excludes repository artwork, raw validation datasets and unrelated development files. The archive builder checks internal checksums and local README links. Download the archive only from the successful 0.1.0 candidate/tagged CI run; do not use an older 0.1.0 artifact.

## GitHub release sequence

1. Create immutable tag `Software-v0.1.0` at the exact passing candidate commit.
2. Verify Engine CI and independent reproducibility run and pass on the tag.
3. Create a separate GitHub Release titled `Molecularis 0.1.0`.
4. Attach the exact tagged-run curated ZIP, wheel and sdist. Publish the refreshed 0.1.0 archive only after verification.

## Manual Zenodo deposit

A user-authenticated Zenodo session is required to publish the record. The repository integration available here cannot create or publish a Zenodo record.

1. Sign in to Zenodo and create a new upload of type **Software**.
2. Upload the exact `molecularis-software-release-0.1.0.zip` from the successful tagged CI run.
3. Enter metadata consistent with `.zenodo.json` and `CITATION.cff`:
   - Title: Molecularis: A Modular Foundation for Reproducible Scientific Computing
   - Version: 0.1.0
   - Creator: Md Safarujjaman
   - ORCID: 0009-0003-0132-332X
   - Affiliation: Independent Researcher
   - License: Apache-2.0 for project-authored material, subject to rights review
   - Related identifier: https://github.com/AssayFlux/Molecularis, relation `isVersionOf`
4. Describe software functionality and bounded engineering evidence only. Do not claim broad biological, clinical, security or scientific validation.
5. Review the actual uploaded file, metadata, version and license before publishing.

## Verify DOI and archive

After publication:
1. Record the version-specific DOI, concept DOI and Zenodo record ID exactly as Zenodo displays them.
2. Open the public DOI landing page and verify title, creator, ORCID, affiliation, version, license, description and archive download.
3. Download the public archive and independently calculate SHA-256. Compare it with the original curated archive checksum.
4. Record the DOI URL, record ID, GitHub tag, release URL, commit SHA and checksum.
5. Update citation and README metadata only after DOI resolution and archive checksum verification.

## Boundaries

The current core artifacts do not bundle optional dependency code or native binaries. Exact optional dependency transitive/native license inspection remains open before any future monolithic bundle or blanket all-extras license claim. The SBOM's `NOASSERTION` fields are not legal clearance. Keep `scientific_validation: false`; manuscript, journal/preprint policy and broad scientific validation are separate future work.
