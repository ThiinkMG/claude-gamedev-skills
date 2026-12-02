# Changelog

Append-only. A re-run compares the version stamped in your installed files against
`bootstrap_version` in `manifest.json`, and shows you the entries in between.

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
