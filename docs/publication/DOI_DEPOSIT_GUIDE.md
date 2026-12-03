# DOI deposit guide — Molecularis

This file prepares the repository for a persistent software archive. It is not evidence that a DOI has been minted.

## Metadata prepared

- Zenodo metadata: `.zenodo.json`
- Software version declared by package metadata: `0.1.0`
- License declared by the repository: Apache-2.0
- Repository: https://github.com/AssayFlux/Molecularis
- Latest tested publication candidate at preparation time: `f502a3dc06aa5eb135fec676d45b02c8c724b088`
- CI: https://github.com/AssayFlux/Molecularis/actions/runs/47129296414
- Independent reproduction: https://github.com/AssayFlux/Molecularis/actions/runs/47129296442

## Required deposit sequence

1. Complete third-party dependency, data, model, image, diagram and external-adapter rights review. Do not publish an archive while redistribution rights are unknown.
2. Confirm that `0.1.0` is the intended first public software version and freeze the exact release-candidate commit after its CI and independent reproduction pass.
3. In the repository owner's Zenodo account, enable the GitHub integration and grant it access to `AssayFlux/Molecularis`.
4. Create the approved immutable `v0.1.0` GitHub tag and publish the matching GitHub Release. The Zenodo integration should archive the release; follow the current Zenodo interface and verify the deposit was created.
5. Confirm Zenodo imported the `.zenodo.json` metadata correctly, especially title, version, creator, ORCID, license and access rights.
6. Publish the Zenodo record. Record the DOI exactly as issued; do not construct or guess it.
7. Download the archived source ZIP and evidence bundle. Verify the archive commit/tag identity and every applicable SHA-256 manifest entry. Record the DOI, archive URL, version, tag, commit and checksums in the release audit.
8. Run the repository CI against the immutable tag and confirm that the archive resolves to the same commit.
9. Add the minted DOI to the final manuscript citation and, if desired, a subsequent repository metadata update. Do not alter the immutable tag after deposit.

## Current limitations

- No Zenodo deposit or DOI is currently verified.
- GitHub Actions evidence artifacts are temporary (retention currently through 2027-03-03); they are not substitutes for a persistent archive.
- The SBOM license fields remain `NOASSERTION`; a human rights/compatibility review is mandatory before redistribution.
- The repository's scientific validation flag is false. Passing tests must not be represented as broad scientific or clinical validation.
- Author affiliation and target journal/preprint policy still require author confirmation and current policy checks.
