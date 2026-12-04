# Molecularis software-only release checklist

**Scope (author decision, 2026-12-04):** publish the software only. No manuscript, preprint or journal submission is part of this release. Scientific validation, P0 acceptance, broad biological truth sets, P5 training research and domain-specific papers are deferred to later, separately scoped work. Preserve `scientific_validation: false`; do not imply biological, clinical, security or performance superiority.

## Release identity

- [x] Author: Md Safarujjaman; ORCID: 0009-0003-0132-332X; affiliation: Independent Researcher.
- [x] Project-authored source permission under intended Apache-2.0 terms confirmed by author.
- [x] Package metadata declares Python >=3.10 and no mandatory runtime dependencies; scientific integrations are optional extras.
- [x] `pyproject.toml`, `CITATION.cff` and `.zenodo.json` agree on software title and version 0.1.0.
- [ ] Confirm final release version and freeze one exact commit; create immutable tag only after remaining gates pass.
- [ ] Update GitHub repository description to: “Python scientific-computing workbench for modular molecular and life-science workflows, with typed contracts, reproducible execution and provenance tracking.” The current description still contains unsupported medical/clinical wording; repository-description editing is not exposed by the connected GitHub action set.

## Engineering verification — current branch head

- [x] Final documentation/code-workflow checkpoint `ed091785edc4fd2c39e92ba581fceac8f9fb5d17` passed Engine CI [#47262221823](https://github.com/AssayFlux/Molecularis/actions/runs/47262221823), all 13 jobs successful.
- [x] Independent Ubuntu 24.04 / Python 3.12 reproduction [#47262221872](https://github.com/AssayFlux/Molecularis/actions/runs/47262221872) passed on the same exact commit.
- [x] Strict all-extras evaluator: 1,032 repository tests passed with zero skips; 14 A–N service suites plus 17 analytic/reference checks (162 focused checks total); reported coverage 83%.
- [x] Independent reproduction: 1,032 repository tests passed; 14 service suites, 17 analytic/reference checks, seven independent reference scripts and three clean-checkout demonstrations passed.
- [x] All seven optional-extra install/test profiles passed: agentics, model, docking, md, sequence, genomics and chemistry. Each profile's `pip-audit --strict` reported no known vulnerabilities.
- [x] Core package installation and CLI smoke checks passed on Python 3.10, 3.11 and 3.12.
- [x] Source distribution and wheel built; wheel installed in an isolated environment, package import and `molecularis --help` passed.
- [x] README core-install and development instructions updated; the core-install commands were verified by the Python compatibility matrix.

## Rights, provenance and package contents

- [x] Core runtime dependency list is empty; optional dependencies are installed separately and are not bundled into the Molecularis wheel/sdist.
- [x] `THIRD_PARTY_NOTICES.md` is included in both wheel and sdist alongside `LICENSE`; optional packages retain their upstream licenses and are not relicensed under Apache-2.0.
- [x] Per-extra dependency freeze and environment SPDX inventory artifacts were generated for all seven extras. The inventories contain 1,293–1,319 package records, including OS packages; all `licenseConcluded` fields remain `NOASSERTION`. These are environment inventories, not legal license conclusions or release-specific SBOM clearance.
- [x] Direct optional package versions were verified in isolated profiles: PyTorch 2.15.0; jsonschema 4.26.0; Vina 1.2.7; OpenMM 8.6.1; Biopython 1.88; Biotite 1.6.0; Parasail 1.3.4; pysam 0.24.1; RDKit 2026.9.3.
- [x] Record PDB fixture provenance and CC0 1.0 source terms in [fixture provenance notes](../../validation/fixtures/README.md). Raw PDB/PDBQT/FASTA fixtures are excluded from the curated software-only archive.
- [x] Curated 13-entry software-only archive manually inspected; all 12 manifest entries verified. It excludes repository artwork, signature assets and raw PDB/PDBQT/FASTA fixtures. Wheel and sdist each include LICENSE and THIRD_PARTY_NOTICES.
- [ ] Complete rights review for artwork, signature artwork, examples, copied snippets, trademarks and external adapters in the full Git repository. These are outside the curated package archive but remain in the public repository/source snapshot.
- [ ] Confirm no remaining project-authored or external material in the full repository source snapshot requires additional attribution, permission or exclusion. Obtain qualified legal review if any compatibility question remains.

## User-facing documentation

- [x] Software-only scope and non-claims are documented in README, citation metadata, Zenodo metadata and release guide.
- [x] Core install, development install, optional-extra usage and tested Python/OS boundaries documented in README.
- [x] Citation title, Zenodo title, package version and ORCID are aligned.
- [ ] Update the GitHub repository description to remove unsupported medical/clinical wording.
- [ ] Complete a final manual link/content review against the exact immutable tag.

## Immutable release and archive

- [ ] Freeze the approved release commit and create an immutable version tag.
- [ ] Create the GitHub Release and attach the exact wheel, sdist and curated software-only ZIP from the successful tagged CI run.
- [ ] Run and record post-tag CI.
- [ ] Create a manual Zenodo software deposit using only the curated software-only archive; do not auto-archive the full repository.
- [ ] Verify the actual Zenodo archive, metadata, version, license and checksum before publication.
- [ ] Publish and verify the real version DOI; update citation metadata only after DOI resolution is confirmed.

## Explicitly deferred — not software-release blockers

P0 acceptance, broad biological/clinical validation, additional truth sets, scientific domain acceptance, P5 model training, manuscript formulation/citation review, journal eligibility and preprint policy are future research/paper tasks. They must not be represented as complete, but they do not block a carefully scoped software release.

**Current decision: NOT RELEASE-READY.** Engineering, Python compatibility, optional-extra installation, package build and curated archive checks pass. Remaining blockers are full-repository asset/rights review, correction of the repository description, immutable tag/GitHub Release and user-authenticated manual Zenodo deposit/DOI verification. No tag, GitHub Release or DOI is claimed.
