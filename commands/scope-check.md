---
description: "Before starting a task: restate it, list the files it touches, what is out of scope, and ask at most three questions"
argument-hint: "<the task>"
allowed-tools: "Read Grep Glob Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *)"
---

## Context (read-only snapshot taken when you run this)
- Status: !`git status --short --branch || true`

Before doing anything, check the scope of this task: $ARGUMENTS

1. Restate the task in two sentences in your own words.
2. Find, with Grep and Read, the files you expect to change. List them with one line each.
3. List what is **out of scope**: tempting nearby changes you will not make.
4. List the risks (public interface, data, other callers, missing tests).
5. Ask me **at most three** questions, only ones whose answer changes what you build. If you can decide yourself, decide and say what you assumed.
6. State how you will prove it works (the command or test).

Then stop and wait for my go. Do not edit any file in this command.

## Rules
- No edits.
- No more than three questions.
