# 04 — PCB aesthetics

Rules supplied by the maintainers on 2026-12-02. Tags: **REVIEW** = checked by a human/agent; **DRC** = can be enforced with KiCad design rules (not yet configured); **TBC** = maintainers have not finalised it.

## Silkscreen
1. **REVIEW** Silkscreen text height is **above 1 mm**.
2. **REVIEW** Reference designators are **hidden** on the silkscreen.
3. **REVIEW** Pin 1 is always marked, **except on connectors**.
4. **REVIEW** Connectors show a **`+`** at the positive pin(s) instead.

## Board identification (all required)
5. **REVIEW** Board name.
6. **REVIEW** Version.
7. **REVIEW** Date in **`MM.YY`** format.
8. **REVIEW** Names of everyone who worked on the board — the main author, the vetting reviewer, and so on — **in order** (see open question 2).
9. **TBC** Mecatron logo (`Mecatron_Logo` footprint in the library).

## Mechanical
10. **REVIEW** M3 mounting holes sit on a **1 mm grid**.

## Copper (design rules)
11. **DRC** Minimum track width **0.2 mm**.
12. **DRC** Minimum via **0.6 mm diameter / 0.3 mm drill**.

## Open questions (not assumed — maintainers to answer)
1. "Reference hidden": hidden on silkscreen only, or also on the fab layer? Is a designator-visible assembly drawing expected?
2. Name order: is the order author → vetter → others by role, and what are the full role names and the exact label format (e.g. `Author: A · Vetted: B`)?
3. Does "above 1 mm" mean text height > 1 mm or ≥ 1 mm, and what stroke width?
4. Via figures read as diameter/drill; confirm. Are these *minimums* for every via (including the fab-house limits)?
5. Is the logo mandatory once confirmed, and where on the board?
6. Is the 1 mm grid measured from the board origin or the board corner?

Previously drafted (non-policy) items — board outline, copper style, placement, DRC screenshot — were removed because they were not part of the maintainers' list. Re-propose them separately if wanted.
