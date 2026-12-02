# Mecatron-EE-Rules

Org-wide rules, template and checks for every NTU-Mecatron electrical-engineering repo.

- **Rules:** [`rules/`](rules/README.md) — file structure, Mecatron library, schematics, PCB (proposed), components, review/push.
- **Template:** [`template/`](template) — start every new EE repo from this (HDK/SDK/docs, licenses, PR template, CI, agent files).
- **Checks:** [`tools/check_repo.py`](tools/check_repo.py) and the reusable workflow [`.github/workflows/ee-checks.yml`](.github/workflows/ee-checks.yml).
- **Agents:** [`AGENTS.md`](AGENTS.md). **Audit log:** [`AUDIT_LOG.md`](AUDIT_LOG.md).
- Parts library: [Mecatron-Kicad](https://github.com/NTU-Mecatron/Mecatron-Kicad).

## Status / not yet done
- Reusable workflow is callable from other repos now that this repo is public (not yet tested from another repo).
- PCB aesthetics (`rules/04-pcb.md`) have open questions; the `review/` folder path is PROPOSED.
- No automatic sync of `AGENTS.md`/template changes into other repos yet.
- Free private repos cannot enforce branch protection.
