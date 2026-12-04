# PyPI release procedure — Molecularis 0.1.0

**Distribution:** `molecularis-workbench`  
**Version:** `0.1.0`  
**Source:** immutable tag `Software-v0.1.0`  
**Workflow:** `.github/workflows/publish-pypi.yml`  
**Status:** prepared; not uploaded to PyPI.

## What is already in place

- The project metadata declares the distribution name and version in `pyproject.toml`.
- The existing CI package-build job builds a wheel and source distribution, checks that both contain the Apache-2.0 license and third-party notices, installs the wheel in a clean virtual environment, imports `molecularis`, and invokes the CLI help.
- The dedicated publication workflow is restricted to the immutable `Software-v0.1.0` tag. It builds both distributions, runs `twine check --strict`, verifies metadata and license files, and publishes with PyPI Trusted Publishing (OIDC), not a long-lived API token.
- Upload requires an explicit manual workflow dispatch with `confirm_publish=publish`.

## One-time PyPI account setup

1. Sign in to the PyPI account that will own the project.
2. Open **Publishing** under account management and add a pending trusted publisher:
   - Owner: `AssayFlux`
   - Repository: `Molecularis`
   - Workflow filename: `publish-pypi.yml`
   - Environment name: `pypi`
3. If the project name is not yet registered, use PyPI's pending-publisher flow for a new project. If the name is already owned by another account, stop; do not attempt to claim or rename it without resolving the name conflict.
4. In GitHub Actions, select **Publish Molecularis to PyPI**, choose the JORS preparation branch so this workflow definition is loaded, keep `release_ref=Software-v0.1.0`, and type `publish` only when ready to upload.
5. After the workflow succeeds, verify the project page and uploaded file hashes directly on PyPI. Then update the JORS manuscript Availability section and readiness checklist with the real project URL and verified upload date.

## Safety

The workflow is tag-pinned and OIDC-based. It does not publish from the moving JORS branch, does not accept arbitrary tags, and does not require a PyPI token in GitHub secrets. A successful build job alone is not a publication. Do not claim PyPI availability until the publish job succeeds and the project page lists version 0.1.0.
