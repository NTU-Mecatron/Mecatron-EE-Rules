---
name: check-rules
description: Run the Mecatron EE rules checker on a repo and report failures, noting which rules are not mechanically checked.
---
Run `python -I tools/check_repo.py --root <repo> --mode warn`. Report FAIL lines grouped by rule. Always add: REVIEW rules (library use, schematic aesthetics, PCB aesthetics, sourcing) are NOT checked by the tool.
