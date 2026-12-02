# 06 — Review and push

1. **REVIEW** Nobody pushes directly to `main`. Develop on a branch (never merge your own project to `main` without a PR + review).
2. **REVIEW** To request review, open a PR from your working branch to `main` and request a reviewer. All review files are in the PR.
3. **REVIEW** Do not close the PR yourself. Update the same PR until merged; then the branch is deleted and a new one is created for the next working version.
4. **ENFORCED (PROPOSED path)** Every PR and every outward-facing change must contain **everything needed to review without downloading or opening KiCad**, in `HDK/<Project>/review/`:

   | File | Content |
   |---|---|
   | `schematic*.pdf` | PDF plot of **all** schematic sheets, light mode |
   | `pcb*.pdf` | PDF plot of **all** PCB layers |
   | `render*.png` / `.jpg` | Renders of the PCB (top, bottom, and 3D view) |
   | `bom*.csv` | Bill of Materials |

   The PR description summarises what changed and links the files. Regenerate the package on every review iteration so it matches the commit.
5. **PROPOSED** Generate the package with `kicad-cli` (`sch export pdf`, `pcb export pdf`, `pcb render`, `sch export bom`); see the `review-package` skill.
6. **REVIEW** The PR template (`template/.github/pull_request_template.md`) carries this checklist.

> Note: free private repos cannot enforce branch rules/rulesets. Until the org plan changes, rule 1 depends on discipline and review.
