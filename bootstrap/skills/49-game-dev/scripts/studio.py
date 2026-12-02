#!/usr/bin/env python3
"""Game Studio setup helper: root config, universal agents, game folders, resume info.

Run with:  python -I studio.py <command> [options]
Every command prints JSON (or readable text with --text) and never deletes anything.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
UPSTREAM = "https://github.com/Donchitos/Claude-Code-Game-Studios.git"


def _plugin_cache() -> Path:
    """Claude Code's plugin cache, per OS. Used only to locate installed universal
    agents, so a missing directory is a normal state and never an error."""
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA") or HOME / "AppData" / "Roaming")
    elif sys.platform == "darwin":
        base = HOME / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME") or HOME / ".config")
    return base / "Claude" / "rpm"


RPM = _plugin_cache()


def resolve_root(explicit: str | None = None) -> Path:
    """Where the games root lives. Precedence, highest first:

    1. --root on the command line
    2. $GAMEDEV_GAMES_ROOT
    3. games_root in the bootstrap config (project scope, then user scope)
    4. fail loudly - never guess, and never fall back to anyone else's path
    """
    if explicit:
        return Path(explicit).expanduser()
    env = os.environ.get("GAMEDEV_GAMES_ROOT")
    if env:
        return Path(env).expanduser()
    for cfg in (Path(".claude") / "gamedev" / "config.json",
                HOME / ".claude" / "gamedev" / "config.json"):
        try:
            value = json.loads(cfg.read_text(encoding="utf-8")).get("games_root")
            if value:
                return Path(value).expanduser()
        except Exception:
            continue
    raise SystemExit(
        "No games root configured. Pass --root, set GAMEDEV_GAMES_ROOT, or run the "
        "bootstrap installer so it records games_root in .claude/gamedev/config.json."
    )
STATE_DIR = ".studio"
VENDOR_DIR = Path(".claude") / "universal"
MARK_START = "<!-- UNIVERSAL-AGENTS:START (managed by 49-game-dev; edit via the skill) -->"
MARK_END = "<!-- UNIVERSAL-AGENTS:END -->"
LEGAL_SKILLS = ["brief", "compliance-check", "legal-response", "legal-risk-assessment",
                "meeting-briefing", "review-contract", "signature-request", "triage-nda", "vendor-check"]


# ---------------------------------------------------------------- universal agents
def _rpm_skill(name: str) -> list[Path]:
    return [Path(p).parent for p in glob.glob(str(RPM / "*" / "*" / "*" / "skills" / name / "SKILL.md"))]


def _legal_plugin_dir() -> Path | None:
    for pj in glob.glob(str(RPM / "*" / "*" / "*" / ".claude-plugin" / "plugin.json")):
        try:
            if json.loads(Path(pj).read_text(encoding="utf-8")).get("name") == "legal":
                return Path(pj).parent.parent
        except Exception:
            continue
    return None


def universal_specs() -> list[dict]:
    """Each spec: id, role, invoke (how to call it), sources {dest_rel: src_path}."""
    specs = []

    # 1. Log Session -> universal-session-learner
    # Prefer the user-level copy at ~/.claude/skills/ : it carries the user's own edits (e.g. the
    # "no secret ever enters learning_docs" rule added 2026-11-24) and survives plugin updates.
    # Fall back to the plugin cache when no user-level copy exists.
    srcs = {}
    usl = HOME / ".claude" / "skills" / "universal-session-learner"
    if usl.is_dir():
        srcs["skills/universal-session-learner"] = usl
    else:
        found = _rpm_skill("universal-session-learner")
        if found:
            srcs["skills/universal-session-learner"] = found[0]
    specs.append({"id": "log-session", "role": "Universal Log Session agent",
                  "invoke": "universal-session-learner skill (/log-session, /resume, \"log session\", \"where were we\")",
                  "copyable": True, "sources": srcs})

    # 2. Security -> ThreatLens skill + its 7 agents (user-level)
    srcs = {}
    tl = HOME / ".claude" / "skills" / "threatlens"
    if tl.is_dir():
        srcs["skills/threatlens"] = tl
    for a in sorted((HOME / ".claude" / "agents").glob("threatlens-*.md")):
        srcs[f"agents/{a.name}"] = a
    specs.append({"id": "security", "role": "Universal Internal Security Analyzer",
                  "invoke": "threatlens skill (\"install ThreatLens\" once per game, then \"run security check\")",
                  "copyable": True, "sources": srcs})

    # 3. Legal -> Anthropic legal plugin (9 skills)
    srcs = {}
    lp = _legal_plugin_dir()
    if lp:
        for s in LEGAL_SKILLS:
            d = lp / "skills" / s
            if d.is_dir():
                srcs[f"skills/{s if s.startswith('legal-') else 'legal-' + s}"] = d
    specs.append({"id": "legal", "role": "Universal Legal agent",
                  "invoke": "legal plugin skills (legal:compliance-check, legal:legal-risk-assessment, legal:review-contract, ...)",
                  "copyable": True, "sources": srcs})

    # 4. Deep Learning -> built-in deep-research skill (cannot be copied)
    specs.append({"id": "deep-research", "role": "Universal Deep Learning agent",
                  "invoke": "anthropic-skills:deep-research (built in; needs the Agent tool)",
                  "copyable": False, "sources": {}})

    # 5. Video/Audio editing -> ffmpeg-skill (npm: `npx ffmpeg-skill setup`, user-level)
    srcs = {}
    ff = HOME / ".claude" / "skills" / "ffmpeg-skill"
    if ff.is_dir():
        srcs["skills/ffmpeg-skill"] = ff
    specs.append({"id": "video-editing", "role": "Universal Video/Audio Editing agent",
                  "invoke": "ffmpeg-skill skill (trailers, gameplay clips, captions, loudness, platform exports). Refresh: npx ffmpeg-skill setup",
                  "copyable": True, "sources": srcs})

    # 6. Secrets -> 1password-secrets (user-level; needs the `op` CLI + the desktop app
    #    integration). One skill, two tracks: project/CI secrets and the user's personal logins.
    #    It asks which track and which vault before its first write, so the two never share a
    #    vault — a CI token scoped to Personal could otherwise read their real passwords.
    srcs = {}
    op = HOME / ".claude" / "skills" / "1password-secrets"
    if op.is_dir():
        srcs["skills/1password-secrets"] = op
    specs.append({"id": "secrets", "role": "Universal Secrets agent (1Password CLI)",
                  "invoke": "1password-secrets skill (\"Run 1Password\", \"save passwords\", API keys, .env setup, op run, CI secrets, and the user's own Personal-vault logins; also runs a secrets pass during \"log session\"). Needs: winget install --id AgileBits.1Password.CLI --exact, then the desktop app's Settings > Developer > Integrate with 1Password CLI",
                  "copyable": True, "sources": srcs})
    return specs


def _hash_path(p: Path) -> str:
    h = hashlib.sha256()
    files = [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())
    for f in files:
        h.update(str(f.relative_to(p if p.is_dir() else p.parent)).replace("\\", "/").encode())
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def _manifest_path(root: Path) -> Path:
    return root / VENDOR_DIR / "manifest.json"


def _load_manifest(root: Path) -> dict:
    mp = _manifest_path(root)
    return json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {"agents": {}}


def universals_check(root: Path) -> list[dict]:
    man = _load_manifest(root).get("agents", {})
    out = []
    for spec in universal_specs():
        entry = {"id": spec["id"], "role": spec["role"], "invoke": spec["invoke"], "items": []}
        registered = spec["id"] in man
        if not spec["copyable"]:
            entry["status"] = "ok" if registered else "missing"
            entry["note"] = "built-in skill: registered in root CLAUDE.md only"
        elif not spec["sources"]:
            vend_exists = registered and all((root / VENDOR_DIR / rel).exists() for rel in man[spec["id"]].get("files", {}))
            entry["status"] = "source-not-found" + ("(vendored copy kept)" if vend_exists else "")
        else:
            states = []
            for rel, src in spec["sources"].items():
                dest = root / VENDOR_DIR / rel
                if not dest.exists():
                    st = "missing"
                elif _hash_path(dest) != _hash_path(src):
                    st = "outdated"
                else:
                    st = "ok"
                states.append(st)
                entry["items"].append({"path": rel, "status": st, "source": str(src)})
            if not registered or "missing" in states:
                entry["status"] = "missing" if all(s == "missing" for s in states) or not registered else "incomplete"
            elif "outdated" in states:
                entry["status"] = "outdated"
            else:
                entry["status"] = "ok"
        out.append(entry)
    return out


def universals_install(root: Path, refresh: bool = False) -> list[dict]:
    """Add what is missing, skip what is present. --refresh also re-copies outdated items."""
    man = _load_manifest(root)
    actions = []
    for spec in universal_specs():
        rec = man["agents"].setdefault(spec["id"], {"role": spec["role"], "files": {}})
        rec["invoke"] = spec["invoke"]
        if not spec["copyable"]:
            actions.append({"id": spec["id"], "action": "registered (built-in, nothing to copy)"})
            continue
        if not spec["sources"]:
            actions.append({"id": spec["id"], "action": "SKIPPED: source not found on this machine"})
            continue
        for rel, src in spec["sources"].items():
            dest = root / VENDOR_DIR / rel
            if dest.exists() and not refresh:
                actions.append({"id": spec["id"], "path": rel, "action": "skipped (already present)"})
                rec["files"].setdefault(rel, {"source": str(src), "hash": _hash_path(dest)})
                continue
            if dest.exists() and _hash_path(dest) == _hash_path(src):
                actions.append({"id": spec["id"], "path": rel, "action": "skipped (up to date)"})
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            if src.is_dir():
                if dest.exists():
                    backup = dest.with_name(dest.name + ".bak-" + dt.datetime.now().strftime("%Y%m%d%H%M%S"))
                    dest.rename(backup)
                shutil.copytree(src, dest)
            else:
                shutil.copy2(src, dest)
            rec["files"][rel] = {"source": str(src), "hash": _hash_path(dest)}
            actions.append({"id": spec["id"], "path": rel, "action": "updated" if refresh else "added"})
    man["updated"] = dt.datetime.now().isoformat(timespec="seconds")
    _manifest_path(root).parent.mkdir(parents=True, exist_ok=True)
    _manifest_path(root).write_text(json.dumps(man, indent=2), encoding="utf-8")
    write_root_claude_md(root)
    actions.append({"id": "root-CLAUDE.md", "action": "universal agents section written"})
    return actions


def write_root_claude_md(root: Path) -> None:
    v = (root / VENDOR_DIR).as_posix()
    block = f"""{MARK_START}
