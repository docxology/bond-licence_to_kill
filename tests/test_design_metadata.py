"""Keep the Template design metadata aligned with the advisory run record."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def _read(path: str) -> dict:
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8"))


def test_design_preserves_the_run_record() -> None:
    profile = _read("domain_profile.yaml")
    plan = _read("experiment_plan.yaml")
    record = _read("data/experiment_plan.yaml")
    assert profile["domain"] == record["project"]
    assert record["codename"] in profile["display_name"]
    assert len(record["runs"]) == len({run["name"] for run in record["runs"]}) == 6
    assert all((ROOT / "src" / profile["domain"] / f"{run['module']}.py").is_file() for run in record["runs"])
    assert plan["baselines"] == [record["baseline"]]
    assert plan["ablations"] == [record["ablation"]]
    assert {item["role"] for item in plan["conditions"]} == {"reference", "variant"}
    assert "data/experiment_plan.yaml" in plan["protocol"]
    assert all(name in plan["protocol"] for name in record["primary_metrics"])
    assert plan["metrics"]["primary"] == {
        "name": "optimal_expected_value",
        "direction": "maximize",
    }
    assert plan["metrics"]["primary"]["name"] in record["primary_metrics"]


def test_figure_paths_resolve_from_both_manuscript_trees() -> None:
    results = ROOT / "docs/manuscript/03_results.md"
    figures = re.findall(r"\]\(([^)]+\.png)\)\{#(fig:[^}]+)\}", results.read_text(encoding="utf-8"))
    assert len({path for path, _ in figures}) == len(figures) == 4
    assert [label for _, label in figures] == _read("experiment_plan.yaml")["expected_figures"]
    assert f"figures: {len(figures)}" in _read("domain_profile.yaml")["artifact_expectations"]
    for path, _ in figures:
        expected = ROOT / "output/figures" / Path(path).name
        assert (results.parent / path).resolve() == expected
        assert (ROOT / "output/manuscript" / path).resolve() == expected
