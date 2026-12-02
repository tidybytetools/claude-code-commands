# Claude Code Commands (free sample)

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tidybytetools/claude-code-commands/blob/main/LICENSE)
[![Tests](https://github.com/tidybytetools/claude-code-commands/actions/workflows/test.yml/badge.svg)](https://github.com/tidybytetools/claude-code-commands/actions/workflows/test.yml)

8 commands for Claude Code, 1 CLAUDE.md template and the `.claude` folder map. Each command is a plain Markdown file that reads a read-only snapshot of your repo first, then follows a short numbered procedure.

The 8 commands: `/explain-repo`, `/fix-failing-test`, `/review-diff`, `/commit-msg`, `/pr-description`, `/handoff`, `/scope-check`, `/undo-plan`.

None of them pre-approves editing, committing, pushing or deleting. Claude Code still asks you first.

## Install as a Claude Code plugin

```
/plugin marketplace add tidybytetools/claude-plugins
/plugin install claude-code-commands@tidybytetools
```

## Install (other ways)

```bash
sh install.sh              # all your projects: ~/.claude/commands
sh install.sh --project    # this project only: ./.claude/commands
sh install.sh --cursor     # also write Cursor versions into ./.cursor/commands
sh install.sh --dry-run    # show what would happen
```

It never overwrites a same-named file unless you add `--force`. Start a new session and type `/`.

## Use

```
/explain-repo src
/review-diff main
/commit-msg 142
```

## Tests

```bash
python3 tests/test_cookbook.py
```

Standard library Python 3.9 or newer, and `git`. It runs every snapshot line for real in a git repo and in an empty folder.

Last tested: Nov 25, 2026 (America/Chicago). All checks passed.

## Limits

We could not run the commands inside a live Claude Code session. They are checked for format, safety and the exact commands they run. How well Claude follows each procedure depends on your model and repo. On Windows use Git Bash or WSL.

## Want the rest?

The paid **Claude Code Commands Cookbook** has 30 commands, 5 CLAUDE.md templates, a guide to writing a CLAUDE.md that works and 12 time and money saving habits: https://tidybyte.gumroad.com/l/claude-code-commands-cookbook

## License

MIT. Made by Tidy Byte Tools: https://tidybytetools.com
