---
description: "Work out the safest way back from a messy git state and show exact commands, running none of the risky ones"
argument-hint: "[what went wrong]"
allowed-tools: "Read Grep Glob Bash(git status *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git blame *) Bash(git stash list) Bash(git reflog -n *)"
---

## Context (read-only snapshot taken when you run this)
- Status: !`git status --short --branch || true`
- Reflog: !`git reflog -n 10 || true`
- Stashes: !`git stash list || true`

Help me get back from this mess: $ARGUMENTS

1. Read the status, reflog and stashes above. Say in two lines what state the repo is in.
2. Find the last good commit in the reflog, if there is one, and show it with `git show --stat`.
3. List 2 or 3 ways back, safest first. For each: the exact commands, what it keeps, what it throws away, and whether it can be undone.
   - Restore one file: `git restore <file>` (loses unstaged edits to that file).
   - Undo a commit but keep the history: `git revert <hash>`.
   - Move the branch back but keep the changes: `git reset --soft <hash>`.
   - Get back lost commits: `git branch rescue <hash-from-reflog>`.
4. Recommend one and say why.
5. Before any command that throws work away, suggest a backup first: `git branch backup-$(date +%Y%m%d-%H%M)`.

Run only read commands in this command. I will run the fix myself or tell you to.

## Rules
- Never run reset --hard, clean -fd, checkout -- ., push --force or branch -D.
- Always name what each option loses.
