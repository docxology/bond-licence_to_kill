"""Real-data tests for the rogue-00 risk model (escalation + blowback DP).

Deterministic arithmetic only: the DP, logistic hazard, and escalation
projection are all exact and reproducible. No mocks, no RNG.
"""

from __future__ import annotations

import itertools
from dataclasses import replace

import pytest

from licence_to_kill.rogue_ops import (
    ALERT_SCALE,
    ALERT_STEP,
    DEFAULT_ACTIONS,
    RogueModel,
    RogueReport,
    alert_from_cell,
    alert_increment,
    blowback_probability,
    build_rogue_model,
    canonical_rogue_params,
    escalation_path,
    expected_value_of_policy,
    exposure_from_cell,
    next_alert,
    next_alert_cell,
    next_exposure_cell,
    solve_optimal_policy,
)


def test_build_rogue_model_canonical():
    m = build_rogue_model()
    assert m.actions == DEFAULT_ACTIONS
    assert m.horizon == 10
    assert m.alert_max == 10
    assert m.beta_0 == -5.0


def test_rogue_model_validation_errors():
    with pytest.raises(ValueError):
        build_rogue_model(horizon=0)
    with pytest.raises(ValueError):
        build_rogue_model(alert_max=0)
    with pytest.raises(ValueError):
        RogueModel(
            horizon=5,
            alert_max=5,
            actions=("a",),
            visibility=(1.0,),
            gain=(1.0, 2.0),
            beta_0=0,
            beta_alert=0,
            beta_exposure=0,
            loss_on_blowback=1,
        )
    with pytest.raises(ValueError):
        RogueModel(
            horizon=5,
            alert_max=5,
            actions=(),
            visibility=(),
            gain=(),
            beta_0=0,
            beta_alert=0,
            beta_exposure=0,
            loss_on_blowback=1,
        )
    with pytest.raises(ValueError):
        RogueModel(
            horizon=5,
            alert_max=5,
            actions=("a",),
            visibility=(-1.0,),
            gain=(1.0,),
            beta_0=0,
            beta_alert=0,
            beta_exposure=0,
            loss_on_blowback=1,
        )
    with pytest.raises(ValueError):
        RogueModel(
            horizon=5,
            alert_max=5,
            actions=("a",),
            visibility=(0.3,),
            gain=(1.0,),
            beta_0=0,
            beta_alert=0,
            beta_exposure=0,
            loss_on_blowback=1,
        )
    with pytest.raises(ValueError):
        RogueModel(
            horizon=5,
            alert_max=5,
            actions=("a",),
            visibility=(1.0,),
            gain=(1.0,),
            beta_0=0,
            beta_alert=0,
            beta_exposure=0,
            loss_on_blowback=1,
            exposure_cap=0,
        )


def test_blowback_probability_bounds_and_branches():
    m = build_rogue_model()
    assert 0.0 < blowback_probability(0, 0, m) < 1.0
    # z >= 0 branch (large alert + exposure pulls the logistic numerator up)
    assert blowback_probability(10, 20, m) > 0.99
    # monotonic increasing in alert and exposure
    assert blowback_probability(2, 0, m) > blowback_probability(1, 0, m)
    assert blowback_probability(0, 2, m) > blowback_probability(0, 1, m)


def test_escalation_path_updates_state():
    m = build_rogue_model()
    path = escalation_path(m, [0, 1, 2])
    assert len(path) == 3
    assert path[0]["step"] == 0
    assert path[0]["alert"] == 0.0
    # the projection uses the DP's half-unit alert lattice, not raw visibility
    assert path[1]["alert"] == pytest.approx(alert_increment(m, 0) * ALERT_STEP)
    assert path[2]["alert"] == pytest.approx((alert_increment(m, 0) + alert_increment(m, 1)) * ALERT_STEP)
    assert 0.0 < float(path[0]["blowback"]) < 1.0


def test_expected_value_of_policy():
    m = build_rogue_model()
    value, path = expected_value_of_policy(m, [0, 0, 0, 0])
    # deterministic: same policy gives the same value
    value2, _ = expected_value_of_policy(m, [0, 0, 0, 0])
    assert value == pytest.approx(value2)
    assert len(path) == 4


def test_dp_beats_naive_policy():
    m = build_rogue_model()
    optimal = solve_optimal_policy(m).optimal_value
    naive, _ = expected_value_of_policy(m, [2] * m.horizon)  # all-overt
    assert optimal >= naive - 1e-9


