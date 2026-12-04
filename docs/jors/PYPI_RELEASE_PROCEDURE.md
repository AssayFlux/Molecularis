# PyPI release procedure — Molecularis 0.1.0

**PyPI distribution:** `Molecularis` (normalized project URL: `molecularis`)  
**Python import / CLI:** `molecularis`  
**Version:** `0.1.0`  
**Source branch prepared:** `Publication/Software/002`  
**Release tag:** `PyPI-v0.1.0`  
**Corrected source commit:** `1f3465ea195ce721f8ed7830e001fe6d4b890c08`  
**Workflow:** `.github/workflows/workflow.yml`  
**Status:** Corrected README metadata committed; replacement of the PyPI tag, workflow run, and upload verification remain pending.

## Identity and versioning

The original Zenodo archive and Git tag `Software-v0.1.0` remain unchanged. The single intended PyPI release tag is `PyPI-v0.1.0`, and it must resolve to the corrected source commit shown above. The tag is being deliberately replaced because its previous target produced a failed strict Twine check. No `r1` or alternate release tag is used.

The source-preparation branch declares:

```toml
[project]
name = "Molecularis"
version = "0.1.0"
readme = { file = "README.md", content-type = "text/markdown" }
```

The README is included as the package long description, with Markdown content type. The import package and console command remain `molecularis`. PyPI normalizes the distribution name to lowercase, so the project URL is https://pypi.org/project/molecularis/ and the install command is `python -m pip install molecularis==0.1.0`.

## Release gates

1. Replace `PyPI-v0.1.0` so it points exactly to corrected source commit `1f3465ea195ce721f8ed7830e001fe6d4b890c08`.
2. Verify the remote tag target before dispatch.
3. Run the manually dispatched package workflow from the default branch `CORE`, using `release_ref=PyPI-v0.1.0` and `confirm_publish=publish`.
4. Confirm the workflow verifies the exact commit, project identity/version and README metadata, builds one wheel and one source distribution, passes `twine check --strict`, and verifies long-description and licence metadata in both artifacts.
5. Confirm the publish job succeeds using PyPI Trusted Publishing (OIDC).
6. Verify the published project page, version, wheel and source distribution on PyPI. Only then update the manuscript to state that PyPI installation is available.

## Trusted Publisher configuration

- Owner: `AssayFlux`
- Repository: `Molecularis`
- Workflow filename: `workflow.yml`
- GitHub environment: `pypi`

Create the GitHub environment `pypi` if it does not exist. Optional required reviewers can provide a final manual gate. No long-lived PyPI API token should be stored in GitHub secrets.

## Workflow safeguards

The workflow is manually dispatched and accepts only `PyPI-v0.1.0`. It checks out that tag and independently verifies that HEAD equals the reviewed corrected source commit. It verifies package identity, version and README metadata, builds a wheel and source distribution, runs `twine check --strict`, verifies the built long description and licence files, and publishes through PyPI Trusted Publishing. The workflow is present on `CORE` because GitHub requires a manually dispatched workflow to exist on the default branch.

A successful build job is not a publication. Do not claim PyPI availability until the publish job succeeds and https://pypi.org/project/molecularis/ lists version 0.1.0.
