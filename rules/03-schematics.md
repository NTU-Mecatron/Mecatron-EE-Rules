# 03 — Schematics

All **REVIEW** unless noted. Origin: the SOP.

## Structure
1. Always use hierarchical labels. Exception: a label in a sheet whose parent must not inherit it uses a normal label.
2. Section off each function (Inputs/Outputs, Power, MCU, …) with a bounding rectangle or a sheet. Label every section: **2.0 mm, bold italics, at the left corner of the boundary rectangle**.

## Power symbols
1. Power flags are not required.
2. The label sits where the arrow points (above if pointing up, left if pointing right, …).
3. Positive rails may face UP, LEFT or RIGHT; negative rails LEFT, RIGHT or DOWN.
4. The default ground symbol is for `GND` only; remove its `GND` text label.

## Grid
All symbols, text and graphics are on a **1.75 mm** grid, 90° angles only.

## Aesthetics
1. All text upright.
2. A wire between any two symbols, with at least 1 grid unit of wire after each change of direction.

## Annotation
"Sort by Y", "First free after sheet number × 100".
