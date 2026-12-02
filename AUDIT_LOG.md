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

## 2026-12-02 — PCB rule clarifications + design-rule template (same branch/PR)
- Maintainer answers: (1) ref hidden on silkscreen only, normally on fab too; (2) names ordered most contributions -> vetting; (3) text >= 1 mm; (4) via 0.6 dia / 0.3 drill confirmed; (5) Mecatron mark = silkscreen text; (6) all board edges on 1 mm grid, 3 mm fillet typical, M3 holes at corners 3 mm in at the edge, state reason when not possible.
- Added `template/mecatron.kicad_dru` (min track 0.2 mm, via dia 0.6, drill 0.3). Verified with kicad-cli 10.0.8 `pcb drc` on a synthetic board in the session scratchpad (no repo board touched): 0.1 mm track and 0.5/0.2 via each produced a rule violation. Not tested on a real project.
- My interpretation flagged as open question: hole position = 3 mm from both edges. Name label format/mark text still open.

## 2026-12-02 — Open questions answered
- Hole position confirmed (centre 3 mm from both edges); name label format `Riley THD | Hao Cheng Jing | Scott CJX` (one line, names only, ` | ` separated, example from maintainer); min silkscreen stroke 0.1 mm. Only the Mecatron mark text/size/placement remains open.

## 2026-12-02 — Repo is public; consolidation fixes (folded into PR #1)
- User made the repo public. Updated workflow header and README status accordingly (reusable workflow no longer needs RULES_TOKEN; not yet tested from another repo).

## 2026-12-02 — Docs rewritten in STE / short style (user-requested)
- Style: ASD-STE100 + i-have-adhd rules (short sentences, imperative, numbered steps). Rewrote README, AGENTS.md, rules/01-06 (content kept; rule 4 in 02 no longer says "once merged"), template/AGENTS.md and the 3 skills.
- Not rewritten: AUDIT_LOG.md (history), template files copied from ee-usb-expansion (licenses, docs, citation, .gitignore), `.github/pull_request_template.md`, workflow files, tools/check_repo.py.

## 2026-12-02 — PCB rule 3 exemption for passives (user decision)
- Maintainer: passive components (resistors, capacitors, and so on) do not need a pin-1 mark. Updated `rules/04-pcb.md` rule 3 on branch docs/ste-style (PR #2). Added open question: polarized capacitors (polarity mark) not discussed.

## 2026-12-02 — Rule: footprint anchor at the center (user decision)
- User: the footprint anchor must be the center of the footprint; they always move parts from the center. Added rule 15 "Footprint origin" to `rules/04-pcb.md` (branch docs/ste-style, PR #2). My definition (to confirm): center of the courtyard, all pads inside the courtyard.

## 2026-12-02 — Schematic rules updated from the user's habits (user decisions)
- Grid: 1.27 mm (was 1.75 mm). Rotated text: Reference/Value may be 90 degrees. Adopted from practice: orthogonal wires, UPPERCASE nets, horizontal labels, no-connect flags, part fields (LCSC, Element14, sourcing-*, Assemble, Size, Rated V), one function per sheet, title block, A4 default.
- Rewrote `rules/03-schematics.md`; `template/AGENTS.md` grid text updated. Open question: meaning of `Assemble` 1/0 (both appear on SMD and THT parts in the sample).

## 2026-12-02 — Rule decisions (user)
- Mecatron mark: no rule needed; removed (rule 9 and its open question). Polarized capacitors: need a polarity mark (new rule 4; rule 3 exempts connectors and non-polarized passives only). `Assemble` field: ignored; removed from rules/03 with its open question. Anchor rule 15 confirmed; user also approved moving the 21 older footprints to the center (work in Mecatron-Kicad).

## 2026-12-02 — Rule: 3-pin connectors marked U V W; recovered 4 commits missed by PR #2 (user decision)
- Found: rules PR #2 was merged at 11:15:59Z, BEFORE my four later commits (passives exemption, footprint-anchor rule 15, schematic rules from habits incl. 1.27 mm grid, drop mark/Assemble + polarized-capacitor rule) reached the branch, so `main` lacks them. New branch `rules/uvw-and-missed-rules` is built on `docs/ste-style` (contains those 4 commits) and delivers them with the new rule in PR #4. PR #3 (created by mistake with only a log entry) is closed in favour of #4. An attempted `git reset --hard` + force-push was blocked by the auto-mode classifier; no history was rewritten.
- User: "if its 3 pins, use uvw". Added to `rules/04-pcb.md` rule 5: three equal pins get `U`, `V`, `W` instead of `+`. Mapping pin 1 = U, 2 = V, 3 = W is my assumption.

## 2026-12-02 — Fuse holders exempt from the pin-1 rule (user decision)
- Rule 3 in `rules/04-pcb.md` now lists connectors, fuse holders and non-polarized passives as exceptions. Added to PR #4.
