# 01 — File structure

1. **ENFORCED** All KiCad projects live in `HDK/`, one folder per project, directly under `HDK/`:
   ```
   HDK/
     Project-Name-vX/      <- working version, always exactly one
     Project-Name-v1/      <- approved + sent for fabrication
   ```
   Folder name = `<Name>-vX` or `<Name>-v<N>`; no spaces. The `.kicad_pro` sits directly inside it.
2. **REVIEW** `Project-Name-vX` is always the working version. A folder only gets a number (`v1`, `v2`) once approved and sent for fabrication.
3. **REVIEW** Fabrication outputs inside the project folder:
   - production: `FAB-<projectName>-vX` (Gerbers). **Zip it before sending to the fab house.**
   - assembly: `BOM-<projectName>-vX` (Bill of Materials) and `CPC-<projectName>-vX` (component placement).
4. **ENFORCED (PROPOSED path)** Review package lives in `HDK/<Project>/review/` — see [06](06-review-and-push.md).
5. **REVIEW** Repo skeleton comes from [`template/`](../template): `HDK/`, `SDK/`, `docs/`, the three license files, `citation.cff`, `.gitignore`. Do not start a repo from scratch.
6. **REVIEW** Archived designs go in `HDK/archive/`; the checker ignores that folder.
7. **REVIEW** Never commit KiCad lock files (`~*.lck`), backups or autosaves (the template `.gitignore` covers these).
