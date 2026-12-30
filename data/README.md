# data/

Advisory validation inputs for `licence_to_kill` (ROGUE):

- `claim_ledger.yaml` — sourced numeric/algorithmic claims (IMO GT formula,
  seawater density, diesel SFC, DFS cycle enumeration, backward induction)
  mapped to the modules that use them.
- [experiment_plan.yaml](experiment_plan.yaml) retains the six deterministic
  run declarations and all three primary metrics. The repository-level
  [Template plan](../experiment_plan.yaml) describes the reference and
  variant conditions, the directed metric and the expected figures.

This directory holds declarative inputs only. Deterministic analysis outputs
(figures, mission outcomes, variable maps) are regenerated under `output/`
by `src/` and `scripts/`, and are git-ignored.
