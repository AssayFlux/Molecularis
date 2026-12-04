# Molecularis software release status and preparation

**Scope:** software-only Python workbench release. No manuscript, preprint or journal submission is included. Scientific validation, clinical evaluation and domain-specific papers remain separate future work. CI metadata must continue to record `scientific_validation: false`.

## Repository and release identity

- Repository: https://github.com/AssayFlux/Molecularis
- Default branch: `CORE` (retain; do not merge the publication branch)
- Publication branch: `Publication/Software/001`
- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Affiliation: Independent Researcher
- Target release version: 0.1.0
- Current refreshed archive candidate: 0.1.0
- License: Apache-2.0 for project-authored material only; third-party components retain their own terms.

## Refreshed release 0.1.0 — candidate

The user intends to replace the existing GitHub release with a refreshed 0.1.0 archive. Rebuild and verify the ZIP, wheel, sdist and checksum manifest from the final candidate commit. Do not claim the replacement is published until the old release/tag is deliberately handled, the replacement tag points to the final commit and both workflows pass on that tag. The historical release asset checksum does not apply to the refreshed archive.

The code-level metrics (1,032 repository tests, zero skips; 162 focused A–N/reference checks; 83.34% coverage) belong to code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`, not the documentation-only release commit.

## Refreshed archive 0.1.0 — in preparation

Version 0.1.0 is a refreshed software archive using the requested version identity. Package metadata, citation metadata and publication documents are normalized to 0.1.0. This is not a new scientific functionality release and makes no new scientific or biological validation claim.

Before calling 0.1.0 released:
1. Wait for Engine CI and independent reproduction on the final 0.1.0 candidate commit; both must pass.
2. Download the curated ZIP, wheel, sdist and evidence from that exact run. Verify the archive's complete SHA256SUMS manifest.
3. After the superseded GitHub release/tag is removed by the repository owner, create `Software-v0.1.0` at the exact final candidate commit.
4. Verify both workflows run successfully on the new tag.
5. Create a separate GitHub Release titled `Molecularis 0.1.0` and attach the exact tagged-run ZIP, wheel and sdist.
6. Only then make the manual Zenodo deposit for 0.1.0, verify the public archive and checksum, and record the actual DOI.

## Legacy tag clarification

The separate legacy tag `v0.1.0` remains at CORE commit `67cba00051aafbc21d026c20ef90eb681130474d`. It is not the software publication tag. Use `Software-v0.1.0` for the replacement software publication tag after the old tag has been removed. Do not delete or move the legacy CORE ref as part of this release replacement; remove it only after checking downstream dependencies and with a deliberate repository-owner decision.

## Zenodo and DOI

No Zenodo record or DOI has been published or verified. `.zenodo.json` and `CITATION.cff` are prepared for version 0.1.0, but a user-authenticated manual deposit and publication is still required. Never invent a DOI or claim a deposit before it is public.

## Rights, dependencies and evidence boundaries

- The core package has no mandatory runtime dependencies. Optional scientific packages are installed separately and are not bundled in the core wheel/sdist/curated ZIP.
- `THIRD_PARTY_NOTICES.md` and `DEPENDENCY_LICENSE_REVIEW.md` are technical inventories, not legal clearance. Exact optional dependency transitive/native license review remains open for any future bundled distribution.
- SBOM license fields `NOASSERTION` are not legal conclusions.
- The software evidence covers only stated tests, versions, fixtures and tolerances. It does not establish broad biological truth, clinical validity, diagnostic performance, security certification or superiority to specialist tools.
- Synthetic workloads and narrow public reference comparisons must not be described as general scientific validation.

## Documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [GitHub release notes — 0.1.0](GITHUB_RELEASE_NOTES_0.1.0.md)
3. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
4. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
5. [Fixture provenance](../../validation/fixtures/README.md)
6. [Curated archive README](SOFTWARE_ARCHIVE_README.md)
7. [Deep audit — 2026-12-04](DEEP_AUDIT_2026-12-04.md)
