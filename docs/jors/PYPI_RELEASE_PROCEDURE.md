# PyPI release procedure — Molecularis 0.1.0

**PyPI distribution:** `Molecularis` (normalized project URL: `molecularis`)  
**Python import / CLI:** `molecularis`  
**Version:** `0.1.0`  
**Source branch prepared:** `Publication/Software/002`  
**Required immutable release tag:** `PyPI-v0.1.0`  
**Workflow:** `.github/workflows/workflow.yml`  
**Status:** release metadata and workflow prepared; tag creation, CI verification, PyPI account configuration and upload remain pending.

## Identity and versioning

The original Zenodo archive and Git tag `Software-v0.1.0` remain unchanged. That historical release's package metadata used the distribution name `molecularis-workbench`. The corrected PyPI distribution name `Molecularis` is prepared at the same version number, `0.1.0`, from a separately verified source-preparation branch. To preserve the original tag's immutability, the corrected package must use a distinct immutable tag, `PyPI-v0.1.0`, pointing to the verified `Publication/Software/002` commit.

The new source-preparation branch `Publication/Software/002` changes the distribution metadata to:

```toml
[project]
name = "Molecularis"
version = "0.1.0"
```

The import package and console command remain `molecularis`. PyPI normalizes the distribution name to lowercase, so the project URL is https://pypi.org/project/molecularis/ and the install command will be `python -m pip install molecularis==0.1.0`.

## Release gates

1. Run the repository's package build, test and clean-environment install checks on `Publication/Software/002`.
2. Review the resulting source and wheel metadata. Confirm the wheel imports `molecularis`, the `molecularis` CLI works, and both distributions include the project licence and third-party notices.
3. After those checks pass, create the distinct immutable tag `PyPI-v0.1.0` at the verified source-preparation commit. Do not point the tag at the JORS documentation branch.
4. Configure a pending PyPI Trusted Publisher for:
   - Owner: `AssayFlux`
   - Repository: `Molecularis`
   - Workflow filename: `workflow.yml`
   - GitHub environment: `pypi`
5. Create the GitHub environment `pypi` if it does not exist. Optional required reviewers can provide a final manual gate.
6. In GitHub Actions, select **Publish Molecularis to PyPI**, run it from `Publication/Journal/JORS/001`, keep `release_ref=PyPI-v0.1.0`, and enter `publish` only when ready to upload.
7. Verify the published project page, version, wheel and source distribution on PyPI. Only then update the manuscript to state that PyPI installation is available.

## Workflow safeguards

The workflow is manually dispatched, accepts only the exact tag `PyPI-v0.1.0`, verifies the package name and version from `pyproject.toml`, builds a wheel and source distribution, runs `twine check --strict`, checks the built metadata and licence files, and publishes through PyPI Trusted Publishing (OIDC). It does not require a long-lived PyPI API token in GitHub secrets.

A successful build job is not a publication. Do not claim PyPI availability until the publish job succeeds and https://pypi.org/project/molecularis/ lists version 0.1.0.
