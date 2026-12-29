# Changelog

All notable changes to `bond-licence_to_kill` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Calendar Versioning](https://calver.org/).

## [Unreleased]

### Added

- `docs/api/AGENTS.md` documents the frozen `MissionProvider` contract, domain module entry points, and manuscript token interface; `docs/api/README.md` and `docs/api/index.md` now link it and enumerate the API surfaces. `README.md` links `CHANGELOG.md`.

### Changed

- CI now syncs with `uv sync --locked --extra dev` and runs every gate with `uv run --locked`, so a stale `uv.lock` fails the workflow instead of being silently refreshed; README and getting-started quick start now use the locked sync.

### Changed

- Rogue-00 policy DP now uses a half-interval alert lattice (`ALERT_STEP = 0.5`, 21 states) so a sub-unit visibility such as stealth (0.5) raises alert instead of truncating to zero. Re-derived canonical `ROGUE_*` tokens and updated the manuscript methodology, results, setup, scope, and architecture docs (TODO C1).
- Canonical logistics gadget set is now a greedy trap: exact DP 46 points / 24.7 kg vs greedy 36 points / 17.7 kg. Added `greedy_value_density` reference heuristic and `LOG_GREEDY_*` tokens, re-derived `LOG_KNAPSACK_*`, and updated the results prose (TODO E1).

### Fixed

- Include the `bond-api` README’s linked `TODO.md` in the vendor copy and its checks. The new upstream pin preserves all previously copied files.

## [2026.12.29] (planned)

### Changed

- Use calendar versions in the form `YYYY.MM.DD`, with an optional same-day revision. Earlier release identifiers remain unchanged.

## [0.1.0] - 2026-12-26

### Added

- Adopted the docxology public-repository standard documentation surfaces: guides, API reference index, verification record, compliance profile, and manuscript metadata.
- Aligned package, citation, changelog, and manuscript metadata at version `0.1.0`.
