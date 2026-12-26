# API index — bond-licence_to_kill

`bond-licence_to_kill` provides the `licence_to_kill` package under
`src/licence_to_kill/` and mission-analysis scripts under `scripts/`. See
[AGENTS.md](AGENTS.md) for the frozen-contract rules and
[`../architecture.md`](../architecture.md) for the module responsibilities.

## Frozen protocol surface (`licence_to_kill.mission`)

| Symbol | Notes |
| --- | --- |
| `MissionProvider` | No-arg constructor; `film == "licence_to_kill"`; `brief`, `recon`, `plan`, `execute`, `debrief` |
| `GADGET_REGISTRY` | Eight entries registered at import: seven callables + `network_manifest` |
| `register_gadgets(registry)` | Registers the film's gadgets into a `bond_api` registry |
| `run_rogue_mission(request)` | Convenience end-to-end mission |
| `canonical_domain_inputs()` | The six canonical parameter dictionaries covered by the provenance hash |

## Domain modules (`src/licence_to_kill/`)

| Module | Entry points | Scenario declaration |
| --- | --- | --- |
| `laundering_graph.py` | `analyze_laundering`, `build_sanchez_network`, `TransactionGraph` | `canonical_laundering_params()` |
| `vessel_forensics.py` | `forensic_report`, `anomaly_scan`, `VesselProfile` | `canonical_vessel_params()` |
| `rogue_ops.py` | `solve_optimal_policy`, `build_rogue_model`, `alert_increment`, `escalation_path`, `expected_value_of_policy` | `canonical_rogue_params()` |
| `narcotics_finance.py` | `analyze_narcotics_finance`, `price_chain`, `cash_bills`, `manifest_feasibility` | `canonical_finance_params()` |
| `operations_logistics.py` | `analyze_operations_logistics`, `shortest_path`, `gadget_knapsack`, `trip_plan` | `canonical_logistics_params()` |
| `surveillance.py` | `analyze_surveillance`, `optimal_action_order`, `exact_action_order`, `simulate_sequence` | `canonical_surveillance_params()` |

## Manuscript and scripts

| Surface | Location |
| --- | --- |
| Mission package (six domain cores and `MissionProvider` implementation) | `src/licence_to_kill/` |
| Phase scripts (`mission_brief.py`, `mission_recon.py`, `mission_plan.py`, `mission_execute.py`, `mission_debrief.py`, `00_preflight.py`) | `scripts/` |
| Manuscript variable generation (`generate_variables`, `substitute`) | `src/licence_to_kill/manuscript_variables.py`, `scripts/z_generate_manuscript_variables.py` |
| Tests | `tests/` |
