# Mecatron EE Rules

These rules apply to each EE repo of NTU-Mecatron. Each rule has one tag:

- **ENFORCED**: `tools/check_repo.py` and the reusable workflow check it.
- **REVIEW**: a person or an agent checks it in PR review. No tool checks it.
- **PROPOSED**: Claude wrote a draft. The maintainers did not approve it yet.

| File | Topic |
|---|---|
| [01-file-structure.md](01-file-structure.md) | Repo layout, project folders, versions, fabrication outputs |
| [02-library.md](02-library.md) | Use of the Mecatron KiCad library |
| [03-schematics.md](03-schematics.md) | Schematic rules |
| [04-pcb.md](04-pcb.md) | PCB rules |
| [05-components.md](05-components.md) | Component selection |
| [06-review-and-push.md](06-review-and-push.md) | Branches, PRs, review package |

Sources: the original SOP (Mecatron-Kicad PR #14) and rules from the maintainers (2026-12-02). Where the SOP has no rule, this repo marks the rule PROPOSED.
