---
description: "Write a pull request description: what, why, how to test, risk and rollback"
argument-hint: "[base branch, optional]"
allowed-tools: "Read Grep Glob Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *)"
---

## Context (read-only snapshot taken when you run this)
- Status: !`git status --short --branch || true`
- Recent commits: !`git log -n 10 --oneline || true`
- Changed files: !`git diff HEAD --stat || true`

Write a pull request description. Base branch: $ARGUMENTS (find it with `git merge-base HEAD origin/main` or `origin/master` if empty).

1. Read the commits with `git log <base>..HEAD` and the diff with `git diff <base>...HEAD`.
2. Write, in this order:
   - **What**: two sentences, plain words.
   - **Why**: the problem or ticket. Link issue numbers found in commits.
   - **How to test**: exact steps or commands a reviewer can copy. Include the expected result.
   - **Risk**: what could break, who is affected, new dependencies, migrations, config or env changes.
   - **Rollback**: how to undo it (revert, flag off, down migration).
   - **Not done**: anything left out on purpose.
3. Keep it under 30 lines unless the change is large.

Print it in a code block. Do not create the pull request.

## Rules
- Only claim what the diff shows.
- If tests were not run, say so in How to test.
