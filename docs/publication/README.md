# Molecularis software release status and preparation

**Scope:** software-only Python workbench release. No manuscript, preprint or journal submission is included. Scientific validation, clinical evaluation and domain-specific papers remain separate future work. CI metadata must continue to record `scientific_validation: false`.

## Repository and release identity

- Repository: https://github.com/AssayFlux/Molecularis
- Default branch: `CORE` (retain; do not merge the publication branch)
- Publication branch: `Publication/Software/001`
- Author: Md Safarujjaman
- ORCID: https://orcid.org/0009-0003-0132-332X
- Affiliation: Independent Researcher
- Published release: 0.1.0
- Current correction candidate: 0.1.1
- License: Apache-2.0 for project-authored material only; third-party components retain their own terms.

## Published release 0.1.0 — verified

- GitHub release: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0
- Immutable tag: `Software-v0.1.0`
- Tag target: `7451ef55952a44852fda24bd7cc43568948c7b7f`
- Attached asset: `molecularis-software-release-0.1.0.zip` (791,073 bytes)
- Asset SHA-256: `bc62f7f738aed72e35f542ea99beb7669aa035e72aa7a31c93db93c1c9d0c01e`
- Engine CI #47279275127: 14/14 jobs successful on the exact tagged commit.
- Independent reproduction #47279275075: successful on the exact tagged commit.

The code-level metrics (1,032 repository tests, zero skips; 162 focused A–N/reference checks; 83.34% coverage) belong to code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`, not the documentation-only release commit.

## Correction patch 0.1.1 — in preparation

Version 0.1.1 is a documentation and release-process correction: it reconciles stale pre-release statements with the published 0.1.0 release, updates the archive README and Zenodo instructions, and enables both CI workflows to run on `Software-v*` tags. No new scientific or biological validation is claimed.

Before calling 0.1.1 released:
1. Wait for Engine CI and independent reproduction on the final 0.1.1 candidate commit; both must pass.
2. Download the curated ZIP, wheel, sdist and evidence from that exact run. Verify the archive's complete SHA256SUMS manifest.
3. Create immutable tag `Software-v0.1.1` at the exact candidate commit. Do not move or replace `Software-v0.1.0`.
4. Verify both workflows run successfully on the new tag.
5. Create a separate GitHub Release titled `Molecularis 0.1.1` and attach the exact tagged-run ZIP, wheel and sdist.
6. Only then make the manual Zenodo deposit for 0.1.1, verify the public archive and checksum, and record the actual DOI.

## Legacy tag clarification

The separate legacy tag `v0.1.0` remains at CORE commit `67cba00051aafbc21d026c20ef90eb681130474d`. It is not the software publication tag. Use `Software-v0.1.0` for the published release and `Software-v0.1.1` for the next patch release. Do not delete or move the legacy ref as part of this documentation correction; remove it only after checking downstream dependencies and with a deliberate repository-owner decision.

## Zenodo and DOI

No Zenodo record or DOI has been published or verified. `.zenodo.json` and `CITATION.cff` are prepared for 0.1.1, but a user-authenticated manual deposit and publication is still required. Never invent a DOI or claim a deposit before it is public.

## Rights, dependencies and evidence boundaries

- The core package has no mandatory runtime dependencies. Optional scientific packages are installed separately and are not bundled in the core wheel/sdist/curated ZIP.
- `THIRD_PARTY_NOTICES.md` and `DEPENDENCY_LICENSE_REVIEW.md` are technical inventories, not legal clearance. Exact optional dependency transitive/native license review remains open for any future bundled distribution.
- SBOM license fields `NOASSERTION` are not legal conclusions.
- The software evidence covers only stated tests, versions, fixtures and tolerances. It does not establish broad biological truth, clinical validity, diagnostic performance, security certification or superiority to specialist tools.
- Synthetic workloads and narrow public reference comparisons must not be described as general scientific validation.

## Documents

1. [Software-only release checklist](RELEASE_AND_PREPRINT_CHECKLIST.md)
2. [GitHub release notes — 0.1.1](GITHUB_RELEASE_NOTES_0.1.1.md)
3. [Dependency license review](DEPENDENCY_LICENSE_REVIEW.md)
4. [Zenodo software archive guide](ZENODO_DOI_DEPOSIT_GUIDE.md)
5. [Fixture provenance](../../validation/fixtures/README.md)
6. [Curated archive README](SOFTWARE_ARCHIVE_README.md)
7. [Deep audit — 2026-12-04](DEEP_AUDIT_2026-12-04.md)