def test_solve_optimal_policy_report():
    m = build_rogue_model()
    r = solve_optimal_policy(m)
    assert isinstance(r, RogueReport)
    # Re-derived on the half-unit alert lattice (stealth contributes 0.5 alert
    # per step, not 0). Exact optimum checked against all 3^10 policies in
    # ``test_dp_dominates_every_constant_policy`` and the exhaustive sweep below.
    assert r.optimal_value == pytest.approx(-13.2126, abs=0.01)
    assert r.first_action == "stealth"
    assert r.peak_blowback == pytest.approx(0.9569, abs=0.01)
    assert len(r.escalation) == m.horizon
    assert r.alert_step == pytest.approx(ALERT_STEP)
    assert r.alert_states == m.alert_max * ALERT_SCALE + 1
    assert r.policy_cells == m.horizon * r.alert_states * (m.exposure_cap + 1)
    assert r.actions == DEFAULT_ACTIONS


def test_solve_optimal_policy_deterministic():
    a = solve_optimal_policy(build_rogue_model()).as_dict()
    b = solve_optimal_policy(build_rogue_model()).as_dict()
    assert a == b


def test_solve_optimal_policy_horizon_two():
    # a short horizon still returns a valid policy and non-empty escalation
    r = solve_optimal_policy(build_rogue_model(horizon=2))
    assert len(r.escalation) == 2
    assert r.horizon == 2


def test_alert_transition_is_shared_and_resolves_sub_unit_visibility():
    """One definition of the alert transition, used by DP and projection alike.

    The DP optimises over the half-integer alert lattice (``ALERT_STEP = 0.5``),
    so a sub-unit visibility such as the canonical stealth action (0.5) raises
    alert by one lattice cell (0.5), never zero. Before the half-unit lattice,
    ``int(visibility)`` truncated stealth to 0 and the DP, projection and
    valuation all inherited a "stealth is free" artefact.
    """
    m = build_rogue_model()
    assert ALERT_STEP == pytest.approx(0.5)
    assert alert_increment(m, 0) == 1  # stealth 0.5 → 1 cell (0.5 alert)
    assert alert_increment(m, 1) == 3  # covert 1.5 → 3 cells (1.5 alert)
    assert alert_increment(m, 2) == 6  # overt 3.0 → 6 cells (3.0 alert)
    assert next_alert(0.0, m, 0) == pytest.approx(0.5)
    assert next_alert(0.0, m, 2) == pytest.approx(3.0)
    assert next_alert_cell(0, m, 0) == 1
    assert alert_from_cell(next_alert_cell(0, m, 2), m) == pytest.approx(next_alert(0.0, m, 2))
    # the clamp at alert_max holds on both the cell and physical APIs
    assert next_alert(float(m.alert_max), m, 2) == pytest.approx(float(m.alert_max))
    assert next_alert_cell(m.alert_cells - 1, m, 2) == m.alert_cells - 1


def test_sub_unit_visibility_action_produces_nonzero_alert_increase():
    """Regression for C1: stealth (visibility 0.5) must raise alert, not vanish."""
    m = build_rogue_model()
    assert m.visibility[0] < 1.0
    assert alert_increment(m, 0) > 0
    assert next_alert(0.0, m, 0) - 0.0 == pytest.approx(0.5)
    path = escalation_path(m, [0])
    assert float(path[0]["alert"]) == 0.0
    assert float(path[0]["alert_after"]) == pytest.approx(0.5)
    # And the DP's own optimal sequence is priced with that escalation: the
    # first stealth step enters at 0.0 and leaves alert behind at 0.5.
    report = solve_optimal_policy(m)
    assert report.escalation[0]["alert"] == pytest.approx(0.0)
    assert report.escalation[0]["alert_after"] == pytest.approx(0.5)


def test_dp_value_equals_replayed_optimal_sequence():
    """Replaying the DP's own action sequence must reproduce its value exactly.

    This is the real oracle for the DP: it only holds when the lattice
    transition and the projection transition are the same function. It fails
    outright if they diverge, which is exactly the defect the shared
    ``next_alert`` removed.
    """
    m = build_rogue_model()
    report = solve_optimal_policy(m)
    index = {name: i for i, name in enumerate(m.actions)}
    sequence = [index[str(step["action"])] for step in report.escalation]
    replayed, _ = expected_value_of_policy(m, sequence)
    assert replayed == pytest.approx(report.optimal_value, abs=1e-9)


def test_exposure_transition_is_shared_and_capped():
    """One exposure transition, used by the DP and the projection helpers alike.

    The DP quantises exposure onto ``exposure_cap + 1`` cells; the replay
    helpers must clamp identically or the two describe different processes.
    """
    m = build_rogue_model()
    assert exposure_from_cell(0, m) == pytest.approx(0.0)
    assert exposure_from_cell(3, m) == pytest.approx(3.0 * m.exposure_step)
    assert next_exposure_cell(0, m) == 1
    assert next_exposure_cell(m.exposure_cap, m) == m.exposure_cap


