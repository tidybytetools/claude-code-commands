---
description: "Review your changes like a careful teammate: ranked findings with file and line, and what was not checked"
argument-hint: "[base ref, optional, default HEAD]"
allowed-tools: "Read Grep Glob Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *)"
---

## Context (read-only snapshot taken when you run this)
- Status: !`git status --short --branch || true`
- Changed files: !`git diff HEAD --stat || true`

Review the changes against: $ARGUMENTS (HEAD if empty). Run `git diff <ref>` to see them. Read whole functions around each change, not only the changed lines.

Report in three groups. Each item: `file:line`, what is wrong, the fix in one sentence.

**Must fix**: bugs, data loss, security holes (injection, missing auth checks, secrets), broken error handling, off by one, race conditions, tests that cannot fail.
**Should fix**: unclear names, missing tests for new behaviour, swallowed errors, duplicated logic, magic numbers, public interface changes without a note.
**Nice to have**: small readability points. Keep this short.

Then add:
- **Looks right**: two things the change does well, so I know what you checked.
- **Not checked**: what you could not verify (did not run it, no tests for this path, depends on config you cannot see).

## Rules
- Read only: report, do not edit.
- Do not pad. If there is nothing in a group, write none.
- Never write 'looks good' without naming what you checked.
