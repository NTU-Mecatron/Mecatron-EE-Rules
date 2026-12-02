# 04 — PCB aesthetics

Rules supplied by the maintainers on 2026-12-02 (answers incorporated the same day). Tags: **REVIEW** = checked by a human/agent; **DRC** = enforced by KiCad design rules via [`template/mecatron.kicad_dru`](../template/mecatron.kicad_dru); **TBC** = not finalised.

## Silkscreen
1. **REVIEW** Silkscreen text height is **≥ 1 mm**, stroke width **≥ 0.1 mm**.
2. **REVIEW** Reference designators are **hidden on the silkscreen**. They are normally hidden on the fab layer too (nobody reads them there), but that is not a requirement.
3. **REVIEW** Pin 1 is always marked, **except on connectors**.
4. **REVIEW** Connectors show a **`+`** at the positive pin(s) instead.

## Board identification (all required, on the silkscreen)
5. **REVIEW** Board name.
6. **REVIEW** Version.
7. **REVIEW** Date in **`MM.YY`** format.
8. **REVIEW** Names of everyone who worked on the board, ordered **from most contributions down to the vetting reviewer** (the vetter is last). Format: one line, names only (no roles), separated by ` | `, e.g. `Riley THD | Hao Cheng Jing | Scott CJX`.
9. **TBC** Mecatron mark: use **silkscreen text** (not the `Mecatron_Logo` footprint).

## Board shape and mounting
10. **REVIEW** **Every board edge lies on a 1 mm grid.**
11. **REVIEW** Board corners are filleted at **3 mm** (typical).
12. **REVIEW** M3 mounting holes sit at the corners with the hole centre **3 mm from both board edges** (concentric with the 3 mm fillet), on the 1 mm grid. Do this where possible; where it isn't, **state the reason in the PR** (e.g. connector or component in the way).

## Copper
13. **DRC** Minimum track width **0.2 mm**.
14. **DRC** Minimum via **0.6 mm diameter / 0.3 mm drill**.

Copy `template/mecatron.kicad_dru` next to `<Project>.kicad_pro` and rename it `<Project>.kicad_dru`. Tested with KiCad 10.0.8: a 0.1 mm track and a 0.5/0.2 mm via on a test board each raised the expected rule violation.

## Open questions (not assumed)
1. **Mecatron mark (rule 9):** what exact text, at what height, and where on the board?

Resolved 2026-12-02: M3 holes are centred 3 mm from both edges, concentric with the 3 mm corner fillet (rule 12); name label is one line, names only, separated by ` | ` (rule 8); minimum silkscreen stroke is 0.1 mm (rule 1).
