# JORS third-party rights and attribution review

**Review date:** 2026-12-04  
**Scope:** JORS manuscript, version 0.1.0 curated release archive, repository-retained fixtures, project licence and optional dependency declarations.  
**Status:** Technical/provenance review completed to the extent evidenced below; legal clearance remains open. This is not legal advice.

## 1. Project-authored work and licence boundary

- Root `LICENSE` is the Apache License 2.0.
- `pyproject.toml` declares `license = "Apache-2.0"` and includes both `LICENSE` and `THIRD_PARTY_NOTICES.md` in package licence files.
- The core package declares no mandatory runtime dependencies.
- The inspected wheel and source distribution do not vendor the optional Python dependencies. Optional packages are installed separately by pip and retain their own licences.
- The curated GitHub release asset is the archive identified in `ZENODO_DEPOSIT.md`; do not infer that the full Git repository and curated release ZIP have identical contents.

The project licence must not be described as relicensing upstream dependencies, datasets, fixtures or marks.

## 2. Reused repository fixtures and datasets

| Material | Provenance recorded | Licence / terms recorded | Assessment |
|---|---|---|---|
| AutoDock Vina receptor and ligand PDBQT fixtures for 1IEP | Byte-identical to AutoDock Vina v1.2.7 paths under pinned upstream commit `8eb40404f4f45608acb3b01427587ac049f27c1f`; blob IDs are recorded in `THIRD_PARTY_NOTICES.md` | Upstream Vina repository LICENSE is Apache-2.0; underlying RCSB PDB 1IEP entry is CC0 1.0 | Provenance and upstream licence identified. Retain notices and attribution; author should verify upstream terms at the pinned revision before final sign-off. |
| PDB SEQRES FASTA records for 1CRN and 1UBQ | RCSB PDB archive data, with provenance note in `validation/fixtures/README.md` | RCSB PDB data policy states CC0 1.0 | Attribution to the PDB entries should remain; verify fixture content and provenance notes are complete. |
| Synthetic sequence fixtures and synthetic workflow examples | Identified in repository fixture documentation as synthetic | Project-authored unless a source is separately recorded | No third-party biological data claim should be made; keep synthetic labels visible. |
| Molecularis Guilloche Logo SVG | One SVG remains in `Assets/`; inventory states vector paths only, without embedded raster, fonts or external links | Project owner confirmed rights for project-authored Molecularis contributions; any external mark/trademark embedded in design is not cleared by that statement | Inspect visual design for third-party marks and record the origin of any incorporated mark before publication. |

The AutoDock Vina test fixtures remain in the public Git repository even though the prior packaging audit found them excluded from the curated ZIP and inspected Python sdist. The Zenodo upload should use only the curated release ZIP identified in `ZENODO_DEPOSIT.md`, not a newly assembled repository snapshot, unless the author deliberately chooses and re-audits a different archive.

## 3. Optional dependencies — not redistributed by the core release

The following direct optional dependencies are declared in `pyproject.toml`. The versions below are those previously observed in isolated CI profile runs; they are not proof that every transitive dependency or native component has been legally cleared.

| Optional profile | Direct package(s) | Preliminary licence/provenance concern | Closure needed |
|---|---|---|---|
| model | PyTorch | Multi-license distribution and bundled third-party notices | Review exact wheel notices and native/bundled components for each supported platform |
| agentics | jsonschema and format dependencies | jsonschema MIT metadata; transitive packages may differ | Capture and review exact resolved dependency closure and notices |
| docking | AutoDock Vina | Upstream Apache-2.0 identified | Confirm exact installed artifact and transitive closure |
| md | OpenMM | Component-specific MIT/LGPL terms and native libraries | Review selected platform wheel, native components and notices |
| sequence | Biopython, Biotite, Parasail | Biopython License Agreement and file-level dual licensing; BSD-family metadata for others | Inspect exact modules used, wheel notices and source headers |
| genomics | pysam | MIT package metadata; HTSlib/samtools bundled components | Review bundled native notices and applicable terms |
| chemistry | RDKit | BSD-3-Clause package metadata; native components | Review exact native components and bundled notices |

The vulnerability scan (`pip-audit`) is not a licence scan. The generated SPDX inventories previously reviewed contained `NOASSERTION` for legal conclusions. Do not represent those fields as cleared.

## 4. Manuscript content and citation rights

- The current manuscript contains no figures, tables, screenshots or reproduced third-party artwork.
- It cites published methodological and software papers (Wilson et al.; Wilkinson et al.; Cock et al.; Virtanen et al.) in the reference list.
- Software names such as Biopython and SciPy are used descriptively. Their names and trademarks are not claimed as project marks or endorsements.
- Paraphrased descriptions should remain independently written, with citations. Do not copy abstracts, figures, diagrams or extended text from cited sources.
- If a figure, logo, screenshot, table, dataset extract or substantial quotation is added later, record its source, rights holder, licence, permission evidence and required attribution before submission.

## 5. JORS publication copyright terms

The journal's published template/article materials describe author-retained copyright with a first-publication licence to the journal under Creative Commons Attribution terms. The author must read and accept the current JORS copyright notice and publication agreement at submission. The software's Apache-2.0 licence does not automatically license the manuscript itself or grant rights in third-party material included in the article.

## 6. Required final sign-off

- [x] Root project licence identified as Apache-2.0.
- [x] Core package dependency boundary checked: no mandatory dependencies; optional dependencies are separately installed.
- [x] Existing fixture provenance inventory inspected.
- [x] Manuscript checked for figures/tables: none currently included.
- [ ] Author confirms ownership/permission for all project-authored source, manuscript text and logo design.
- [ ] Author rechecks AutoDock Vina and RCSB source terms at the exact pinned records and confirms attribution is adequate.
- [ ] Exact transitive/native notices reviewed for any optional dependencies actually installed, used or redistributed in a future bundled artifact.
- [ ] Confirm final Zenodo deposit is the curated release ZIP and not a broader archive containing additional repository fixtures.
- [ ] Author confirms that no unrecorded third-party material is included in the manuscript or curated archive.
- [ ] Qualified legal review obtained if any licence compatibility, trademark, contributor ownership or permission question remains uncertain.

**Decision:** The evidence supports a bounded statement that the core Python wheel/sdist do not intentionally bundle optional dependency code and that the curated release ZIP is the intended Zenodo deposit. It does not support blanket legal clearance of every optional integration, every repository fixture, or all artwork. Keep the JORS rights gate open until author sign-off and any exact-artifact checks above are complete.
