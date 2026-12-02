# 01 File structure

1. **ENFORCED** Put each KiCad project in its own folder directly under `HDK/`:
   ```
   HDK/
     Project-Name-vX/      <- working version (exactly one)
     Project-Name-v1/      <- approved and sent for fabrication
   ```
   Name the folder `<Name>-vX` or `<Name>-v<N>`. Do not use spaces. Put the `.kicad_pro` directly in the folder.
2. **REVIEW** `Project-Name-vX` is always the working version. A folder gets a number (`v1`, `v2`) only after approval and fabrication order.
3. **REVIEW** Put fabrication outputs in the project folder:
   - Production: `FAB-<projectName>-vX` (Gerbers). Zip it before you send it to the fab house.
   - Assembly: `BOM-<projectName>-vX` (bill of materials) and `CPC-<projectName>-vX` (component placement).
4. **ENFORCED (path is PROPOSED)** Put the review package in `HDK/<Project>/review/`. See [06](06-review-and-push.md).
5. **REVIEW** Start each repo from [`template/`](../template). It has `HDK/`, `SDK/`, `docs/`, three license files, `citation.cff` and `.gitignore`. Do not start from an empty repo.
6. **REVIEW** Put old designs in `HDK/archive/`. The checker ignores this folder.
7. **REVIEW** Do not commit KiCad lock files (`~*.lck`), backups or autosaves. The template `.gitignore` blocks them.
