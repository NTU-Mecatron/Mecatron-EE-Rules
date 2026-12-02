# Mecatron EE Rules

Rules for every electrical-engineering (EE) repo in NTU-Mecatron. Status of each rule:

- **ENFORCED** — checked mechanically by `tools/check_repo.py` / the reusable workflow.
- **REVIEW** — a human (or agent) checks it in PR review; no tool checks it.
- **PROPOSED** — drafted by Claude for the maintainers to accept or edit; not yet policy.

| File | Topic |
|---|---|
| [01-file-structure.md](01-file-structure.md) | Repo layout, project folders, versions, fabrication outputs |
| [02-library.md](02-library.md) | Mandatory use of the Mecatron KiCad library |
| [03-schematics.md](03-schematics.md) | Schematic conventions and aesthetics |
| [04-pcb.md](04-pcb.md) | PCB aesthetics (maintainer-supplied; open questions listed) |
| [05-components.md](05-components.md) | Component selection: THT, SMD, JLCPCB, sizes |
| [06-review-and-push.md](06-review-and-push.md) | Branching, PRs, the review package |

Source: the original SOP (Mecatron-Kicad PR #14, `docs/SOP.md`) plus rules stated by the maintainers on 2026-12-02.
Where the SOP is silent the rule is marked PROPOSED rather than invented as policy.
