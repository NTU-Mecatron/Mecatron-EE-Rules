---
name: review-package
description: Generate the review package (schematic PDF, PCB PDF, renders, BOM) for a Mecatron EE project so reviewers need not open KiCad.
---
Output goes to `HDK/<Project>/review/`. Rules: `rules/06-review-and-push.md`. Use KiCad 10 `kicad-cli`. Flags change between versions. Check them with `kicad-cli <command> --help`.
1. `kicad-cli sch export pdf` makes `schematic-<project>.pdf` (all sheets, light theme).
2. `kicad-cli pcb export pdf` makes `pcb-<project>.pdf` (copper, silkscreen and edge layers).
3. `kicad-cli pcb render` makes `render-*.png` (top, bottom, isometric).
4. `kicad-cli sch export bom` makes `bom-<project>.csv` with LCSC numbers.
5. Run `tools/check_repo.py`.
6. In the PR, state what you made and what you did not make.

The layer list and BOM columns are PROPOSED defaults. Ask the maintainer to confirm them.
