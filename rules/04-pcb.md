# 04 PCB

The maintainers gave these rules on 2026-12-02. Tags: **REVIEW** (person or agent checks), **DRC** (KiCad design rules enforce it, see [`template/mecatron.kicad_dru`](../template/mecatron.kicad_dru)), **TBC** (not final).

## Silkscreen
1. **REVIEW** Make silkscreen text 1 mm high or more. Make the stroke 0.1 mm or more.
2. **REVIEW** Hide reference designators on the silkscreen. Usually hide them on the fab layer too. This is not a rule.
3. **REVIEW** Mark pin 1. Exceptions: connectors, and passive components such as resistors and capacitors.
4. **REVIEW** On a connector, mark `+` at the positive pin or pins.

## Footprint origin
15. **REVIEW** Put the footprint anchor (origin) at the center of the footprint. Use the center of the courtyard. All pads must be inside the courtyard. The maintainers always move parts from the center.

## Board identification
Put all items on the silkscreen:
5. **REVIEW** Board name.
6. **REVIEW** Version.
7. **REVIEW** Date as `MM.YY`.
8. **REVIEW** Names of all contributors. Put the person with the most contributions first. Put the vetting reviewer last. Use one line. Write names only, no roles. Separate names with ` | `. Example: `Riley THD | Hao Cheng Jing | Scott CJX`.
9. **TBC** Mecatron mark. Use silkscreen text, not the `Mecatron_Logo` footprint.

## Board shape and mounting
10. **REVIEW** Put all board edges on a 1 mm grid.
11. **REVIEW** Fillet the board corners with a 3 mm radius (normal case).
12. **REVIEW** Put M3 mounting holes in the corners. Put each hole center 3 mm from both board edges. The hole is then concentric with the 3 mm fillet. Put the holes on the 1 mm grid. If you cannot do this, write the reason in the PR. Example: a connector is in the way.

## Copper
13. **DRC** Minimum track width: 0.2 mm.
14. **DRC** Minimum via: 0.6 mm diameter, 0.3 mm drill.

To use the design rules: copy `template/mecatron.kicad_dru` next to `<Project>.kicad_pro`. Rename it `<Project>.kicad_dru`. Test with KiCad 10.0.8: a 0.1 mm track and a 0.5/0.2 mm via each caused the correct violation on a test board.

## Open question
1. Mecatron mark (rule 9): which text, which height, which place on the board?
2. Polarized capacitors (rule 3): do they need a polarity mark? The maintainer said resistors and capacitors need no pin-1 mark. Polarity was not discussed.
