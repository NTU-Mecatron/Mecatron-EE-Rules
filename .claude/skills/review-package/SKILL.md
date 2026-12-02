---
name: review-package
description: Generate the review package (schematic PDF, PCB PDF, renders, BOM) for a Mecatron EE project so reviewers need not open KiCad.
---
Per `rules/06-review-and-push.md`, into `HDK/<Project>/review/` using KiCad 10 `kicad-cli` (check flags with `kicad-cli <cmd> --help`; they differ between versions):
- `kicad-cli sch export pdf` -> `schematic-<project>.pdf` (all sheets, light theme)
- `kicad-cli pcb export pdf` (all copper + silk + edge layers) -> `pcb-<project>.pdf`
- `kicad-cli pcb render` (top, bottom, iso) -> `render-*.png`
- `kicad-cli sch export bom` (or the fab plugin's BOM) -> `bom-<project>.csv` with LCSC numbers
Run `tools/check_repo.py`; state in the PR what was and was not generated. Layer lists and BOM columns are PROPOSED defaults — confirm with the maintainer.
