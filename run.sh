#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
uv run pytest tests/ --cov=src --cov-fail-under=90
