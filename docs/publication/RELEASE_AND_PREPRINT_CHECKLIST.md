# Molecularis software-only release checklist

**Scope (author decision, 2026-12-04):** publish the software only. No manuscript, preprint or journal submission is part of this release. Scientific validation, P0 acceptance, broad biological truth sets, P5 training research and domain-specific papers are deferred to later, separately scoped work. Preserve `scientific_validation: false`; do not imply biological, clinical, security or performance superiority.

## Release identity

- [x] Author: Md Safarujjaman; ORCID: 0009-0003-0132-332X; affiliation: Independent Researcher.
- [x] Project-authored source permission under intended Apache-2.0 terms confirmed by author.
- [x] Package metadata declares Python >=3.10 and no mandatory runtime dependencies; scientific integrations are optional extras.
- [x] Citation title and Zenodo title aligned to the same software title; version metadata currently 0.1.0.
- [ ] Confirm release version and freeze one exact commit; create immutable tag only after every gate below passes.
- [ ] Update GitHub repository description to neutral software wording (repository metadata action is not available through the connected GitHub tool in this session).

## Engineering verification

- [x] Previous verified code/evidence checkpoint: `df56ef54bb8ee1abb99c8489b4326fac82d76df8`; CI #960 and independent reproduction #51 passed. These runs are historical and are not proof for later commits.
- [x] Latest documentation checkpoint before this remediation: `f3a4c17f8b7692765baca66f99e30b5b85ea161f`; Engine CI #968 (6/6 jobs) and independent reproduction #59 both passed.
- [x] CI matrix expanded to test the declared `agentics`, `docking` and `md` extras individually in addition to `model`, `sequence`, `genomics` and `chemistry`. This change requires its own successful CI run.
- [ ] Confirm all seven extra-profile jobs pass on the final release candidate.
- [x] CI package job builds sdist and wheel and installs the built wheel in an isolated environment; inspect the tagged build artifact and verify LICENSE plus THIRD_PARTY_NOTICES are included.
- [ ] Run core-only clean install and CLI smoke test from a fresh Python 3.10+ environment.
- [ ] Run installation tests for each advertised optional extra and record exact resolved versions/platforms.

## Rights, provenance and package contents

- [x] Add `THIRD_PARTY_NOTICES.md` to identify optional third-party components and make clear they retain their own licenses.
- [ ] Inspect exact installed wheel/sdist contents and transitive dependency notices for each optional extra, especially PyTorch, Biopython, pysam/HTSlib, RDKit, Vina and OpenMM.
- [ ] Generate release-specific SBOMs for source archive, core install and each extra. Do not treat the 1,310-entry CI runner SBOM or its NOASSERTION fields as license clearance.
- [ ] Inventory all bundled fixtures, datasets, structures, examples, model files, copied snippets, logos and external adapters. Record source, version, license, attribution and redistribution permission; exclude anything unclear.
- [ ] Confirm the release archive contains no secrets, private data, local paths, caches, build residue or unintended files.
- [ ] Confirm the Apache-2.0 license applies only to project-authored material; preserve upstream licenses and notices. Obtain qualified legal review if compatibility remains uncertain.

## User-facing documentation

- [x] Document software-only scope and explicit non-claims in publication metadata.
- [ ] Verify README quick-start and installation commands from a clean environment.
- [ ] Document which extras are optional, supported Python/platform combinations and known limitations.
- [ ] Check all release links, version strings, citation instructions and examples against the exact candidate.

## Immutable release and archive

- [ ] Freeze the final source commit and record its SHA-256 evidence manifest.
- [ ] Create immutable version tag and GitHub Release; attach only reviewed release assets.
- [ ] Run post-tag CI against the tag and retain exact workflow URLs and artifacts.
- [ ] Enable the GitHub–Zenodo integration and inspect the software-only draft deposit.
- [ ] Verify the actual Zenodo archive, metadata, version, license and checksum before publication.
- [ ] Publish and verify the real version DOI; update citation metadata only after DOI resolution is confirmed.

## Explicitly deferred — not software-release blockers

P0 acceptance, broad biological/clinical validation, additional truth sets, scientific domain acceptance, P5 model training, manuscript formulation/citation review, journal eligibility and preprint policy are future research/paper tasks. They must not be represented as complete, but they do not block a carefully scoped software release.

**Current decision:** NOT RELEASE-READY. The remaining software gates are exact dependency/asset rights review, clean installation and package inspection, final CI for the expanded extras matrix, immutable release and persistent archive/DOI verification. No tag, GitHub Release or DOI is claimed.
