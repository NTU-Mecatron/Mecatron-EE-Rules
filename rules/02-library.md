# 02 — The Mecatron KiCad library

1. **REVIEW** Every project MUST install and use the [Mecatron KiCad Library](https://github.com/NTU-Mecatron/Mecatron-Kicad) (via KiCad PCM: <https://ntu-mecatron.github.io/Mecatron-Kicad/pcm/repository.json>). If a part exists in the library, use the library's symbol and footprint — do not make a private copy.
2. **ENFORCED** No references to the retired `scottcjx-kicad-lib` / `scottcjx-common-parts` libraries.
3. **REVIEW** A part that is missing from the library is **added to the library first** (PR to Mecatron-Kicad), then used. Project-local libraries (`HDK/<Project>/lib`) are not allowed for reusable parts.
4. **REVIEW** Prefer parts listed in the library's parts database (`parts-db/parts.csv` in Mecatron-Kicad, once merged).
5. The checker prints the number of Mecatron-library references per project as information; it cannot tell whether a library part *should* have been used.
