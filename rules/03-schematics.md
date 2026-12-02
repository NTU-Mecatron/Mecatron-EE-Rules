# 03 Schematics

All rules here are **REVIEW**. Sources: the SOP, and the maintainer's own schematics (30 files measured on 2026-12-02). Items marked "from practice" come from those files.

## Structure
1. Use hierarchical labels. Exception: use a normal label if the parent sheet must not receive the label.
2. Put one function on each sheet. Name the sheet after the function (for example Power, USB, HMI). (from practice)
3. Mark off each function (inputs and outputs, power, MCU, and so on) with a bounding rectangle or a sheet.
4. Label each section. Use 2.0 mm bold italic text at the left corner of the rectangle.

## Grid and wires
1. Put all symbols, wire ends and labels on a **1.27 mm** grid. (Changed from 1.75 mm. The maintainer's files use 1.27 mm.)
2. Draw wires horizontal or vertical only. Do not draw diagonal wires. (from practice)
3. Put a wire between each two symbols. After each change of direction, add at least 1 grid unit of wire.
4. Put a no-connect flag on each unused pin. (from practice)

## Text and labels
1. Keep notes, labels and section titles horizontal.
2. Reference and Value text of a part may be rotated 90 degrees beside a vertical part. Do not use 180 or 270 degrees. (Changed: the old rule said all text upright.)
3. Write net names in UPPERCASE. (from practice)
4. Face labels left or right only. (from practice)
5. Use 1.27 mm text for labels, references and values.

## Power symbols
1. Power flags are not necessary.
2. Put the label where the arrow points. Above for an up arrow. Left for a right arrow.
3. Positive rails face UP, LEFT or RIGHT. Negative rails face LEFT, RIGHT or DOWN.
4. Use the default ground symbol for `GND` only. Remove its `GND` text label.

## Annotation
Use "Sort by Y". Use "First free after sheet number x 100". Sheet 1 starts at 101. Sheet 2 starts at 201.

## Part fields
Fill in these fields on each part (names are exact):
1. `LCSC`: the LCSC part number for SMD parts. Write `-` if the part has none.
2. `Element14`: the Element14 order code for THT parts. Write `-` if the part has none.
3. `sourcing-part-num` and `sourcing-remarks`: the part number and notes for parts that are not on LCSC or Element14 (for example "taobao"; "any green LED, 5mm").
4. `Assemble`: `1` or `0`. Meaning not defined yet. See the open question.
5. `Size` (package size, for example 0603) and `Rated V` (for capacitors) where they matter.

## Title block
Fill in title, date, revision and company on each sheet. Use paper size A4 unless the design needs more space.

## Open questions
1. `Assemble`: what do `1` and `0` mean? In the maintainer's files `1` is on 141 parts and `0` on 33. Both values appear on SMD and THT parts, so it is not the same as the mounting type.
