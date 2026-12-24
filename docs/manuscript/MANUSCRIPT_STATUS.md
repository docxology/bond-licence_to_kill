# Manuscript Status

- **Project:** bond-licence_to_kill
- **Manuscript title:** Licence to Kill: ROGUE — Special-Agent Mission Software for Laundering-Graph, Vessel-Forensic, Rogue-Policy, Narcotics-Finance, Logistics, and Surveillance Analysis
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/licence_to_kill/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** not pinned here — the status file would go stale on the next commit. Resolve it from the checkout with `git log -1`; the canonical source is the current `main`.
- **Publication decision / evidence boundary:** `config.yaml` `publication:` leaves the repository, journal, volume and pages fields empty and records only the year; it states the metadata is deliberately minimal so the manuscript never announces a deposit that was not made. The root README names the source repository and says no DOI is minted. No DOI is claimed here.
