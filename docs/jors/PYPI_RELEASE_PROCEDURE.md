# PyPI release procedure — Molecularis 0.1.0

**PyPI distribution:** `Molecularis` (normalized project URL: `molecularis`)  
**Python import / CLI:** `molecularis`  
**Version:** `0.1.0`  
**Source branch prepared:** `Publication/Software/002`  
**Failed first candidate tag (preserved):** `PyPI-v0.1.0`  
**Corrected candidate tag:** `PyPI-v0.1.0-r1`  
**Workflow:** `.github/workflows/workflow.yml`  
**Status:** README long-description metadata corrected; corrected tag, workflow validation and PyPI upload remain pending.

## Identity and versioning

The original Zenodo archive and Git tag `Software-v0.1.0` remain unchanged. The first PyPI candidate tag `PyPI-v0.1.0` is also preserved as an immutable record of the failed strict Twine metadata check. The corrected candidate must use a new immutable tag, `PyPI-v0.1.0-r1`, pointing to the corrected `Publication/Software/002` commit.

The source-preparation branch declares:

```toml
[project]
name = "Molecularis"
version = "0.1.0"
readme = { file = "README.md", content-type = "text/markdown" }
```

The README is included as the package long description, with Markdown content type. The import package and console command remain `molecularis`. PyPI normalizes the distribution name to lowercase, so the project URL is https://pypi.org/project/molecularis/ and the install command will be `python -m pip install molecularis==0.1.0`.

## Release gates

1. Confirm the corrected source commit and tag target.
2. Run the manually dispatched package workflow from the default branch `CORE`, using `release_ref=PyPI-v0.1.0-r1` and `confirm_publish=publish`.
3. Confirm the workflow validates project identity/version and README metadata, builds one wheel and one source distribution, passes `twine check --strict`, and verifies long-description and licence metadata in both artifacts.
4. Confirm the publish job succeeds using PyPI Trusted Publishing (OIDC).
5. Verify the published project page, version, wheel and source distribution on PyPI. Only then update the manuscript to state that PyPI installation is available.

## Trusted Publisher configuration

- Owner: `AssayFlux`
- Repository: `Molecularis`
- Workflow filename: `workflow.yml`
- GitHub environment: `pypi`

Create the GitHub environment `pypi` if it does not exist. Optional required reviewers can provide a final manual gate. No long-lived PyPI API token should be stored in GitHub secrets.

## Workflow safeguards

The workflow is manually dispatched and accepts only the corrected tag `PyPI-v0.1.0-r1`. It checks out that immutable tag, verifies package identity, version and README metadata, builds a wheel and source distribution, runs `twine check --strict`, verifies the built long description and licence files, and publishes through PyPI Trusted Publishing. The workflow is present on `CORE` because GitHub requires a manually dispatched workflow to exist on the default branch.

A successful build job is not a publication. Do not claim PyPI availability until the publish job succeeds and https://pypi.org/project/molecularis/ lists version 0.1.0.
