# Results

All results below are deterministic outputs of the canonical seeded run
(seed {{SEED}}) and are re-computed verbatim by
`src/licence_to_kill/manuscript_variables.py` — the plain numbers you read
are injected tokens, not hand-typed values.

## 3.0 Headline results at a glance

| Domain | Key quantity | Value |
|---|---|---|
| Laundering | Composite layering score | {{LAYERING_SCORE}} |
| Laundering | Integration score | {{INTEGRATION_SCORE}} |
| Vessel | Forensic anomaly score | {{VESSEL_ANOMALY_SCORE}} |
| Rogue | Optimal expected mission value | {{ROGUE_OPTIMAL_VALUE}} |
| Finance | Courier-parcel cash mass | {{FIN_CASH_MASS_KG}} kg |
| Logistics | Cumulative route interdiction risk | {{LOG_ROUTE_RISK}} vs {{LOG_DIRECT_RISK}} direct |
| Surveillance | Probability of completing undetected | {{SURV_SUCCESS}} |

Each row is developed in its own subsection below; the numbers are the same
injected tokens, so the table cannot disagree with the analysis.

## 3.1 Layering and integration in the Sanchez network

The canonical network built by `build_sanchez_network(seed=0)` contains
**{{LAUNDERING_NODES}}** nodes and **{{LAUNDERING_EDGES}}** directed edges,
carrying a placed dirty value of **{{PLACEMENT}}** currency units. The
detectors identify:

- **{{LAUNDERING_CYCLES}}** money-returning cycle(s) — the direct layering loop
  that returns cash through the shell grid;
- **{{LAUNDERING_FUNNELS}}** funnels (collectors that concentrate the flow and
  distributors that scatter it);
- **{{LAUNDERING_PATHS}}** placement→integration chains — the *exact* count,
  not a capped sample: the enumeration bound ({{LAUNDERING_MAX_PATHS}}) sits
  strictly above the true number, so every chain is found and the depth
  component is computed over the full population.

The composite **layering score** is **{{LAYERING_SCORE}}** (of a possible 1),
reflecting the substantial but deliberately incomplete obscuring structure.
The **integration score** is **{{INTEGRATION_SCORE}}**: the placed dirty
value is diluted to that degree by the legitimate exporter flows feeding the
same banks, with a **mixing entropy** of **{{MIXING_ENTROPY}}** nats across
the {{LAUNDERING_SINK_COUNT}} integration sinks.