def test_escalation_exposure_is_capped():
    """Reported exposure stops at the cap instead of accumulating without bound."""
    m = replace(build_rogue_model(horizon=4), exposure_cap=2)
    path = escalation_path(m, [0, 0, 0, 0])
    assert [step["exposure"] for step in path] == [0.0, 1.0, 2.0, 2.0]


def test_exposure_cap_is_shared_by_dp_and_replay():
    """``horizon > exposure_cap`` must still replay to the DP's exact value.

    Before the shared exposure transition the replay kept charging
    ``escalation_loss`` on exposure the DP had already saturated, so a valid
    model with ``horizon > exposure_cap`` diverged silently (DP 8.90 vs replay
    -64.56 with cap 5 / horizon 25).
    """
    m = replace(build_rogue_model(horizon=25, alert_max=10), exposure_cap=5)
    report = solve_optimal_policy(m)
    index = {name: i for i, name in enumerate(m.actions)}
    sequence = [index[str(step["action"])] for step in report.escalation]
    replayed, path = expected_value_of_policy(m, sequence)
    assert replayed == pytest.approx(report.optimal_value, abs=1e-9)
    assert max(float(step["exposure"]) for step in path) == pytest.approx(float(m.exposure_cap))
    assert max(float(step["exposure"]) for step in report.escalation) <= m.exposure_cap


def test_peak_alert_records_the_final_action_consequence():
    """``peak_alert`` must see the escalation the optimal policy actually buys.

    On the half-unit alert lattice the canonical optimum is nine stealth steps
    (each adding 0.5 alert) then one overt close: every row's *entering* alert
    climbs from 0.0 to 4.5, and the closing overt action leaves 7.5 behind.
    A peak taken over entering alert alone would report 4.5 and miss the
    closing escalation; ``peak_alert`` and ``terminal_alert`` must report 7.5.
    """
    m = build_rogue_model()
    r = solve_optimal_policy(m)
    entering_peak = max(float(step["alert"]) for step in r.escalation)
    assert entering_peak == pytest.approx(4.5, abs=1e-9)
    assert r.peak_alert == pytest.approx(entering_peak + alert_increment(m, 2) * ALERT_STEP)
    assert r.peak_alert == pytest.approx(7.5)
    assert r.peak_alert > entering_peak
    assert r.terminal_alert == pytest.approx(r.peak_alert)
    assert str(r.escalation[-1]["action"]) == "overt"


def test_alert_after_is_the_next_row_entering_alert():
    """``alert_after`` is the same transition the DP uses, one row early."""
    m = build_rogue_model()
    path = escalation_path(m, [1, 2, 0])
    for previous, following in zip(path, path[1:]):
        assert previous["alert_after"] == following["alert"]
    assert path[-1]["alert_after"] == pytest.approx(
        (alert_increment(m, 1) + alert_increment(m, 2) + alert_increment(m, 0)) * ALERT_STEP
    )


def test_peak_alert_is_not_constant_across_policies():
    """A non-escalating policy and an escalating one must not report the same peak."""
    m = build_rogue_model(horizon=3)
    quiet = escalation_path(m, [0, 0, 0])
    loud = escalation_path(m, [2, 2, 2])
    # stealth is not free: three stealth steps leave alert at 1.5
    assert max(float(s["alert_after"]) for s in quiet) == pytest.approx(1.5)
    assert max(float(s["alert_after"]) for s in loud) == pytest.approx(9.0)


def test_dp_dominates_every_constant_policy():
    """The optimum must be >= every fixed-intensity policy, not just all-overt."""
    m = build_rogue_model()
    optimal = solve_optimal_policy(m).optimal_value
    for action_idx in range(len(m.actions)):
        constant, _ = expected_value_of_policy(m, [action_idx] * m.horizon)
        assert optimal >= constant - 1e-9


def test_dp_dominates_every_policy_on_the_canonical_horizon():
    """Brute-force check: the DP value is the maximum over all 3^10 policies."""
    m = build_rogue_model()
    optimal = solve_optimal_policy(m).optimal_value
    best = max(
        expected_value_of_policy(m, list(sequence))[0]
        for sequence in itertools.product(range(len(m.actions)), repeat=m.horizon)
    )
    assert optimal == pytest.approx(best, abs=1e-12)


def test_canonical_rogue_params_expose_the_lattice():
    params = canonical_rogue_params()
    model = params["model"]
    assert params["horizon"] == model.horizon
    assert params["alert_max"] == model.alert_max
    assert params["exposure_cap"] == model.exposure_cap
    assert params["actions"] == model.actions