## Universal agents (available in every game under this folder)

These are installed once for the whole games folder. Fallback copies live in
`{v}/`; use a fallback only when the named skill is not available in the session
(Read its SKILL.md and follow it).

| Role | Use | When |
|---|---|---|
| Log Session | `universal-session-learner` skill. Fallback: `{v}/skills/universal-session-learner/SKILL.md` | At session start (resume and fetch learnings), on "log session" / "save and close", and before commits. Writes `learning_docs/` inside the game folder |
| Security analyzer | `threatlens` skill + `threatlens-*` agents. Fallback: `{v}/skills/threatlens/` and `{v}/agents/` | "install ThreatLens" once per game, then "run security check" before sharing or releasing a build |
| Legal | `legal` plugin skills (`legal:compliance-check`, `legal:legal-risk-assessment`, `legal:review-contract`, ...). Fallback: `{v}/skills/legal-*/` | Asset/music/font licenses, store terms, EULAs, privacy, name/IP checks before publishing. Not a substitute for a lawyer |
| Deep learning / research | `anthropic-skills:deep-research` (built in) | Researching genres, mechanics, comparable games, engines or markets across many sources |
| Video / audio editing | `ffmpeg-skill` skill. Fallback: `{v}/skills/ffmpeg-skill/SKILL.md` | Trailers, gameplay clips, GIFs, captions, music/SFX loudness, store and social exports. Needs FFmpeg 6.1+ (check: `npx ffmpeg-skill doctor`); refresh with `npx ffmpeg-skill setup` |
| Secrets (1Password) | `1password-secrets` skill. Fallback: `{v}/skills/1password-secrets/SKILL.md` | "Run 1Password", "save passwords", any API key, token, store/publisher credential, analytics key, signing key or `.env` — **and** the user's own Personal-vault logins. One skill, two tracks: it **asks which track and which vault before its first write**, then records the project choice in `.claude/1password/config.json`. Project values live in 1Password; the repo holds only `op://vault/item/field` references and runs via `op run --env-file=.env.op -- <cmd>`. Never put project or CI secrets in `Personal` — a CI token scoped there could read real passwords. Also runs a secrets pass during "log session", which can be muted. **Never commit a plaintext `.env`, and never write a credential value into `learning_docs/` or a session log** |

