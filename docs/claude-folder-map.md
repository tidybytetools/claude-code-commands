# The Claude Code folder map

Where Claude Code looks for things, in one page. Checked against the official docs on Nov 25, 2026. Docs change, so use `/help` and the "Explore the .claude directory" page when something looks different.

## In your project

```
your-project/
  CLAUDE.md                 instructions Claude reads at the start of every session (or .claude/CLAUDE.md)
  CLAUDE.local.md           your private notes for this project. Add it to .gitignore. Note: if it exists, Claude reads CLAUDE files only and skips AGENTS.md
  AGENTS.md                 read instead of CLAUDE.md when no CLAUDE.md exists (needs Claude Code 2.1.277 or newer)
  .mcp.json                 MCP servers the whole team uses
  .claude/
    settings.json           enforced settings: permissions, hooks, environment variables. Commit it.
    settings.local.json     your personal overrides. Keep it out of git.
    rules/                  instructions split into topic files. A rule with `paths:` loads only for matching files.
    skills/<name>/SKILL.md  a procedure plus helper files. Loads when you type /<name> or Claude matches the task.
    commands/<name>.md      a single-file prompt. Runs as /<name>.
    agents/<name>.md        a subagent: its own prompt, tools and context window.
    output-styles/          how Claude talks and works, one file per style
```

## In your home folder

```
~/.claude/
  CLAUDE.md                 your preferences for every project (reply style, commit format)
  settings.json             your defaults for every project: allow rules, model, hooks
  skills/  commands/  agents/  rules/      the same things, available in every project
~/.claude.json              account details, trusted folders, your personal MCP servers
```

## Which one do I use?

| You want to... | Use | Why |
|---|---|---|
| Tell Claude a fact it needs every session (how to run tests) | CLAUDE.md | Always loaded. Keep it short. |
| Tell Claude about one folder only | a CLAUDE.md inside that folder, or `.claude/rules/` with `paths:` | Loads only when Claude works there. |
| Save a prompt you keep retyping | `.claude/commands/<name>.md` | One file, runs as /<name>. |
| Save a procedure with scripts or reference pages | a skill folder | Can hold extra files. Loads on demand. |
| Run work in a separate context so your main chat stays clean | a subagent in `.claude/agents/` | Own context window. |
| **Force** a rule with no exceptions (block `rm -rf`, run the formatter after edits) | a hook or a permission rule in `settings.json` | CLAUDE.md is guidance. Hooks and permissions are enforced. |
| Give Claude a tool (database, browser, API) | `.mcp.json` | Each server adds tool descriptions to every session. |
| Keep a private note | `CLAUDE.local.md` or `~/.claude/CLAUDE.md` | Not shared. |

## The three mistakes we see most

1. **Rules in CLAUDE.md that must never be broken.** CLAUDE.md is read as guidance. If a rule has no exceptions, put it in a hook or a permission deny rule.
2. **A 600 line CLAUDE.md.** Long files cost context every session and lower how well Claude follows them. Aim for under 200 lines. Move procedures to commands or skills, and folder rules to `.claude/rules/`.
3. **Personal settings in the shared file.** Put your own preferences in `settings.local.json` or `~/.claude/settings.json`.

## Settings precedence, short version

From strongest to weakest: managed settings (set by an organization), the `--settings` flag, `.claude/settings.local.json`, `.claude/settings.json`, `~/.claude/settings.json`. Single values use the strongest one. Lists such as `permissions.allow` are merged across files.

## Commands are skills now

The official docs say custom commands have been merged into skills. Files in `.claude/commands/` keep working. Use a command file when one prompt is enough. Use a skill folder when you need scripts or reference pages next to the prompt.
