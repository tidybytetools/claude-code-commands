---
description: "Write a commit message from the staged changes: short subject, a why, and no filler"
argument-hint: "[issue number, optional]"
allowed-tools: "Read Grep Glob Bash(git diff *) Bash(git log *) Bash(git status *)"
---

## Context (read-only snapshot taken when you run this)
- Staged files: !`git diff --cached --stat || true`
- Recent subjects: !`git log -n 8 --format=%s || true`

Write a commit message for the staged changes. Issue: $ARGUMENTS

1. Read the staged diff with `git diff --cached`. If nothing is staged, say so and stop.
2. Copy the style of the recent subjects above (prefix style such as `feat:` or none, tense, capitalisation).
3. Subject: 50 characters or fewer, imperative mood ("Add", "Fix"), says what changed. No full stop.
4. Body (skip it for a tiny change): why the change was needed, and anything a reviewer should know. Wrap at 72 characters. No list of every file.
5. If an issue number was given, add `Refs #<n>` or `Fixes #<n>` on the last line.
6. If the staged changes mix two unrelated things, say so and suggest how to split them.

Print the message in a code block. Do not run `git commit` unless I ask.

## Rules
- No filler words like 'various', 'minor', 'improvements', 'updates'.
- Describe what the diff does, not what you hope it does.
