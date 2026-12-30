# docs/api/ — agent notes for bond-licence_to_kill

Scope: the public API reference for the `licence_to_kill` package. This
directory documents contracts and entry points; it does not define them. The
binding rules live in [`../agent_instructions.md`](../agent_instructions.md),
the module-by-module architecture in [`../architecture.md`](../architecture.md),
and the protocol details in [`../../README.md`](../../README.md).

## Frozen protocol surface (`licence_to_kill.mission`)

Consumed across package boundaries by `bond-cli`, the coordinator, and the
orchestrator. **Additive changes only** — never rename, remove, or reshape:

- `MissionProvider()` — no-arg construction; slug `licence_to_kill` is
  discovered through `bond_api.discovery.load_provider` and exposed as
  `provider.film`.
- Five lifecycle methods: `brief() -> MissionBrief`, `recon(request) ->
  ReconReport`, `plan(brief) -> MissionPlan`, `execute(plan) ->
  MissionOutcome`, `debrief(outcome) -> Debrief`.
- `GADGET_REGISTRY` — populated at import with eight entries under the film
  slug: seven callables (`laundering_analyzer`, `laundering_network`,
  `vessel_forensics`, `rogue_risk_model`, `narcotics_finance`,
  `operations_router`, `surveillance_model`) plus the `network_manifest`
  payload. New gadgets may be added; existing names and payload shapes stay.
- `register_gadgets(registry)` and `run_rogue_mission(request)`.
- `canonical_domain_inputs()` — the single source of the six
  `canonical_*_params()` dictionaries that `Provenance.input_hash` covers.

`MissionOutcome` carries deterministic `Provenance` (`package_version`,
`seed = 0`, `wall_time_s = 0.0`, SHA-256 `input_hash`); no wall clock is
allowed on any persisted artifact.

## Domain module entry points (`src/licence_to_kill/`)

| Module | Primary entry points | Scenario declaration |
| --- | --- | --- |
| `laundering_graph.py` | `analyze_laundering`, `build_sanchez_network`, `TransactionGraph` | `canonical_laundering_params()` |
| `vessel_forensics.py` | `forensic_report`, `anomaly_scan`, `VesselProfile` | `canonical_vessel_params()` |
| `rogue_ops.py` | `build_rogue_model`, `solve_optimal_policy`, `alert_increment`, `next_alert_cell`, `escalation_path`, `expected_value_of_policy` | `canonical_rogue_params()` |
| `narcotics_finance.py` | `analyze_narcotics_finance`, `price_chain`, `cash_bills`, `manifest_feasibility` | `canonical_finance_params()` |
| `operations_logistics.py` | `analyze_operations_logistics`, `shortest_path`, `gadget_knapsack`, `trip_plan` | `canonical_logistics_params()` |
| `surveillance.py` | `analyze_surveillance`, `optimal_action_order`, `exact_action_order`, `simulate_sequence` | `canonical_surveillance_params()` |

All six modules are pure: they import neither `bond_api` nor infrastructure
packages. `mission.py` is the only module importing `bond_api`.

## Manuscript token interface

- In [`manuscript_variables.py`](../../src/licence_to_kill/manuscript_variables.py),
  `generate_variables()` maps bare token names to strings.
  `substitute(text, tokens)` replaces names enclosed in double braces and
  leaves unknown names intact so the caller can detect unresolved values.
  `load_mission_config()` reads [config.yaml](../manuscript/config.yaml).
- Every result and parameter shown in the manuscript is a token — no
  hand-authored numbers. Tokens are generated from the same
  `canonical_*_params()` functions the mission uses.
- `scripts/z_generate_manuscript_variables.py` is the thin CLI that hydrates
  `output/data/manuscript_variables.json`, the resolved manuscript sections,
  and the figures. `docs/manuscript/config.yaml`'s `mission:` block is a
  declared mirror pinned by `tests/test_canonical_params.py`.
- Markup and section conventions: [`../manuscript/SYNTAX.md`](../manuscript/SYNTAX.md)
  and [`../manuscript/AGENTS.md`](../manuscript/AGENTS.md).

## Editing rules for this directory

- Keep `README.md` as the overview, `index.md` as the surface index, and this
  file as the agent-facing contract summary.
- If a frozen name, gadget name, or token interface changes anywhere else,
  update the docs here in the same change — and expect
  `tests/test_mission.py` and `tests/test_manuscript_variables.py` to catch
  drift if the contract actually moved.
