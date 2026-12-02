#!/usr/bin/env python3
"""Convert Claude Code command files into Cursor command files.

Claude Code commands have a YAML header and lines like:
    - Status: !`git status --short || true`
which Claude Code runs before the prompt is sent. Cursor commands are plain
Markdown, so this tool removes the header and turns each injected line into a
plain instruction to run the command first.

Usage:
    python3 make_cursor_commands.py SRC_DIR DEST_DIR
    python3 make_cursor_commands.py ../commands ~/myproject/.cursor/commands
"""
import os
import re
import sys

INJECT = re.compile(r"^(?P<lead>\s*(?:[-*]\s+)?)(?P<label>[^`\n]*?):\s*!`(?P<cmd>[^`]+)`\s*$")


def split_front_matter(text):
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    head = text[4:end]
    meta = {}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] == '"':
                v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            meta[k.strip()] = v
    return meta, text[end + 5:]


def convert(name, text):
    meta, body = split_front_matter(text)
    out_lines = []
    for line in body.splitlines():
        m = INJECT.match(line)
        if m:
            cmd = m.group("cmd")
            if cmd.endswith(" || true"):
                cmd = cmd[: -len(" || true")]
            line = "%sRun `%s` first and read the output (%s)." % (m.group("lead"), cmd, m.group("label").strip().lower())
        out_lines.append(line)
    body = "\n".join(out_lines)
    body = body.replace("$ARGUMENTS", "the text I typed after the command name")
    body = body.replace("## Context (read-only snapshot taken when you run this)", "## Run these first (read only)")
    desc = meta.get("description", "")
    head = "# %s\n\n%s\n\n" % (name, desc) if desc else "# %s\n\n" % name
    return head + body.lstrip("\n")


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    src, dest = argv[1], argv[2]
    if not os.path.isdir(src):
        print("not a folder: " + src)
        return 2
    os.makedirs(dest, exist_ok=True)
    n = 0
    for fn in sorted(os.listdir(src)):
        if not fn.endswith(".md"):
            continue
        text = open(os.path.join(src, fn), encoding="utf-8").read()
        open(os.path.join(dest, fn), "w", encoding="utf-8").write(convert(fn[:-3], text))
        n += 1
    print("converted %d commands into %s" % (n, dest))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
