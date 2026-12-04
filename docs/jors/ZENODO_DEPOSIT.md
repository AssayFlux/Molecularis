# Zenodo deposit — Molecularis 0.1.0

**DOI status:** The author confirms that https://doi.org/10.5281/zenodo.24818428 is the verified public Zenodo DOI for Molecularis 0.1.0. Do not mint a replacement DOI or modify the existing record.

## Checksum reconciliation — unresolved

Three archive identities must not be conflated:

| Item | Size | SHA-256 | Evidence |
|---|---:|---|---|
| Current GitHub `Software-v0.1.0` release ZIP | 790,598 bytes | `c1addb2f477b4e43a3a5bf5bf96a38520fbb585a1c8551c43a4a72969c4b6c34` | Live GitHub Releases API asset digest, checked 2026-12-04 |
| Historical checksum selected by the author | Not established in this check | `bc62f7f738aed72e35f542ea99beb7669aa035e72aa7a31c93db93c1c9d0c01e` | User identified this as the historical release ZIP checksum from older chat; it does not match the current GitHub API digest |
| ZIP uploaded in this conversation | 790,643 bytes | `f95582beb1dbffb77a315a90b4063a6a78daa0ffa8f5aeca595f75b434a88763` | Local inspection: valid ZIP, 15 members; not byte-identical to current GitHub release ZIP |

Current GitHub release:
- Tag: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0
- Asset: `molecularis-software-release-0.1.0.zip`
- Direct URL: https://github.com/AssayFlux/Molecularis/releases/download/Software-v0.1.0/molecularis-software-release-0.1.0.zip
- Published: 2026-12-04T06:31:08Z

**Do not replace the live GitHub API digest with the historical `bc62f7…` value without identifying the exact historical file to which it belongs.** The user-selected checksum is retained above as a historical reference, not silently discarded. The uploaded ZIP hash is also retained as a distinct artifact. None of these facts independently proves which exact bytes are stored in Zenodo.

## Remaining archive verification

1. Open the public Zenodo record for DOI `10.5281/zenodo.24818428`.
2. Confirm its title, creator, version, licence, publication date, filename and byte size.
3. Download the file directly from Zenodo and calculate SHA-256.
4. Compare the result with the exact intended source archive. If the intended Zenodo file is the current GitHub asset, its expected digest is `c1addb2f477b4e43a3a5bf5bf96a38520fbb585a1c8551c43a4a72969c4b6c34`.
5. If the downloaded Zenodo file instead matches `bc62f7f738aed72e35f542ea99beb7669aa035e72aa7a31c93db93c1c9d0c01e`, identify and document the corresponding historical archive/tag before making any equivalence claim.
6. Record the observed Zenodo filename, byte size, SHA-256 and retrieval date in this file and the readiness checklist.

Do not create a replacement deposit or overwrite the existing Zenodo record as part of checksum verification.

## Metadata

The adjacent `ZENODO_DEPOSIT_METADATA.json` is a proposed metadata record containing title, version, creator/ORCID, affiliation, description, Apache-2.0 licence, keywords, publication date and related identifiers. Verify it against the live public record; do not treat the proposal as evidence of current record contents.

## Checklist

- [x] Author confirms the public DOI.
- [x] DOI retained in manuscript, cover letter, README and `CITATION.cff`.
- [x] Current GitHub release asset digest checked against the live GitHub Releases API.
- [x] Historical author-selected checksum recorded separately.
- [x] Uploaded conversation ZIP hash recorded separately.
- [ ] Verify public Zenodo record metadata and deposited file listing.
- [ ] Download the Zenodo file and calculate its SHA-256.
- [ ] Identify which historical/current release artifact the Zenodo file matches.
- [ ] Record the result and update the manuscript/readiness package without changing the DOI.