![Sanchez money-laundering graph; node colour is the dirty-flow share, laid
out left-to-right by laundering stage.](../../output/figures/laundering_network.png){#fig:laundering}

## 3.2 Wavekrest-class vessel forensics

The canonical profile resolves:

| Quantity | Value |
|---|---|
| Enclosed hull volume | {{VESSEL_HULL_VOLUME}} m³ |
| Gross tonnage (IMO) | {{VESSEL_GROSS_TONNAGE}} |
| Draft-predicted displacement | {{VESSEL_DISPLACEMENT}} t |
| Usable fuel | {{VESSEL_FUEL_TONNES}} t |
| Full-tank endurance | {{VESSEL_ENDURANCE_NM}} nm |

The forensic scan flags **{{VESSEL_ANOMALIES}}** anomalies (aggregate score
{{VESSEL_ANOMALY_SCORE}}): a cargo bulk-density inconsistent with boxed fish,
and a declared displacement that disagrees with the draft-predicted value —
consistent with concealed contraband load. The Wavekrest's own physics betray
its cargo before its crew does (@fig:vessel).

![Wavekrest-class forensic profile: hull volume, gross tonnage, fuel, and
draft-predicted displacement.](../../output/figures/vessel_forensics.png){#fig:vessel}

## 3.3 Rogue-00 optimal policy

For the canonical revoked-licence model (horizon {{ROGUE_HORIZON}} steps,
alert ceiling {{ROGUE_ALERT_MAX}}, action card *{{ROGUE_ACTION_CARD}}*), the
dynamic program evaluates **{{ROGUE_POLICY_CELLS}}** state cells and returns:

- an **optimal expected mission value** of **{{ROGUE_OPTIMAL_VALUE}}**;
- a **{{ROGUE_FIRST_ACTION}}** opening — the least-escalating intensity,
  confirming that a revoked-licence operator must build capability
  surreptitiously before any overt strike;
- a close on **{{ROGUE_LAST_ACTION}}**. The optimal policy holds the
  least-visible intensity for the first nine steps and spends its escalation
  on the final step, when there is no remaining future for the raised alert to
  damage — the classic finite-horizon end effect, arrived at here without
  being written in;
- a **peak blowback hazard** of **{{ROGUE_PEAK_BLOWBACK}}**, reached on the
  last step, and a **peak alert** of **{{ROGUE_PEAK_ALERT}}** —
  the level the closing overt action *leaves behind*, which is therefore
  also the terminal alert ({{ROGUE_TERMINAL_ALERT}}) (@fig:rogue).

Stealth is not free: the alert lattice resolves half units, so the stealth
intensity's visibility ({{ROGUE_STEALTH_VISIBILITY}}) adds
{{ROGUE_ALERT_STEP}} alert on every step it is used. Under the optimal
policy the alert each step is *entered* with therefore climbs from 0.0 to
4.5 over the nine stealth steps, and the closing overt action lifts it to
7.5. The blowback hazard the operator faces climbs on **both accumulated
exposure and accumulated alert**, reaching {{ROGUE_PEAK_BLOWBACK}} on the
last step; the expected mission value is negative because the escalating
hazard prices blowback losses above the modest stealth gains. Taking the peak
over the alert each step is entered with (4.5) would understate the closing
overt escalation, which is why `peak_alert` is taken over the level each
action leaves behind.

![Rogue-00 escalation under the optimal policy. Two alert series are drawn:
the level each step is *entered* with (climbing by {{ROGUE_ALERT_STEP}} per
stealth step) and the level each step's own action *leaves behind* — the
second shows the closing overt escalation. Exposure, alert, and the blowback
hazard climb throughout.](../../output/figures/rogue_escalation.png){#fig:rogue}

## 3.4 Narcotics-finance economics

The canonical courier parcel is valued at **${{FIN_VALUE_USD}}** in
**${{FIN_DENOMINATION}}** notes — **{{FIN_BILLS}}** bills. US-currency note
physics give a bulk-cash mass of **{{FIN_CASH_MASS_KG}} kg** and a volume of
just **{{FIN_CASH_VOLUME_M3}} m³** (bulk density ≈ {{FIN_CASH_DENSITY}}
kg/m³). From a base production cost of **${{FIN_BASE_COST_PER_KG}}**/kg the
supply chain ({{FIN_STAGE_LADDER}}) prices a kilogram at
**${{FIN_WHOLESALE_PER_KG}}** wholesale and **${{FIN_STREET_PER_KG}}** at
street level (**${{FIN_STREET_PER_GRAM}}** per gram), or
**${{FIN_STREET_PURE_GRAM}}** per *pure* gram at {{FIN_PURITY}} purity — the
same value is quietly present at every stage.

Against the Wavekrest-class hold ({{FIN_HOLD_VOLUME_M3}} m³,
{{FIN_HOLD_MASS_T}} t usable mass), the manifest is feasible:
**{{FIN_MANIFEST_FEASIBLE}}**, and the parcel needs **{{FIN_TRIPS}}** trip(s).
The money is compact; the hard constraint is the cover cargo that must blend
with it — not the cash itself.

## 3.5 Operations logistics

Risk-optimal routing over the campaign network returns the layered path
**{{LOG_ROUTE}}** ({{LOG_ROUTE_LEGS}} legs, {{LOG_ROUTE_NM}} nm, costing
**${{LOG_ROUTE_COST}}**) with a cumulative interdiction risk of
**{{LOG_ROUTE_RISK}}** — against **{{LOG_DIRECT_RISK}}** for the direct
single leg, a **{{LOG_RISK_REDUCTION}}** reduction — the same pairing the
finance graph demonstrates in the money layer (@fig:operations). The voyage
requires **{{LOG_REFUELS}}** refuelling stops (against the Wavekrest's
{{LOG_ENDURANCE_NM}} nm endurance at {{LOG_SPEED_KNOTS}} kn) for roughly
**{{LOG_TRIP_DAYS}}** days at sea (**{{LOG_TRIP_HOURS}}** hours). The gadget
loadout under a {{LOG_CAPACITY_KG}} kg budget selects
**{{LOG_KNAPSACK_ITEMS}}** of {{LOG_GADGET_CANDIDATES}} candidates
(including the Walther PPK, explosive charges, and the stinger missile)
worth **{{LOG_KNAPSACK_VALUE}}** mission points at
**{{LOG_KNAPSACK_WEIGHT}} kg**, computed by exact 0/1-knapsack dynamic
programming over the full capacity lattice.

The canonical gadget set is chosen so the exactness is observable on the
film's own data. A greedy value-density pass instead packs
**{{LOG_GREEDY_ITEMS}}** items (the Walther PPK, surveillance kit, diving
gear, and first aid) worth **{{LOG_GREEDY_VALUE}}** mission points at
**{{LOG_GREEDY_WEIGHT}} kg**: its third pick, the dense diving gear
(11 kg, 19 points), blocks both 12 kg, 20-point items, so greedy leaves
**{{LOG_GREEDY_GAP}}** points on the table. The divergence and the exact
DP's strict advantage are pinned by
`tests/test_operations_logistics.py::test_greedy_is_strictly_suboptimal_on_the_canonical_instance`;
`test_greedy_value_density_is_suboptimal_on_a_counterexample` additionally
keeps the instance-independent guarantee checked on a separate constructed
case.

![ROGUE operations network with the risk-optimal route highlighted against
the direct single leg.](../../output/figures/operations_logistics.png){#fig:operations}

## 3.6 Surveillance and watchlist

Across the **{{SURV_ACTION_COUNT}}**-action covert campaign, the
survival-optimal order — opening with *{{SURV_FIRST_ACTION}}*, the lowest-
signature move, and closing with *{{SURV_LAST_ACTION}}* — achieves a
probability of completing undetected of **{{SURV_SUCCESS}}**. Cumulative
detection crosses the {{SURV_THRESHOLD}} threshold on the
**{{SURV_COMPROMISE_STEP_ONE}}**th action, and the peak step hazard reaches
**{{SURV_PEAK_HAZARD}}**: the adversary's watchlist eventually prices the
campaign in, and the operator wins only by doing the cheaply-detectable work
first and the compounding-mistake last.

Because {{SURV_ACTION_COUNT}} ≤ {{SURV_EXACT_LIMIT}}, this ordering is the
exhaustively-verified optimum rather than the ratio-rule heuristic — no
permutation of these actions survives more often.

