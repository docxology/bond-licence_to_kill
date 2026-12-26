# Testing

CI runs `uv run ruff check`, `uv run ruff format --check`, `uv run mypy`, `uv run pytest tests/ --cov=src --cov-fail-under=90`, and the vendor provenance check.

Run the local test checks with:

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90
```

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.
