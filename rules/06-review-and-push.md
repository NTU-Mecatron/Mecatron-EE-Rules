# 06 Review and push

1. **REVIEW** Do not push to `main`. Work on a branch. Merge only with a PR and a review.
2. **REVIEW** To ask for a review, open a PR from your branch to `main`. Ask a reviewer. Put all review files in the PR.
3. **REVIEW** Do not close the PR yourself. Update the same PR until it is merged. After the merge, delete the branch. Make a new branch for the next working version.
4. **ENFORCED (path is PROPOSED)** Each PR and each outward-facing change must hold everything a reviewer needs. The reviewer must not download files or open KiCad. Put the files in `HDK/<Project>/review/`:

   | File | Content |
   |---|---|
   | `schematic*.pdf` | PDF plot of all schematic sheets, light mode |
   | `pcb*.pdf` | PDF plot of all PCB layers |
   | `render*.png` or `.jpg` | PCB renders (top, bottom, 3D view) |
   | `bom*.csv` | Bill of materials |

   In the PR text, state what changed and link the files. Make the package again for each review round. It must match the commit.
5. **PROPOSED** Make the package with `kicad-cli`: `sch export pdf`, `pcb export pdf`, `pcb render`, `sch export bom`. Use the `review-package` skill.
6. **REVIEW** The PR template (`template/.github/pull_request_template.md`) has this checklist.

> A free private repo cannot enforce branch rules. Rule 1 then depends on discipline and review.
