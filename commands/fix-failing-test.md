---
description: "Fix a failing test the right way: read the failure, find the real cause, smallest fix, prove it"
argument-hint: "[test name or file, optional]"
allowed-tools: "Read Grep Glob Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *)"
---

## Context (read-only snapshot taken when you run this)
- Status: !`git status --short --branch || true`

Fix the failing test: $ARGUMENTS (find the failing ones if empty).

1. Find the project's test command (package.json scripts, Makefile, pyproject.toml, CI file). If you cannot tell, ask me. Run only the failing test first.
2. Read the **whole** failure: message, expected, actual, stack.
3. Decide which is wrong: the code or the test. Say which, and why, in one sentence.
4. Make the smallest change that fixes the cause. Do not touch unrelated code.
5. Run the failing test, then the whole test file, then the full suite. Show PASS or FAIL for each.
6. Report: cause, the change, and the test output.

Stop and ask me if the fix needs more than about 30 changed lines or touches public behaviour.

## Rules
- Never delete, skip, or loosen a test to get green. If the test is truly wrong, say why and show the old and new assertion.
- Never update a snapshot without reading what changed.
- No retry loops or sleeps as a fix.