### Secrets gate — applies to every game, before any build leaves this machine

Run these before `/release-checklist`, `/launch-checklist`, `/security-audit`, a store upload, or
sharing a build with a playtester. They are cheap and catch the mistakes that cannot be undone:

1. **No credential in the shipped build.** Grep the build output and any bundled config for
   `sk_`, `sk-ant`, `AKIA`, `eyJ`, `ghp_`, `-----BEGIN`, `service_role`, `://user:pass@`. A key
   compiled into a client binary or a web bundle is public the moment the build ships — a player
   can extract it, and `op run` does not prevent this: the value is baked in at build time.
   Anything the client genuinely needs must be a public, rate-limited, revocable key.
2. **No plaintext `.env` tracked or present.** `git ls-files | grep -E '^\\.env'` returns only
   `.env.op` / `.env.example`. Resolved `op inject` output is gitignored **and** untracked —
   `git ls-files --error-unmatch <file>` must fail.
3. **No credential value in docs.** Grep `learning_docs/`, `Security Audits/`, `design/`, READMEs
   and changelogs for the same patterns. Committed markdown is the most-missed leak path.
4. **No `--no-masking`** in any npm script, Makefile, Dockerfile or CI workflow, and nothing
   `echo`ing a resolved secret in a pipeline step.
