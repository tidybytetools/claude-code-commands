---
description: "Write a handoff note so a fresh session (or a teammate) can continue: goal, state, decisions, next steps"
argument-hint: "[file name, default HANDOFF.md]"
allowed-tools: "Read Grep Glob Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *)"
---

## Context (read-only snapshot taken when you run this)
- Status: !`git status --short --branch || true`
- Recent commits: !`git log -n 10 --oneline || true`
- Changed files: !`git diff HEAD --stat || true`

Write a handoff note to: $ARGUMENTS (HANDOFF.md if empty).

Use only what happened in this session and what the repo shows. Sections, in order:

1. **Goal**: one sentence, what we are trying to get done.
2. **Done**: what is finished and verified. Say how it was verified (command and result).
3. **State of the repo**: branch, uncommitted files, failing tests, anything half-finished. Use the status above.
4. **Decisions**: each choice made and the reason, so nobody re-argues it.
5. **Next steps**: numbered, each small enough for one sitting. Put the first command to run.
6. **Open questions**: what I still need to decide or find out.
7. **Do not**: things that looked tempting but are wrong, and why.

Keep it under 60 lines. Do not commit the file.

## Rules
- No claims you did not verify. Write 'not verified' where true.
- No secrets, tokens or personal data in the note.
