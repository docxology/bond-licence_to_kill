# licence_to_kill manuscript — quick reference

`licence_to_kill` (1989) · mission codename **ROGUE**.

- **Sections** `00_abstract` … `07_scope_and_related_work` + `99_references`.
- **Tokens** — injected via `src/licence_to_kill/manuscript_variables.py`.
- **Figures** — four PNGs generated deterministically by
  `src/licence_to_kill/figures/plots.py` into `output/figures/` and
  referenced by `@fig:laundering` / `@fig:vessel` / `@fig:rogue` /
  `@fig:operations`.

## Sections

| File | Section |
| --- | --- |
| [00_abstract.md](00_abstract.md) | Abstract |
| [01_introduction.md](01_introduction.md) | Introduction |
| [02_methodology.md](02_methodology.md) | Methodology |
| [03_results.md](03_results.md) | Results |
| [04_conclusion.md](04_conclusion.md) | Conclusion |
| [05_experimental_setup.md](05_experimental_setup.md) | Experimental setup |
| [06_reproducibility.md](06_reproducibility.md) | Reproducibility |
| [07_scope_and_related_work.md](07_scope_and_related_work.md) | Scope and related work |
| [99_references.md](99_references.md) | References |

## Render

Prerequisites: Python 3.11+ with `uv`; Pandoc 3.x and XeLaTeX for the PDF.

Regenerate everything with:

```bash
uv run python scripts/z_generate_manuscript_variables.py
```

This writes `output/data/mission_results.json`,
`output/data/manuscript_variables.json`, `output/manuscript/*.md`, and
`output/figures/*.png`.

See [`SYNTAX.md`](SYNTAX.md) for the token / citation / figure syntax and
[`AGENTS.md`](AGENTS.md) for maintenance rules.
