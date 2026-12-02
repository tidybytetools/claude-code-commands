# Command index

## Understand

| Command | What it does | Arguments |
|---|---|---|
| `/explain-repo` | Map an unfamiliar repo: purpose, how to run it, layout, key flows, where tests live | `[folder to focus on, optional]` |

## Fix

| Command | What it does | Arguments |
|---|---|---|
| `/fix-failing-test` | Fix a failing test the right way: read the failure, find the real cause, smallest fix, prove it | `[test name or file, optional]` |

## Test and review

| Command | What it does | Arguments |
|---|---|---|
| `/review-diff` | Review your changes like a careful teammate: ranked findings with file and line, and what was not checked | `[base ref, optional, default HEAD]` |

## Ship

| Command | What it does | Arguments |
|---|---|---|
| `/commit-msg` | Write a commit message from the staged changes: short subject, a why, and no filler | `[issue number, optional]` |
| `/pr-description` | Write a pull request description: what, why, how to test, risk and rollback | `[base branch, optional]` |

## Session

| Command | What it does | Arguments |
|---|---|---|
| `/handoff` | Write a handoff note so a fresh session (or a teammate) can continue: goal, state, decisions, next steps | `[file name, default HANDOFF.md]` |
| `/scope-check` | Before starting a task: restate it, list the files it touches, what is out of scope, and ask at most three questions | `<the task>` |
| `/undo-plan` | Work out the safest way back from a messy git state and show exact commands, running none of the risky ones | `[what went wrong]` |
