# Molecularis software-only release checklist

**Scope (author decision, 2026-12-04):** publish the software only. No manuscript, preprint or journal submission is part of this release. Scientific validation, P0 acceptance, broad biological truth sets, P5 training research and domain-specific papers are deferred to later, separately scoped work. Preserve `scientific_validation: false`; do not imply biological, clinical, security or performance superiority.

## Release identity

- [x] Author: Md Safarujjaman; ORCID: 0009-0003-0132-332X; affiliation: Independent Researcher.
- [x] Author confirmed rights/permission for Molecularis-authored contributions under the intended Apache-2.0 terms.
- [x] Package metadata declares Python >=3.10 and no mandatory runtime dependencies; scientific integrations are optional extras.
- [x] `pyproject.toml`, `CITATION.cff` and `.zenodo.json` agree on software title and version 0.1.0.
- [ ] Update GitHub repository description to: “A modular Python scientific-computing workbench for reproducible computational biology and molecular-science workflows.” The current description still contains unsupported medical/clinical wording; repository-description editing is not exposed by the connected GitHub action set.
- [ ] Freeze the final release version and one exact commit only after every rights and archive gate passes.

## Engineering verification — latest code checkpoint

- [x] Code checkpoint `5c6d0338992b456f98eb6bd79305611ff5e425d3` passed [Engine CI #47266668512](https://github.com/AssayFlux/Molecularis/actions/runs/47266668512), 13/13 jobs.
- [x] The same commit passed [independent Ubuntu 24.04 / Python 3.12 reproduction #47266668578](https://github.com/AssayFlux/Molecularis/actions/runs/47266668578).
- [x] Strict all-extras repository evaluator: 1,032 passed, zero skipped; four Biotite warnings.
- [x] Focused A–N and analytic/reference evaluation: 162 passed (145 domain checks and 17 analytic/reference checks).
- [x] Measured package coverage: 83.34%.
- [x] All seven optional-extra install/test profiles and their `pip-audit --strict` steps passed.
- [x] Core package installation and CLI smoke checks passed on Python 3.10, 3.11 and 3.12.
- [x] Wheel and sdist built; isolated wheel install, import and CLI help passed. Both include LICENSE and THIRD_PARTY_NOTICES.
- [x] Package build produced a curated 12-payload-entry ZIP; its SHA256SUMS manifest verified. The prior archive README had a broken logo reference; the builder fix now supplies a dedicated archive README and validates relative links and payload checksums. Rebuild and inspect the new artifact before release.
- [ ] Repeat all verification on the final documentation-frozen commit and immutable version tag.

## Rights, provenance and package contents

- [x] Core runtime dependency list is empty; optional dependencies are resolved separately and are not intentionally bundled into the Molecularis wheel/sdist.
- [x] `THIRD_PARTY_NOTICES.md` is included in both wheel and sdist.
- [x] Seven optional profiles generated environment inventories and passed strict vulnerability-audit steps. SPDX license conclusions remain `NOASSERTION`; this is not legal clearance.
- [x] Direct optional package versions observed in isolated profiles: PyTorch 2.15.0; jsonschema 4.26.0; Vina 1.2.7; OpenMM 8.6.1; Biopython 1.88; Biotite 1.6.0; Parasail 1.3.4; pysam 0.24.1; RDKit 2026.9.3.
- [x] PDB 1CRN/1UBQ sequence-reference provenance and CC0 1.0 source terms are documented in [fixture provenance notes](../../validation/fixtures/README.md).
- [x] The latest sdist and curated archive exclude raw PDB/PDBQT/FASTA fixture files; the curated archive excludes the repository logo and unrelated development material.
- [ ] Resolve the provenance of `validation/fixtures/vina/1iep_receptor.pdbqt` and `1iep_ligand.pdbqt`. The upstream 1IEP PDB record is CC0, but the preparation/conversion/protonation tools and settings are unknown. Either provide the original preparation chain/source checksums or authorize removing these two derived fixtures and adapting the docking tests. Do not claim their preparation is reproducible.
- [ ] Complete exact-version license/notice inspection for direct and transitive optional dependencies, especially PyTorch, OpenMM, Biopython modules, pysam/HTSlib and RDKit native components. Keep the current preliminary inventory open until verified.
- [ ] Review all remaining public repository material, including the sole remaining project logo, synthetic example files, catalog metadata, external adapters and copied snippets, for source/ownership/attribution. Author permission covers project-authored contributions, not third-party materials.
- [ ] Obtain qualified legal review if any dependency, data or license compatibility question remains.

## User-facing documentation and metadata

- [x] README scope, installation, optional extras, CLI, architecture, current evidence and limitations updated for a software-only audience.
- [x] Root README “last commit” badge now targets `Publication/Software/001`, not `CORE`.
- [x] Curated archive uses a separate README without links to omitted repository artwork.
- [ ] Update GitHub repository description (manual action required).
- [ ] Rebuild archive after the current changes; inspect every link and checksum.
- [ ] Final manual link/content review against the exact immutable tag.

## Immutable release and archive

- [ ] Freeze the approved release commit and create an immutable `v0.1.0` tag.
- [ ] Run Engine CI, all seven optional profiles, independent reproduction and package-build job on the tag.
- [ ] Create the GitHub Release and attach the exact wheel, sdist and curated software-only ZIP from that successful tagged run.
- [ ] Create a manual Zenodo software deposit using only the curated ZIP; do not auto-archive the full repository.
- [ ] Verify the actual Zenodo archive, metadata, version, license and checksum before publication.
- [ ] Publish and verify the real version DOI; update citation metadata only after DOI resolution is confirmed.

## Explicitly deferred — not software-release blockers

P0 acceptance, broad biological/clinical validation, additional truth sets, scientific domain acceptance, P5 model training, manuscript formulation/citation review, journal eligibility and preprint policy are future research/paper tasks. They must not be represented as complete, but they do not block a carefully scoped software release.

**Current decision: NOT RELEASE-READY.** Engineering and package-build checks pass on the cited checkpoint. Full rights/provenance and exact dependency-license review, repository description, final rebuild/reverification, immutable release creation and user-authenticated Zenodo publication remain outstanding. No tag, GitHub Release or DOI is claimed.
