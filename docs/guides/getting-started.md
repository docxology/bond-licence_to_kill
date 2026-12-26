# Getting started

Licence to Kill: ROGUE — deterministic special-agent mission software spanning six domain cores behind the frozen BOND-API MissionProvider protocol.

## Install and run local checks

```bash
uv sync --locked --extra dev
uv run python scripts/00_preflight.py
```

## Verification

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90
```

Inspect [../verification.md](../verification.md) for what each check proves and
[../repository-standard.md](../repository-standard.md) for the repository
contract. See [../README.md](../README.md) for the documentation front door.
