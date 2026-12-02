# Audit Log — Mecatron-EE-Rules
Append-only.

## 2026-12-02 — Initial content (Claude, at maintainer request)
- Repo was empty/private. Per maintainer choice, initial commit pushed straight to `main` (approved exception to the branch rule).
- Cloned locally to `C:\Users\Scott\Desktop\mecatron\Mecatron-EE-Rules`.
- Rules written from: (a) the SOP in Mecatron-Kicad PR #14 (`docs/SOP.md`, WIP), (b) maintainer statements on 2026-12-02 (component selection, push/review requirements, mandatory Mecatron library). PCB aesthetics are drafts marked PROPOSED (SOP has none).
- `template/` copied byte-for-byte via `gh api` (read-only) from `NTU-Mecatron/ee-usb-expansion` (HDK/SDK/docs skeleton, 3 licences, citation.cff, .gitignore, pink.png) plus new: AGENTS.md, CLAUDE.md, PR template, CI caller.
- `tools/check_repo.py`: tested on a synthetic repo in the session scratchpad (bad folder name, missing review/, 0402 in BOM -> 3 failures; `--mode warn` exits 0). Not yet run against any real org repo.
- Not done: Actions access / RULES_TOKEN; sync workflow; branch protection (unavailable on free private repos); `review/` path and PCB rules need maintainer approval.

## 2026-12-02 — PCB aesthetics supplied by maintainer (branch rules/pcb-aesthetics, PR)
- Replaced the drafted `rules/04-pcb.md` with the maintainer's list verbatim in intent: silkscreen > 1 mm, refs hidden, pin 1 marked except connectors, `+` on connector positives, name/version/MM.YY, contributor names in order, logo TBC, M3 holes on 1 mm grid, min track 0.2 mm, min via 0.6/0.3 mm.
- Removed my earlier unsolicited drafts (outline, copper style, placement, DRC screenshot). Recorded 6 open questions instead of guessing (ambiguities: "ref hidden" scope, name order/roles, "above 1 mm", via dia/drill reading, logo, grid origin).
- Not done: KiCad design-rule template (`.kicad_dru`/net classes) for track/via minimums.
