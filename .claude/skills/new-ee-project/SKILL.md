---
name: new-ee-project
description: Start a new Mecatron EE repo or a new project folder from the org template and rules.
---
1. Ask the human: the name, and whether this is a new repo or a new project in an existing repo.
2. New repo: copy `template/`. Existing repo: create `HDK/<Name>-vX/`.
3. Do not use names that break `rules/01-file-structure.md`.
4. Install the Mecatron KiCad library with PCM.
5. Create a branch. Add an entry to the audit log. Open a PR.