5. **Store and signing credentials** (Steam/itch/console publisher tokens, signing keys, upload
   tokens) live in 1Password, reach CI through a vault-scoped `OP_SERVICE_ACCOUNT_TOKEN`, and are
   never pasted into a workflow file or a chat.
6. **Anything that was ever committed is rotated**, not just removed. A secret in git history is in
   every clone and fork; deleting the line changes nothing.

Commands and setup: the `1password-secrets` skill. Never ask for a credential value — ask for its
`op://vault/item/field` reference.

Game studio workflows (new game, resume, organize folders) are run by the
`49-game-dev` skill. Per-game settings are in each game's own `CLAUDE.md` and
`project.yaml`, which take precedence inside that game.
{MARK_END}"""
    cm = root / "CLAUDE.md"
    text = cm.read_text(encoding="utf-8") if cm.exists() else "# Game Studio (root)\n\nThis folder holds every game project. Each game is its own Claude Code Game Studios project; open sessions inside a game's folder so its hooks and rules load.\n"
    if MARK_START in text and MARK_END in text:
        text = re.sub(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), lambda _m: block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    cm.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- config / registry
def cfg_path(root: Path) -> Path:
    return root / STATE_DIR / "config.json"


def reg_path(root: Path) -> Path:
    return root / STATE_DIR / "registry.json"


def load_cfg(root: Path) -> dict | None:
    p = cfg_path(root)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def load_reg(root: Path) -> dict:
    p = reg_path(root)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"games": []}


def save_reg(root: Path, reg: dict) -> None:
    reg_path(root).parent.mkdir(parents=True, exist_ok=True)
    reg_path(root).write_text(json.dumps(reg, indent=2), encoding="utf-8")


def format_name(name: str, style: str, number: int) -> str:
    words = re.findall(r"[A-Za-z0-9]+", name)
    if not words:
        raise SystemExit("game name has no letters or digits")
    if style == "kebab":
        base = "-".join(w.lower() for w in words)
    elif style == "snake":
        base = "_".join(w.lower() for w in words)
    elif style == "pascal":
        base = "".join(w[:1].upper() + w[1:] for w in words)
    else:  # title
        base = " ".join(w[:1].upper() + w[1:] for w in words)
    return base


def game_folder_name(cfg: dict, name: str, number: int) -> str:
    base = format_name(name, cfg["naming"], number)
    if cfg.get("pattern"):
        # e.g. "{num:02d}. {name} - {date:%d-%b-%y}" -> "01. dusk-fishing - 21-Nov-26"
        return cfg["pattern"].format(num=number, name=base, date=dt.date.today())
    pre = cfg.get("prefix", "none")
    if pre == "number":
        base = f"{number:02d}{'-' if cfg['naming'] != 'title' else ' - '}{base}"
    elif pre == "date":
        base = f"{dt.date.today():%Y-%m}{'-' if cfg['naming'] != 'title' else ' - '}{base}"
    return base


def group_dir(cfg: dict, group: str | None, genre: str | None = None) -> str:
    if cfg["grouping"] == "status-genre":
        if not genre:
            raise SystemExit("this layout (status/genre) needs --genre")
        status = group or (cfg.get("groups") or ["Active"])[0]
        return f"{status}/{format_name(genre, cfg['naming'], 0)}"
    if cfg["grouping"] == "flat":
        return ""
    if cfg["grouping"] == "year":
        return group or str(dt.date.today().year)
    groups = cfg.get("groups") or []
    if group is None:
        if not groups:
            raise SystemExit("this layout needs --group")
        group = groups[0]
    return group


def cmd_init(a) -> dict:
    root = Path(a.root)
    root.mkdir(parents=True, exist_ok=True)
    cfg = load_cfg(root) or {}
    cfg.update({
        "naming": a.naming, "prefix": a.prefix, "pattern": a.pattern or None, "grouping": a.grouping,
        "groups": [g.strip() for g in (a.groups or "").split(",") if g.strip()],
        "games_dir": a.games_dir or "",
        "template": a.template, "upstream": UPSTREAM,
        "created": cfg.get("created") or dt.datetime.now().isoformat(timespec="seconds"),
    })
    cfg_path(root).parent.mkdir(parents=True, exist_ok=True)
    cfg_path(root).write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    base = root / cfg["games_dir"] if cfg["games_dir"] else root
    for g in cfg["groups"] if cfg["grouping"] in ("status", "genre", "custom", "status-genre") else []:
        (base / g).mkdir(parents=True, exist_ok=True)
    return {"config": cfg, "path": str(cfg_path(root))}


def _git(args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def cmd_new_game(a) -> dict:
    root = Path(a.root)
    cfg = load_cfg(root)
    if not cfg:
        raise SystemExit("not initialised: run `init` first")
    reg = load_reg(root)
    if any(g["name"].lower() == a.name.lower() for g in reg["games"]):
        raise SystemExit(f"a game named {a.name!r} is already registered")
    number = max([g.get("number", 0) for g in reg["games"]] + [0]) + 1
    base = root / cfg["games_dir"] if cfg["games_dir"] else root
    dest = base / group_dir(cfg, a.group, a.genre) / game_folder_name(cfg, a.name, number)
    if dest.exists():
        raise SystemExit(f"folder already exists: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    tpl = Path(cfg["template"])
    src = str(tpl) if (tpl / ".git").exists() and not a.from_github else cfg["upstream"]
    r = _git(["clone", "--quiet", *(["--no-hardlinks"] if src == str(tpl) else []), src, str(dest)])
    if r.returncode != 0:
        raise SystemExit("git clone failed: " + r.stderr.strip())
    # The game's own repo: keep the template as 'upstream' for /upgrade, no 'origin' until the user adds one.
    _git(["remote", "rename", "origin", "upstream"], dest)
    _git(["remote", "set-url", "upstream", cfg["upstream"]], dest)
    rel = dest.relative_to(root).as_posix()
    game = {"name": a.name, "number": number, "path": rel, "group": a.group or ((cfg.get("groups") or [None])[0] if cfg["grouping"] in ("status", "status-genre") else None),
            "genre": a.genre, "pitch": a.pitch, "created": dt.datetime.now().isoformat(timespec="seconds"),
            "last_opened": None}
    reg["games"].append(game)
    save_reg(root, reg)
    (dest / ".studio-game.json").write_text(json.dumps(game, indent=2), encoding="utf-8")
    with open(dest / ".git" / "info" / "exclude", "a", encoding="utf-8") as fh:
        fh.write("\n.studio-game.json\n")
    return {"game": game, "abs_path": str(dest), "cloned_from": src}


def cmd_register(a) -> dict:
    root = Path(a.root)
    p = Path(a.path).resolve()
    if not (p / "CLAUDE.md").exists():
        raise SystemExit(f"{p} does not look like a Game Studios project (no CLAUDE.md)")
    reg = load_reg(root)
    rel = os.path.relpath(p, root).replace("\\", "/")
    if any(g["path"] == rel for g in reg["games"]):
        return {"status": "already registered", "path": rel}
    number = max([g.get("number", 0) for g in reg["games"]] + [0]) + 1
    game = {"name": a.name or p.name, "number": number, "path": rel, "group": a.group, "genre": None,
            "pitch": None, "created": dt.datetime.now().isoformat(timespec="seconds"), "last_opened": None}
    reg["games"].append(game)
    save_reg(root, reg)
    return {"status": "registered", "game": game}


def _find(reg: dict, name: str) -> dict:
    hits = [g for g in reg["games"] if g["name"].lower() == name.lower()] or \
           [g for g in reg["games"] if name.lower() in g["name"].lower() or name.lower() in g["path"].lower()]
    if len(hits) != 1:
        raise SystemExit(f"{len(hits)} games match {name!r}: " + ", ".join(g["name"] for g in hits))
    return hits[0]


def _latest(p: Path, pattern: str) -> Path | None:
    files = [Path(f) for f in glob.glob(str(p / pattern), recursive=True)]
    return max(files, key=lambda f: f.stat().st_mtime) if files else None


def game_state(root: Path, g: dict) -> dict:
    p = root / g["path"]
    st = {"name": g["name"], "path": str(p), "exists": p.exists(), "group": g.get("group")}
    if not p.exists():
        return st
    r = _git(["log", "-3", "--format=%cs %s"], p)
    st["recent_commits"] = r.stdout.strip().splitlines() if r.returncode == 0 else []
    r = _git(["status", "--porcelain"], p)
    st["uncommitted_changes"] = len(r.stdout.splitlines()) if r.returncode == 0 else None
    active = p / "production" / "session-state" / "active.md"
    st["active_md"] = str(active) if active.exists() and active.stat().st_size > 0 else None
    st["last_session_log"] = str(x) if (x := _latest(p, "learning_docs/Sessions/**/*_Session_*.md")) else None
    st["game_brief"] = str(p / "design" / "game-brief.md") if (p / "design" / "game-brief.md").exists() else None
    st["prototypes"] = sorted(d.name for d in (p / "prototypes").iterdir() if d.is_dir()) if (p / "prototypes").is_dir() else []
    st["security_profile"] = (p / ".claude" / "security" / "profile.md").exists()
    mt = [f.stat().st_mtime for f in p.rglob("*") if f.is_file() and ".git" not in f.parts][:5000]
    st["last_modified"] = dt.datetime.fromtimestamp(max(mt)).isoformat(timespec="minutes") if mt else None
    st["last_opened"] = g.get("last_opened")
    return st


def cmd_list(a) -> dict:
    root = Path(a.root)
    reg = load_reg(root)
    games = [game_state(root, g) for g in reg["games"]]
    games.sort(key=lambda s: s.get("last_modified") or "", reverse=True)
    return {"games": games}


def cmd_rename(a) -> dict:
    """Give a game its real name (and optionally a genre/status): keeps its number and creation date."""
    root = Path(a.root)
    cfg = load_cfg(root)
    reg = load_reg(root)
    g = _find(reg, a.game)
    if a.name.lower() != g["name"].lower() and any(x["name"].lower() == a.name.lower() for x in reg["games"]):
        raise SystemExit(f"a game named {a.name!r} is already registered")
    src = root / g["path"]
    genre = a.genre or g.get("genre")
    status = a.group or g.get("group")
    created = dt.date.fromisoformat(g["created"][:10])
    if cfg.get("pattern"):
        folder = cfg["pattern"].format(num=g["number"], name=format_name(a.name, cfg["naming"], 0), date=created)
    else:
        folder = game_folder_name(cfg, a.name, g["number"])
    base = root / cfg["games_dir"] if cfg["games_dir"] else root
    dest = base / group_dir(cfg, status, genre) / folder
    if dest.exists():
        raise SystemExit(f"destination exists: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.rename(src, dest)
    except OSError as e:
        raise SystemExit(f"could not move (is a session or program open inside the folder?): {e}")
    old_parent = src.parent
    while old_parent != base and old_parent.parent != base and old_parent.exists() and not any(old_parent.iterdir()):
        old_parent.rmdir()  # only an emptied genre folder; status folders stay
        old_parent = old_parent.parent
    g.update({"name": a.name, "path": dest.relative_to(root).as_posix(), "genre": genre, "group": status})
    save_reg(root, reg)
    (dest / ".studio-game.json").write_text(json.dumps(g, indent=2), encoding="utf-8")
    return {"renamed": g, "abs_path": str(dest), "from": str(src)}


def cmd_resume(a) -> dict:
    root = Path(a.root)
    reg = load_reg(root)
    g = _find(reg, a.game)
    g["last_opened"] = dt.datetime.now().isoformat(timespec="seconds")
    save_reg(root, reg)
    return game_state(root, g)


def cmd_move(a) -> dict:
    root = Path(a.root)
    cfg = load_cfg(root)
    reg = load_reg(root)
    g = _find(reg, a.game)
    src = root / g["path"]
    base = root / cfg["games_dir"] if cfg["games_dir"] else root
    dest = base / group_dir(cfg, a.group, g.get("genre")) / src.name
    if dest.exists():
        raise SystemExit(f"destination exists: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dest))
    g["path"], g["group"] = dest.relative_to(root).as_posix(), a.group
    save_reg(root, reg)
    return {"moved": g}


def cmd_status(a) -> dict:
    root = Path(a.root)
    return {"root": str(root), "root_exists": root.exists(), "config": load_cfg(root),
            "games_registered": len(load_reg(root)["games"]),
            "universals": universals_check(root) if root.exists() else None}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", default=argparse.SUPPRESS)
    common.add_argument("--text", action="store_true", default=argparse.SUPPRESS, help="indent output for reading")
    ap.add_argument("--root", default=None)
    ap.add_argument("--text", action="store_true", help="indent output for reading")
    sub = ap.add_subparsers(dest="cmd", required=True)
    _add = sub.add_parser
    sub.add_parser = lambda *x, **k: _add(*x, parents=[common], **k)
    sub.add_parser("status")
    u = sub.add_parser("universals")
    u.add_argument("action", choices=["check", "install"])
    u.add_argument("--refresh", action="store_true")
    i = sub.add_parser("init")
    i.add_argument("--naming", choices=["title", "kebab", "snake", "pascal"], required=True)
    i.add_argument("--prefix", choices=["none", "number", "date"], default="none")
    i.add_argument("--grouping", choices=["flat", "status", "genre", "year", "custom", "status-genre"], required=True)
    i.add_argument("--groups", default="")
    i.add_argument("--pattern", default="", help='folder name pattern, tokens {num} {name} {date}, e.g. "{num:02d}. {name} - {date:%%d-%%b-%%y}"')
    i.add_argument("--games-dir", default="")
    i.add_argument("--template", default="",
                   help="local CCGS template clone; defaults to <root>/Claude-Code-Game-Studios")
    n = sub.add_parser("new-game")
    n.add_argument("--name", required=True)
    n.add_argument("--group")
    n.add_argument("--genre")
    n.add_argument("--pitch")
    n.add_argument("--from-github", action="store_true")
    r = sub.add_parser("register")
    r.add_argument("--path", required=True)
    r.add_argument("--name")
    r.add_argument("--group")
    sub.add_parser("list")
    rs = sub.add_parser("resume")
    rs.add_argument("--game", required=True)
    rn = sub.add_parser("rename")
    rn.add_argument("--game", required=True)
    rn.add_argument("--name", required=True)
    rn.add_argument("--genre")
    rn.add_argument("--group")
    m = sub.add_parser("move")
    m.add_argument("--game", required=True)
    m.add_argument("--group", required=True)
    a = ap.parse_args()

    # Resolve the root once, here, so every command sees the same value and the
    # precedence chain lives in exactly one place.
    a.root = str(resolve_root(getattr(a, "root", None)))
    if getattr(a, "template", None) == "":
        a.template = str(Path(a.root) / "Claude-Code-Game-Studios")

    if a.cmd == "universals":
        res = universals_check(Path(a.root)) if a.action == "check" else universals_install(Path(a.root), a.refresh)
    else:
        res = {"status": cmd_status, "init": cmd_init, "new-game": cmd_new_game, "register": cmd_register,
               "list": cmd_list, "resume": cmd_resume, "move": cmd_move, "rename": cmd_rename}[a.cmd](a)
    print(json.dumps(res, indent=2 if a.text else None, default=str))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
