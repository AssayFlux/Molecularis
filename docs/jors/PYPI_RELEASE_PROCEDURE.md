# PyPI release record — Molecularis 0.1.0

**PyPI distribution:** `Molecularis` (normalized project URL: `molecularis`)  
**Python import / CLI:** `molecularis`  
**Version:** `0.1.0`  
**Source-preparation branch:** `Publication/Software/002`  
**Release tag:** `PyPI-v0.1.0`  
**Reviewed source commit:** `1f3465ea195ce721f8ed7830e001fe6d4b890c08`  
**Workflow:** `.github/workflows/workflow.yml`  
**Publication workflow run:** [47332381396](https://github.com/AssayFlux/Molecularis/actions/runs/47332381396)  
**Status:** Published by GitHub Actions Trusted Publishing; upload success and PyPI attestation were recorded by the workflow. The workflow log is the primary evidence. A separate post-publication clean-environment installation smoke test remains recommended.

## Published distribution

The publication workflow built one wheel and one source distribution, ran strict Twine validation and package metadata checks, and uploaded both artifacts using PyPI Trusted Publishing (OIDC). The run reported HTTP 200 OK for both uploads and generated a PyPI publishing attestation.

- Project: https://pypi.org/project/molecularis/
- Version: https://pypi.org/project/molecularis/0.1.0/
- Install: `python -m pip install Molecularis==0.1.0`
- Import / CLI: `molecularis`

PyPI normalizes the distribution name to lowercase; the declared project name remains `Molecularis`.

## Release identity and separation

The intended release tag is `PyPI-v0.1.0`, pinned to the reviewed source commit above. The GitHub software release tag `Software-v0.1.0` is a separate release identity and was not replaced by the PyPI tag. The PyPI release workflow is manually dispatched from `CORE` because GitHub requires the workflow definition to exist on the default branch.

The source-preparation branch is `Publication/Software/002`. The JORS branch includes this procedure as submission evidence; it does not own or modify the PyPI publishing workflow.

## Remaining verification

Before journal submission, perform a fresh clean-environment installation from the published index:

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install Molecularis==0.1.0
python -c "import molecularis; print(molecularis.__file__)"
molecularis doctor
molecularis services
```

On Windows, use the corresponding `.venv\\Scripts\\activate` activation command. Record the OS, Python version, command output and date in the submission evidence. A successful upload does not by itself prove that every downstream installation environment works.

Do not claim Conda availability. Optional scientific dependencies, external executables, datasets and model weights remain separately installed and retain their own licences.
