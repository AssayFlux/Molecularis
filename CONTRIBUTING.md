# Contributing to Molecularis

Thank you for considering a contribution.

## Before changing code

1. Read the project README and the relevant service ENGINE.md, RULEBOOK.md and ACCEPTANCE.md files.
2. Check the current P0 acceptance report and platform audit before changing execution, data, network or learning behaviour.
3. Open an issue or discussion for substantial architectural changes so the intended scope and acceptance criteria are explicit.
4. Do not add confidential, patient, restricted or unreviewed data, model weights or credentials.

## Development setup

The project uses a Python package rooted under python/ and a pyproject.toml at the repository root. The declared Python floor is 3.10. Create an isolated virtual environment, install the development extra and follow the commands maintained in the README and relevant service documentation.

Typical validation commands:

```bash
python -m pip install -e ".[dev]"
PYTHONPATH=python pytest -q
python scripts/validate_schemas.py
ruff check python tests
```

Optional service integrations may require additional extras or external executables. Report exactly which optional profiles were installed and tested.

## Pull requests

- Keep changes focused and explain the scientific/software motivation.
- Add or update tests for behaviour changes.
- Update schemas, service manifests, Rulebooks and acceptance records together when contracts change.
- Preserve deterministic fixtures and avoid network-dependent tests unless explicitly designed and approved.
- Include test commands, results, environment details and known limitations in the pull request.
- Do not describe engineering tests as independent scientific validation.
- Do not claim P0, service or scientific acceptance unless the corresponding evidence and approval are recorded.

## Data, models and external tools

Every external dataset, model, binary and adapter must have traceable source, version, checksum where applicable, license and permission status. Unknown permissions fail closed. Do not introduce restricted data or enable external model-provider egress through a code contribution.

## Security reports

Do not publish exploitable details in a public issue. Use GitHub's private vulnerability reporting mechanism if enabled for this repository, or contact the repository owner through an appropriate private channel.
