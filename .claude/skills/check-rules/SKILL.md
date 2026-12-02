---
name: check-rules
description: Run the Mecatron EE rules checker on a repo and report failures, noting which rules are not mechanically checked.
---
1. Run `python -I tools/check_repo.py --root <repo> --mode warn`.
2. Report the FAIL lines. Group them by rule.
3. Always add: the tool does not check these REVIEW rules: library use, schematic style, PCB style, sourcing.
