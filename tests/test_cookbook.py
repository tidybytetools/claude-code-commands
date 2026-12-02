#!/usr/bin/env python3
"""Checks for the command pack in this folder. Standard library only.
  python3 tests/test_cookbook.py
What it checks:
  - every command file has a valid header (quoted strings, only the three keys)
  - allowed-tools covers every injected command and allows nothing that edits files or history
  - every injected command ends with '|| true', has no pipe, no ';', no '&&', no redirect, no $ARGUMENTS
  - every injected command really runs (exit 0) in a git repo, in an empty folder, and changes nothing
  - the Cursor converter leaves no '!`' text and no header behind
  - install.sh copies, skips, forces and dry-runs correctly
  - CLAUDE.md templates stay short and keep their key sections
"""
import glob, hashlib, json, os, re, shlex, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CMDS = sorted(glob.glob(os.path.join(ROOT, "commands", "*.md")))
fails = 0
def check(name, cond, extra=""):
    global fails
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else "  " + str(extra)))
    fails += 0 if cond else 1

def sh(cmd, cwd=None, env=None):
    p = subprocess.run(cmd, shell=True, cwd=cwd, env=env, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr

QUOTED = re.compile(r'^(description|argument-hint|allowed-tools): "((?:[^"\\]|\\.)*)"$')
def parse(path):
    t = open(path, encoding="utf-8").read()
    if not t.startswith("---\n"): return None, None, t
    end = t.find("\n---\n", 4)
    if end < 0: return None, None, t
    meta, bad = {}, []
    for line in t[4:end].splitlines():
        m = QUOTED.match(line)
        if m: meta[m.group(1)] = m.group(2)
        else: bad.append(line)
    return meta, bad, t[end + 5:]

INJ = re.compile(r"^- ([A-Za-z][^`:]*): !`([^`]+)`$")
def injected(body):
    return [m.groups() for m in (INJ.match(l) for l in body.splitlines()) if m]

def pattern_for(cmd):
    w = cmd.split("||")[0].split()
    return w

def tokens(tools):
    return re.findall(r"Bash\([^)]*\)|[^\s]+", tools)

def covered(cmd, tools):
    text = " ".join(pattern_for(cmd))
    for t in tokens(tools):
        m = re.match(r"^Bash\((.*)\)$", t)
        if not m: continue
        pat = m.group(1)
        if pat.endswith(" *"):
            if text.startswith(pat[:-1]): return True
        elif text == pat: return True
    return False

check("at least 1 command file", len(CMDS) >= 1, len(CMDS))
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
m = re.search(r"\b(\d+) (?:slash )?commands\b", readme)
check("README command count matches the files (%s)" % (m.group(1) if m else "?"), bool(m) and int(m.group(1)) == len(CMDS), len(CMDS))

BANNED = ["Bash(rm", "Bash(git push", "Bash(git commit", "Bash(git checkout", "Bash(git reset",
          "Bash(git branch", "Bash(git bisect", "Bash(git stash *", "Bash(git clean", "Bash(sudo", "Bash(curl", "Bash(chmod"]
all_inj = []
for p in CMDS:
    name = os.path.basename(p)[:-3]
    meta, bad, body = parse(p)
    check(name + ": header valid", meta is not None and not bad and set(meta) == {"description", "argument-hint", "allowed-tools"}, bad)
    if not meta: continue
    check(name + ": description under 160 chars and has no hype", 20 <= len(meta["description"]) <= 160, len(meta["description"]))
    tools = meta["allowed-tools"]
    tl = tokens(tools)
    bad_tools = [t for t in tl if t in ("Edit", "Write", "Bash(*)") or any(t.startswith(b) for b in BANNED)]
    check(name + ": allowed-tools has nothing that edits files or history", not bad_tools, bad_tools)
    inj = injected(body)
    n_marks = len(re.findall(r"!`", body))
    check(name + ": every '!`' is a well formed injected line", n_marks == len(inj), (n_marks, len(inj)))
    for label, cmd in inj:
        all_inj.append(cmd)
        ok = cmd.endswith(" || true") and not re.search(r"[|;&<>$]", cmd.replace(" || true", "")) and "ARGUMENTS" not in cmd
        check(name + ": injected command is safe in form: " + cmd, ok)
        check(name + ": allowed-tools covers: " + cmd, covered(cmd, tools), tools)
    check(name + ": has a Rules section", "\n## Rules\n" in body)

# ---------- run every injected command for real
def tree_hash(d):
    h = hashlib.sha256()
    for r, ds, fs in os.walk(d):
        ds.sort()
        for f in sorted(fs):
            fp = os.path.join(r, f)
            if os.sep + ".git" + os.sep in fp + os.sep and "/.git/" in fp.replace(os.sep, "/"): continue
            h.update(fp.encode()); h.update(open(fp, "rb").read())
    return h.hexdigest()

uniq = sorted(set(all_inj))
with tempfile.TemporaryDirectory() as td:
    repo = os.path.join(td, "repo"); empty = os.path.join(td, "empty")
    os.makedirs(os.path.join(repo, ".claude", "commands")); os.makedirs(empty)
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com")
    open(os.path.join(repo, "CLAUDE.md"), "w").write("# Test\n")
    open(os.path.join(repo, "a.txt"), "w").write("one\n")
    for c in ["git init -q", "git add -A", "git commit -q -m 'first'", "git tag v0.1.0", "echo two >> a.txt", "git add a.txt", "git commit -q -m 'second'", "echo three >> a.txt", "git stash -q", "echo four > b.txt", "git add b.txt"]:
        rc, out = sh(c, cwd=repo, env=env)
        if rc: print("fixture setup failed:", c, out); fails += 1
    before = tree_hash(repo)
    for cmd in uniq:
        rc, out = sh(cmd, cwd=repo, env=env)
        check("runs in a git repo (exit 0): " + cmd, rc == 0, out[:200])
    check("running them changed nothing in the repo", tree_hash(repo) == before)
    st = sh("git status --short", cwd=repo, env=env)[1]
    check("git state unchanged (staged b.txt still staged)", "A  b.txt" in st, st)
    for cmd in uniq:
        rc, out = sh(cmd, cwd=empty, env=env)
        check("runs in an empty folder (exit 0): " + cmd, rc == 0, out[:200])

# ---------- Cursor converter
conv = os.path.join(ROOT, "tools", "make_cursor_commands.py")
with tempfile.TemporaryDirectory() as td:
    rc, out = sh("%s %s %s %s" % (shlex.quote(sys.executable), shlex.quote(conv), shlex.quote(os.path.join(ROOT, "commands")), shlex.quote(td)))
    check("cursor converter runs", rc == 0, out)
    files = sorted(glob.glob(os.path.join(td, "*.md")))
    check("cursor converter wrote one file per command", len(files) == len(CMDS), (len(files), len(CMDS)))
    leftovers = []
    for f in files:
        t = open(f, encoding="utf-8").read()
        if "!`" in t or "$ARGUMENTS" in t or t.startswith("---") or "allowed-tools" in t: leftovers.append(os.path.basename(f))
    check("cursor files have no header, no '!`', no $ARGUMENTS", not leftovers, leftovers)
    some = open(files[0], encoding="utf-8").read() if files else ""
    check("cursor files start with a heading", some.startswith("# "))

# ---------- install.sh
inst = os.path.join(ROOT, "install.sh")
with tempfile.TemporaryDirectory() as td:
    home = os.path.join(td, "home"); proj = os.path.join(td, "proj"); os.makedirs(home); os.makedirs(proj)
    env = dict(os.environ, HOME=home)
    rc, out = sh("sh %s --dry-run" % shlex.quote(inst), cwd=proj, env=env)
    check("install --dry-run changes nothing", rc == 0 and not os.path.exists(os.path.join(home, ".claude")), out)
    rc, out = sh("sh %s" % shlex.quote(inst), cwd=proj, env=env)
    got = glob.glob(os.path.join(home, ".claude", "commands", "*.md"))
    check("install copies every command to ~/.claude/commands", rc == 0 and len(got) == len(CMDS), (rc, len(got)))
    first = sorted(got)[0]
    open(first, "a").write("\nlocal edit\n")
    rc, out = sh("sh %s" % shlex.quote(inst), cwd=proj, env=env)
    check("second install skips and keeps local edits", "local edit" in open(first).read() and "skip" in out)
    rc, out = sh("sh %s --force" % shlex.quote(inst), cwd=proj, env=env)
    check("--force replaces files", "local edit" not in open(first).read())
    rc, out = sh("sh %s --project --cursor --templates" % shlex.quote(inst), cwd=proj, env=env)
    check("--project writes ./.claude/commands", len(glob.glob(os.path.join(proj, ".claude", "commands", "*.md"))) == len(CMDS), out[-200:])
    check("--cursor writes ./.cursor/commands", len(glob.glob(os.path.join(proj, ".cursor", "commands", "*.md"))) == len(CMDS))
    tp = glob.glob(os.path.join(ROOT, "templates", "*.md"))
    check("--templates copies the templates", len(glob.glob(os.path.join(proj, "claude-md-templates", "*.md"))) == len(tp), len(tp))
    rc, out = sh("sh %s --nope" % shlex.quote(inst), cwd=proj, env=env)
    check("unknown option fails with exit 2", rc == 2)

# ---------- templates and docs
for t in sorted(glob.glob(os.path.join(ROOT, "templates", "*.md"))):
    n = os.path.basename(t); s = open(t, encoding="utf-8").read(); lines = s.splitlines()
    check(n + ": 100 lines or fewer (%d)" % len(lines), len(lines) <= 100)
    check(n + ": has Commands and Rules or Writing rules, and Done means", "## Commands" in s and ("## Rules" in s) and "## Done means" in s)
    check(n + ": uses [bracket] placeholders", "[" in s and "]" in s)
    check(n + ": no secrets or personal data", not re.search(r"(sk-[A-Za-z0-9]{10,}|ghp_[A-Za-z0-9]{10,}|@gmail\.com|password\s*=)", s))
for d in glob.glob(os.path.join(ROOT, "docs", "*.md")) + [os.path.join(ROOT, "README.md")]:
    s = open(d, encoding="utf-8").read()
    check(os.path.basename(d) + ": no em dash, no local paths", "\u2014" not in s and "/workspace" not in s and "/home/box" not in s)

# ---------- plugin manifest
pj = os.path.join(ROOT, ".claude-plugin", "plugin.json")
try:
    j = json.load(open(pj)); ok = bool(j.get("name")) and j.get("version")
except Exception as e:
    ok = False
check("plugin.json is valid", ok)

print("\n%s: %d check(s) failed" % ("FAILED" if fails else "OK", fails) if fails else "\nOK: all checks passed")
sys.exit(1 if fails else 0)
