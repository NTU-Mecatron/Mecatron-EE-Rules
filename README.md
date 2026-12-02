# Mecatron-EE-Rules

Rules, template and checks for each electrical (EE) repo of NTU-Mecatron.

- [`rules/`](rules/README.md): file structure, Mecatron library, schematics, PCB, components, review and push.
- [`template/`](template): start each new EE repo from this. It has HDK, SDK, docs, licenses, a PR template, a CI file and agent files.
- [`tools/check_repo.py`](tools/check_repo.py) and the reusable workflow [`.github/workflows/ee-checks.yml`](.github/workflows/ee-checks.yml): automatic checks.
- [`AGENTS.md`](AGENTS.md): rules for AI agents. [`AUDIT_LOG.md`](AUDIT_LOG.md): history of changes.
- Parts library: [Mecatron-Kicad](https://github.com/NTU-Mecatron/Mecatron-Kicad).

## Not done yet
- The workflow can run from other repos (this repo is public). Nobody tested it from another repo.
- The Mecatron mark on the PCB (text, size, place) is not decided. See `rules/04-pcb.md`.
- The `review/` folder path is a proposal.
- Nothing copies `AGENTS.md` or template changes to other repos automatically.
- A free private repo cannot enforce branch protection.
