# Molecularis software-only release checklist

**Scope:** software-only Python workbench. No manuscript, preprint or journal submission is included. Broad biological/clinical validation, P0 acceptance, P5 model training and domain-specific papers are deferred. Preserve `scientific_validation: false`; do not imply biological, clinical, security or performance superiority.

## Refreshed release 0.1.0 — candidate

- [x] Author and ORCID metadata: Md Safarujjaman; 0009-0003-0132-332X; Independent Researcher.
- [x] Project-authored material intended for Apache-2.0; third-party terms remain separate.
- [x] Python >=3.10; no mandatory core runtime dependencies; optional scientific extras remain optional.
- [x] `CORE` remains the default branch; `Publication/Software/001` remains separate.
- [ ] User removes the superseded GitHub release and old software tag, if required.
- [ ] Create replacement tag `Software-v0.1.0` at the final refreshed candidate commit.
- [ ] Rebuild the 0.1.0 ZIP, wheel and sdist; verify all SHA256SUMS entries and record the new archive checksum.
- [x] Engine CI [#47279275127](https://github.com/AssayFlux/Molecularis/actions/runs/47279275127): 14/14 jobs successful on the tagged commit.
- [x] Independent Ubuntu 24.04 / Python 3.12 reproduction [#47279275075](https://github.com/AssayFlux/Molecularis/actions/runs/47279275075): successful on the same tagged commit.
- [x] ZIP's 13 payload checksum entries verified; no optional dependency code/native binaries are bundled in the core archive.

## Engineering evidence boundaries

- [x] Code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`: 1,032 repository tests passed, zero skips; 162 focused A–N/reference checks passed; 83.34% coverage.
- [x] These counts and coverage are attributed only to that code checkpoint, not the later documentation-only release commit.
- [x] Seven optional-profile install/test jobs and strict `pip-audit` checks passed in the final Engine CI.
- [x] Python 3.10, 3.11 and 3.12 core/CLI smoke checks and Node 22 worker contract checks passed.
- [x] Scientific/clinical validation is not claimed; run metadata explicitly records `scientific_validation: false`.

## Refreshed 0.1.0 archive — candidate

- [x] Bump package/citation/deposit metadata to 0.1.0.
- [x] Correct outdated pre-release wording in root README, publication index, checklist, archive README and Zenodo guide.
- [x] Clarify that `Software-v0.1.0` is the published software tag and the legacy `v0.1.0` tag points to CORE.
- [x] Add tag push triggers for `Software-v*` to Engine CI and independent reproducibility workflows.
- [ ] Confirm the 0.1.0 candidate commit and both branch CI workflows pass.
- [ ] Verify the 0.1.0 curated ZIP, wheel, sdist and all checksum manifests from that exact CI run.
- [ ] Create immutable `Software-v0.1.0` tag at the exact passing candidate commit; do not move 0.1.0.
- [ ] Verify Engine CI and independent reproduction both run and pass on the 0.1.0 tag.
- [ ] Publish a separate GitHub Release for 0.1.0 with the exact tagged-run ZIP, wheel and sdist.
- [ ] Make and verify the manual Zenodo deposit; record the actual public DOI only after it resolves.

## Rights, provenance and dependency review

- [x] Core wheel/sdist/curated ZIP do not intentionally bundle optional dependency code or native binaries.
- [x] Third-party fixture provenance is documented; curated archive excludes raw PDB/PDBQT/FASTA fixtures and repository artwork.
- [x] SBOM license values remain `NOASSERTION`; this is not legal clearance.
- [ ] Complete exact transitive/native license review before any future monolithic bundle or blanket all-extras license claim.
- [ ] Obtain qualified legal review if a redistribution, compatibility or attribution question remains uncertain.

## Legacy tag

The old `v0.1.0` ref resolves to CORE commit `67cba00051aafbc21d026c20ef90eb681130474d`. It is not the software release tag. The published software tag is `Software-v0.1.0`. Leave the legacy ref untouched until downstream dependencies have been checked and a deliberate owner decision is made.

## Explicitly deferred — not software-release blockers

Broad biological/clinical validation, P0 platform/security acceptance, additional truth sets, P5 model training, manuscript formulation, journal eligibility and preprint policy are separate future work. Do not represent them as complete or as part of this software-only release.

**Current state:** 0.1.0 is published. 0.1.0 is a documentation-refreshed archive candidate, not yet released. Zenodo deposit and DOI remain outstanding.
