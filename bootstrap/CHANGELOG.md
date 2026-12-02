# Changelog

Append-only. A re-run compares the version stamped in your installed files against
`bootstrap_version` in `manifest.json`, and shows you the entries in between.

## 1.2.0 — 2026-12-02

Platform tiers 2 and 3, so Cursor, Windsurf and `AGENTS.md`-reading editors get a real
install rather than the web-chat fallback.

**Added**

- `templates/platform/cursor/gamedev.mdc.tmpl` → `.cursor/rules/gamedev.mdc`
- `templates/platform/windsurf/gamedev.md.tmpl` → `.windsurf/rules/gamedev.md`
- `templates/platform/agents/AGENTS.md.tmpl` → `AGENTS.md`, between managed markers
- `templates/platform/_shared/gamedev-body.md.tmpl` — the routing logic, workspace
  commands, eight questions and standing rules, **once**

**Why a shared body.** These three files differ only in frontmatter. Written as three
documents they drift: the first one edited becomes right and the other two become wrong
silently, because each still reads fine on its own. So the wrappers carry frontmatter plus
`{{SHARED_BODY}}`, and the installer substitutes the body in before the path tokens.

**Deliberate defaults.** `alwaysApply: false` for Cursor and `trigger: model_decision` for
Windsurf. A rules file that applies to every message in every project burns context on
game-dev routing while someone is writing unrelated code.

**Honesty carried through.** The shared body ends by naming what these platforms do not
give you — no slash commands, no universal agents, `studio.py` only from a terminal — and
the spec says not to delete that section to make an install look better.

## 1.1.0 — 2026-12-02

The profile layer. Optional, local, and off by default.

**Added**

- A user profile: nine files plus a self-ignoring `.gitignore`, holding durable facts about
  the person so they stop re-explaining themselves on every project. `experience.md` records
  dated evidence rather than a grade, and `working-style.md` holds the agreements that were
  previously hardcoded identically into every project context.
- `spec/10-profile.md`, with the rule that reconciles a cross-project profile against the
  four places this system says projects never share state. The profile is defined as a
  fourth shared tier with an enumerated MAY and MUST NOT list, so it cannot become a second
  home for project decisions. The same rule is pasted into `ai-gamedev-workflow`'s own rules
  block, because whoever edits one will not see the other.
- `spec/15-privacy.md`: the disclosure shown *before* the consent question, a plain
  statement that there is no telemetry and no network call beyond fetching the repo, and a
  pre-write secrets guard that refuses any key-shaped string and names the line without
  printing it.
- `gamedev-profile-keeper`, an agent template that proposes profile changes as diffs and
  writes only on approval. Declares `name` and `description` only, per the one precedent
  for an agent a skill writes.
- `docs/user-profile.md` for readers, including how to delete it.

**The boundary, in one line**

Would this fact still be true if you abandoned every project and started something
unrelated tomorrow? Yes is profile material; no belongs in that project's context. So
"I own a Tripo subscription" is a profile fact and "this game uses Tripo for characters"
is not.

**CI**

Now also fails the build if an agent template uses `allowed-tools:` instead of `tools:`,
or carries a skill-only key. An agent with the wrong key set loads fine and can then do
nothing, which is the easiest mistake here and the hardest to notice.

## 1.0.0 — 2026-12-02

First release.

**What it does**

- One pasted prompt points at `INSTALL.md`; all logic lives in the repo, so it can be
  improved without anyone re-copying a prompt.
- A nine-step install: locate, read state, branch, survey, report, interview, plan card,
  write, hand off. Nothing is written until an explicit yes.
- Installs three skills — `start-game-dev`, `49-game-dev` (with `studio.py`) and
  `ai-gamedev-workflow` — plus the synthesis guide and video index if wanted.
- Everything else is pointed at, not copied, and an absent dependency switches a
  documented feature off honestly rather than failing.
- Four platform tiers, from Claude Code down to a web chat that can write nothing and
  says so before asking its first question.
- Dry-run as a scope option, not a flag.
- Uninstall restores backups rather than deleting, and leaves `mode: "off"` behind.

**Fixed on the way in**

- `studio.py` had a hardcoded games root belonging to the author. Replaced with
  `resolve_root()`: `--root`, then `$GAMEDEV_GAMES_ROOT`, then
  `.claude/gamedev/config.json`, then a loud failure. It never guesses.
- `studio.py` read the Claude plugin cache from a Windows-only path, so on macOS and
  Linux every universal agent reported `source-not-found` whether installed or not.
  Now per-OS.
- `49-game-dev`'s description named the author's drive. Descriptions are matched against
  user text, so a stranger's copy must not mention anyone else's paths.
- `VIDEO-INDEX.md` carried a hardcoded path into the author's plugin cache.

**Licensing**

`bootstrap/` is MIT. The repository's documentation stays CC BY 4.0 — a documentation
licence is the wrong instrument for code people will modify.
