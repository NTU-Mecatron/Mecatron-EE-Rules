# 02 Mecatron KiCad library

1. **REVIEW** Install the [Mecatron KiCad Library](https://github.com/NTU-Mecatron/Mecatron-Kicad) in each project. Use KiCad PCM: <https://ntu-mecatron.github.io/Mecatron-Kicad/pcm/repository.json>. If a part is in the library, use the library symbol and footprint. Do not make a private copy.
2. **ENFORCED** Do not use the retired libraries `scottcjx-kicad-lib` and `scottcjx-common-parts`.
3. **REVIEW** If a part is not in the library, add it to the library first. Open a PR to Mecatron-Kicad. Then use it. Do not keep reusable parts in a project library (`HDK/<Project>/lib`).
4. **REVIEW** Prefer parts from the parts database (`parts-db/parts.csv` in Mecatron-Kicad).
5. The checker shows how many library references each project has. It cannot know if the project should use more library parts.
