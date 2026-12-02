# AGENTS.md

Rules for AI agents in this EE repo. Read the org rules: <https://github.com/NTU-Mecatron/Mecatron-EE-Rules> (`rules/`). Summary:
1. Ask when you are not sure. Do not assume.
2. Add an entry to `docs/AUDIT_LOG.md` for each change.
3. Work on a branch. Do not push to `main`. Do not close the PR yourself.
4. Put projects in `HDK/<Name>-vX/`.
5. Use the Mecatron KiCad library. Do not make private copies of library parts.
6. THT parts: hand-soldered, with sourcing. SMD parts: LCSC number, JLCPCB Basic first, 0603 or larger.
7. Each PR needs `HDK/<Project>/review/`: schematic PDF, PCB PDF, renders, BOM. The reviewer must not need KiCad.
8. Schematics: 1.27 mm grid, hierarchical labels, labelled sections, upright text. See `rules/03-schematics.md`.
9. Before you ask for a review, run `python -I tools/check_repo.py` (copy it from the rules repo) or use the PR check.
