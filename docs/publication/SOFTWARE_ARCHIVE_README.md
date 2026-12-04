# Molecularis 0.1.1 — software-only archive candidate

This is the curated software-only archive candidate for **Molecularis**, a modular Python scientific-computing workbench for computational biology and molecular-science workflows. It corresponds to the 0.1.1 documentation-correction patch candidate. Do not treat it as an immutable release until the 0.1.1 tag and tagged CI are verified.

## Contents

- `packages/molecularis_workbench-0.1.1-py3-none-any.whl` — Python wheel.
- `packages/molecularis_workbench-0.1.1.tar.gz` — source distribution.
- `LICENSE` — Apache-2.0 terms for project-authored material.
- `THIRD_PARTY_NOTICES.md` — third-party dependency inventory and license boundaries.
- `CITATION.cff` and `.zenodo.json` — 0.1.1 software citation and deposit metadata.
- `docs/publication/` — release status, checklist, dependency review and deposit procedure.
- `validation/fixtures/README.md` — provenance notes for validation fixtures.
- `SHA256SUMS` — checksums for every archive entry except the checksum manifest itself.

The curated archive excludes repository artwork, personal signature assets, raw validation datasets and unrelated development files. The wheel and sdist are installable software artifacts; optional scientific dependencies are not bundled.

## Install

Python 3.10 or newer is required:

```bash
python -m pip install packages/molecularis_workbench-0.1.1-py3-none-any.whl
molecularis doctor
```

Optional integrations can be installed separately, for example:

```bash
python -m pip install "packages/molecularis_workbench-0.1.1-py3-none-any.whl[sequence]"
```

Available extras are `agentics`, `model`, `docking`, `md`, `sequence`, `genomics` and `chemistry`. They resolve third-party packages under their own licenses. Some require native libraries, platform support, external executables or user-provided data.

## Verify

From the archive root:

```bash
sha256sum -c SHA256SUMS
```

The manifest does not hash itself. Verify the outer download checksum separately when supplied by the release host.

## Release status and evidence

The previous software release **0.1.0** is published at https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0. Its tag points to commit `7451ef55952a44852fda24bd7cc43568948c7b7f`. This 0.1.1 archive is a separate correction candidate and must be built and verified from its own successful CI run before tagging or publishing.

The earlier code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c` recorded 1,032 repository tests with zero skips, 162 focused A–N/reference checks and 83.34% coverage. Those metrics are tied to that code checkpoint, not newly measured for this documentation-only patch. The 0.1.0 final candidate passed Engine CI #47279275127 (14/14 jobs) and independent reproduction #47279275075. The 0.1.1 candidate requires its own successful CI runs.

These are engineering results, not broad scientific validation. The software does not claim general biological or clinical validity, diagnostic capability, medical readiness, security certification or performance superiority. CI metadata must continue to record `scientific_validation: false`.

## Project links

- Source repository: https://github.com/AssayFlux/Molecularis/tree/Publication/Software/001
- Published 0.1.0 release: https://github.com/AssayFlux/Molecularis/releases/tag/Software-v0.1.0
- Release preparation: https://github.com/AssayFlux/Molecularis/tree/Publication/Software/001/docs/publication

The repository default remains `CORE`; the publication branch is intentionally separate and is not merged. No Zenodo record or DOI is currently claimed. Publish the 0.1.1 deposit only after the exact tag, CI results, archive contents and checksums have been verified.
