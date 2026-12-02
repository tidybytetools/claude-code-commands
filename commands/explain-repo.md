---
description: "Map an unfamiliar repo: purpose, how to run it, layout, key flows, where tests live"
argument-hint: "[folder to focus on, optional]"
allowed-tools: "Read Grep Glob Bash(ls *) Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *)"
---

## Context (read-only snapshot taken when you run this)
- Top-level files: !`ls -1 || true`
- Recent commits: !`git log -n 10 --oneline || true`

Explain this repository to someone who has 10 minutes. Focus: $ARGUMENTS (whole repo if empty).

1. Read the README, the package or build manifest (package.json, pyproject.toml, go.mod, Cargo.toml, pom.xml, Gemfile or similar) and the main entry points.
2. Write the map, in this order, 40 lines at most:
   - **Purpose** in two sentences.
   - **Run it**: the real commands to install, run, test and build. Say "not found" for any you cannot find. Do not guess.
   - **Layout**: each top-level folder and what it holds.
   - **Key flows**: the 2 or 3 paths a request or job takes, with file names.
   - **Tests**: where they live and how they are run.
   - **Gotchas**: generated files, env vars, things that look wrong but are on purpose.
3. End with "Not checked:" and list what you did not open.

## Rules
- Read only. Do not edit files or run installs.
- Mark anything you inferred with (inferred).
