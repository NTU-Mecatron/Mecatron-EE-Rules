# AGENTS.md — instructions for AI agents in this EE repo

Follow the org rules: <https://github.com/NTU-Mecatron/Mecatron-EE-Rules> (`rules/`). Summary:
- Never assume — ask. Keep an audit log (`docs/AUDIT_LOG.md`) of everything you change.
- Work on a branch; never push to `main`; never close the PR yourself.
- Projects live in `HDK/<Name>-vX/`. Use the Mecatron KiCad library only (no private copies of library parts).
- THT parts: hand-soldered, must have sourcing. SMD: LCSC number, JLCPCB Basic preferred, nothing below 0603.
- Every PR needs `HDK/<Project>/review/` : schematic PDF, PCB PDF, renders, BOM — reviewers must not need KiCad.
- Schematic rules: 1.75 mm grid, hierarchical labels, labelled sections, upright text (see `rules/03-schematics.md`).
- Run `python -I tools/check_repo.py` (copy from the rules repo, or rely on the PR check) before requesting review.
