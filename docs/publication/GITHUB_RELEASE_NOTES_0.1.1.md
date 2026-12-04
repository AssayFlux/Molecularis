# Molecularis 0.1.1

Molecularis 0.1.1 is a documentation and release-process correction patch following the 0.1.0 software release.

## Changes

- Correct release documentation to reflect that 0.1.0 is published at `Software-v0.1.0`.
- Clarify that legacy tag `v0.1.0` points to CORE and is not the software publication tag.
- Update archive README, citation metadata and Zenodo deposit instructions for version 0.1.1.
- Configure Engine CI and independent reproducibility workflows to run on `Software-v*` tags.
- Preserve the separation between `CORE` and `Publication/Software/001`.

## Evidence and limitations

This patch does not introduce new scientific functionality or claim new scientific validation. The 1,032-test, 162-focused-check and 83.34% coverage metrics belong to the earlier code checkpoint documented in the repository. The 0.1.1 candidate must pass its own Engine CI and independent reproduction before it is tagged and published.

Molecularis does not claim broad biological or clinical validity, diagnostic capability, medical readiness, security certification or performance superiority. CI metadata records `scientific_validation: false`.

## Installation

After the 0.1.1 release is published, install the wheel with:

```bash
python -m pip install ./molecularis_workbench-0.1.1-py3-none-any.whl
```

Optional extras are installed separately and retain their own licenses.
