# Molecularis 0.1.0 — software-only archive

This is the curated software-only archive for **Molecularis**, a modular Python scientific-computing workbench for computational biology and molecular-science workflows.

## Contents

- `packages/molecularis_workbench-0.1.0-py3-none-any.whl` — Python wheel.
- `packages/molecularis_workbench-0.1.0.tar.gz` — source distribution.
- `LICENSE` — Apache-2.0 terms for project-authored material.
- `THIRD_PARTY_NOTICES.md` — third-party dependency inventory and license boundaries.
- `CITATION.cff` and `.zenodo.json` — software citation and deposit metadata.
- `docs/publication/` — software-release checklist, dependency review and deposit procedure.
- `validation/fixtures/README.md` — provenance notes for validation fixtures.
- `SHA256SUMS` — checksums for every archive entry other than the checksum manifest itself.

The curated archive intentionally excludes the repository logo/artwork, personal signature assets, raw validation datasets and unrelated development files. The source distribution and wheel are the installable software artifacts; optional scientific dependencies are not bundled.

## Install

Python 3.10 or newer is required. Install the wheel:

```bash
python -m pip install packages/molecularis_workbench-0.1.0-py3-none-any.whl
molecularis doctor
```

The core package declares no mandatory runtime dependencies. Install optional integrations separately, for example:

```bash
python -m pip install "packages/molecularis_workbench-0.1.0-py3-none-any.whl[sequence]"
```

Available extras are `agentics`, `model`, `docking`, `md`, `sequence`, `genomics` and `chemistry`. They resolve third-party packages under their own licenses. Some may require additional native libraries, platform support, external executables or user-provided data.

## Verify the archive

From the archive root:

```bash
sha256sum -c SHA256SUMS
```

The manifest does not hash itself. Verify the outer download checksum separately if one is supplied by the release host.

## Engineering evidence and limitations

The documentation-frozen release candidate is the exact publication-branch commit pinned by the successful CI and independent-reproduction runs linked below. It passed Engine CI #47276975942 (14/14 jobs) and independent Ubuntu 24.04 / Python 3.12 reproduction #47276975981. The detailed code-level test counts and coverage below belong to code checkpoint `af3c33f34cf7095fa93c7c4b98ab83c215d55a6c`, not a newly measured run at the documentation-only candidate. The all-extras test report recorded 1,032 repository tests passed with zero skips, 162 focused A–N/reference checks, 83.34% coverage and passing Node 22 worker contract tests. The evidence archives' 25-file and 14-file checksum manifests both verify completely. These are engineering results, not broad scientific validation. CI metadata explicitly records `scientific_validation: false`.

The software does not claim general biological or clinical validity, diagnostic capability, medical readiness, security certification or performance superiority. One documented synthetic sequence-alignment benchmark found Molecularis slower than Biopython on the tested workload.

## Project links

- Source repository: https://github.com/AssayFlux/Molecularis/tree/Publication/Software/001
- Release preparation and current gates: https://github.com/AssayFlux/Molecularis/tree/Publication/Software/001/docs/publication
- License: see `LICENSE` in this archive.
- Citation: see `CITATION.cff` in this archive.

The repository default remains `CORE`; this publication branch is intentionally separate and is not merged. No immutable tag, GitHub Release, Zenodo record or DOI is included or claimed by this pre-release archive. The owner should tag the approved publication-branch commit only after final review.
