# Third-party dependency and provenance review — preliminary inventory

**Review date:** 2026-12-04  
**Scope:** project metadata, built wheel/sdist, optional dependency profiles, public fixtures and repository assets.  
**Status:** technical inventory only; not legal advice or legal clearance.

## Distribution boundary verified

- `pyproject.toml` declares `dependencies = []`; the core package has no mandatory runtime dependencies.
- Seven optional profiles are declared: `agentics`, `model`, `docking`, `md`, `sequence`, `genomics` and `chemistry`.
- The current CI package-build job successfully built a 116-entry wheel and a 233-entry sdist. Both include `LICENSE` and `THIRD_PARTY_NOTICES.md`.
- The wheel contains the Molecularis and Kinetics Python packages plus distribution metadata; it does not vendor the optional dependencies.
- The inspected sdist did not contain raw PDB/PDBQT/FASTA validation fixtures or the repository `Assets/` directory.
- Optional packages are resolved and installed separately by pip. Their presence in CI does not mean their code is redistributed in the Molecularis wheel or sdist.

The core distribution boundary is therefore clearer than the repository-wide license inventory: third-party optional packages are not intentionally bundled in the core wheel/sdist. This does not remove the need to document optional dependency license boundaries or audit material retained in the public Git repository.

## Direct optional dependencies observed in CI

Versions below are the direct package versions observed in the isolated profile runs for code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`.

| Package | Extra | Observed version | Preliminary license evidence | Remaining inspection |
|---|---|---:|---|---|
| PyTorch (`torch`) | model | 2.15.0 | Multi-license distribution; package metadata lists several licenses | Exact wheel notices and bundled third-party components |
| jsonschema + format extras | agentics | 4.26.0 | MIT metadata for jsonschema | Exact transitive closure and notices for format dependencies |
| AutoDock Vina (`vina`) | docking | 1.2.7 | Upstream project identifies Apache-2.0 | Exact wheel/source archive and dependency closure |
| OpenMM (`openmm`) | md | 8.6.1 | Component-specific MIT and LGPL terms | Exact selected wheel/platform components and native notices |
| Biopython | sequence | 1.88 | Biopython License Agreement; some files dual-licensed BSD-3-Clause | Review exact modules imported and file-level headers |
| Biotite | sequence | 1.6.0 | Upstream project identifies BSD-3-Clause | Exact distribution notice retention |
| Parasail | sequence | 1.3.4 | Distribution metadata reports BSD | Verify exact upstream license and SPDX expression |
| pysam | genomics | 0.24.1 | Distribution metadata reports MIT | Bundled HTSlib/samtools component notices |
| RDKit | chemistry | 2026.9.3 | Distribution metadata reports BSD-3-Clause | Exact native components and bundled notices |

These are preliminary pointers, not normalized legal determinations. No optional package is relicensed by Molecularis.

## CI evidence and SBOM limitations

- Engine CI [#47270044869](https://github.com/AssayFlux/Molecularis/actions/runs/47270044869) passed all seven optional-profile install/test jobs. Each profile's `pip-audit --strict` step passed with no known vulnerability finding reported by that tool at run time.
- Per-profile freeze and SPDX environment inventories were generated. They include Python distributions and runner/native packages; their SPDX `licenseDeclared` / `licenseConcluded` values remain `NOASSERTION`.
- The previously checked-in `sbom/source-dependencies.spdx.json` contained a stale Android/Gradle/Kotlin toolchain inventory unrelated to the current Python software package and has been removed. CI now generates a fresh declared-dependency SPDX inventory from the current `pyproject.toml` and validation requirements; the latest inventory contains 27 records and no retired Android/Gradle/Kotlin entries.
- The generated source inventory records declared dependency constraints, not resolved transitive packages, exact artifact hashes, native binaries or legal license conclusions.
- `pip-audit` is a vulnerability audit, not a license audit.
- A source/environment SBOM is not a substitute for examining exact package archives, native libraries, copyright notices and redistribution conditions.

## Repository materials and provenance

### PDB-derived fixtures

- `validation/fixtures/protein/pdb-seqres-reference.fasta` contains 1CRN and 1UBQ SEQRES references. The provenance note records RCSB PDB's CC0 1.0 data policy and recommends attribution to the original structures.
- `validation/fixtures/vina/1iep_receptor.pdbqt` and `1iep_ligand.pdbqt` are byte-for-byte copies of AutoDock Vina v1.2.7 files under `example/basic_docking/solution/` at commit `8eb40404f4f45608acb3b01427587ac049f27c1f`. The upstream Git blob IDs were independently matched against the Molecularis files. The upstream repository's LICENSE at that commit is Apache-2.0. The underlying 1IEP PDB entry is CC0 1.0. These fixtures are excluded from the curated ZIP and inspected sdist, but remain in the public Git repository for the Vina engine smoke test.
- Synthetic examples under `services/*/data/` and `validation/fixtures/sequence/` are project test/example material. The sequence and structure fixtures explicitly identify themselves as synthetic and do not claim biological-reference status.

### Artwork and other repository material

The repository currently retains one file under `Assets/`: `Molecularis Guilloche Logo.svg`. The other prior asset files were removed from the publication branch. The project owner confirmed rights for project-authored Molecularis contributions. The SVG is a vector path illustration with no embedded raster images, fonts or external linked assets; any external mark or trademark embedded in the design still requires its own source/permission check.

The public source tree also contains service manifests, catalogs, schemas, tests, adapter wrappers and benchmark scripts. Their project authorship is covered by the owner's permission confirmation where they are original work. Candidate dataset catalogs are metadata-only and currently contain no acquired data entries; their source terms are marked for verification before any future intake. If any file includes copied upstream code, third-party data, model weights, non-project artwork or externally sourced snippets, record the source, exact version, license and attribution or exclude it.

## Required closure actions

1. Inspect exact-version archives and notices for all direct and transitive optional dependencies; prioritize PyTorch, OpenMM, Biopython, pysam/HTSlib and RDKit native components.
2. Review the Molecularis logo and all repository examples/catalogs/adapters for embedded third-party material.
3. Generate release-specific file inventories/SBOMs for the exact source, wheel, sdist and supported optional profiles; do not mark `NOASSERTION` as cleared.
4. Add or retain required third-party notices and attribution in every distribution that actually redistributes the component.
5. Obtain qualified legal review if compatibility or attribution obligations remain uncertain.

**Distribution decision:** the current wheel, sdist and curated ZIP do not bundle optional dependency code or native binaries. Exact transitive/native license review is therefore not a technical blocker to publishing these core artifacts, provided each optional package remains separately installed and its own license is respected. This review remains OPEN for any future bundled installer/binary or blanket claim that all extras are Apache-2.0. This file is an engineering/provenance inventory, not a legal opinion. Do not claim blanket Apache-2.0 coverage for third-party software or data.
