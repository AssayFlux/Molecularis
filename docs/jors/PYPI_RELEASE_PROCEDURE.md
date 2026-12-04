# PyPI release procedure — Molecularis 0.1.1

**PyPI distribution:** `Molecularis` (normalized project URL: `molecularis`)  
**Python import / CLI:** `molecularis`  
**Version:** `0.1.1`  
**Source branch prepared:** `Publication/Software/002`  
**Required immutable release tag:** `Software-v0.1.1`  
**Workflow:** `.github/workflows/workflow.yml`  
**Status:** release metadata and workflow prepared; tag creation, CI verification, PyPI account configuration and upload remain pending.

## Identity and versioning

The original Zenodo archive and Git tag `Software-v0.1.0` remain unchanged. That historical release's package metadata used the distribution name `molecularis-workbench`. To preserve its immutability and avoid attempting to reuse an already-published version, the corrected PyPI distribution name `Molecularis` is prepared as version `0.1.1`.

The new source-preparation branch `Publication/Software/002` changes the distribution metadata to:

```toml
[project]
name = "Molecularis"
version = "0.1.1"
```

The import package and console command remain `molecularis`. PyPI normalizes the distribution name to lowercase, so the project URL is https://pypi.org/project/molecularis/ and the install command will be `python -m pip install molecularis==0.1.1`.

## Release gates

1. Run the repository's package build, test and clean-environment install checks on `Publication/Software/002`.
2. Review the resulting source and wheel metadata. Confirm the wheel imports `molecularis`, the `molecularis` CLI works, and both distributions include the project licence and third-party notices.
3. After those checks pass, create the immutable tag `Software-v0.1.1` at the verified source-preparation commit. Do not point the tag at the JORS documentation branch.
4. Configure a pending PyPI Trusted Publisher for:
   - Owner: `AssayFlux`
   - Repository: `Molecularis`
   - Workflow filename: `workflow.yml`
   - GitHub environment: `pypi`
5. Create the GitHub environment `pypi` if it does not exist. Optional required reviewers can provide a final manual gate.
6. In GitHub Actions, select **Publish Molecularis to PyPI**, run it from `Publication/Journal/JORS/001`, keep `release_ref=Software-v0.1.1`, and enter `publish` only when ready to upload.
7. Verify the published project page, version, wheel and source distribution on PyPI. Only then update the manuscript to state that PyPI installation is available.

## Workflow safeguards

The workflow is manually dispatched, accepts only the exact tag `Software-v0.1.1`, verifies the package name and version from `pyproject.toml`, builds a wheel and source distribution, runs `twine check --strict`, checks the built metadata and licence files, and publishes through PyPI Trusted Publishing (OIDC). It does not require a long-lived PyPI API token in GitHub secrets.

A successful build job is not a publication. Do not claim PyPI availability until the publish job succeeds and https://pypi.org/project/molecularis/ lists version 0.1.1.
