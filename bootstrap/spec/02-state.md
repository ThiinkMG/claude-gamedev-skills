# Steps 2 and 3 — Read state, then branch

## The state file

At `~/.claude/gamedev/config.json` (universal) or `<project>/.claude/gamedev/config.json` (project). Check both — a person can have one of each.

It is **versioned, dated, and holds no secret values**, so it is safe to commit.

```json
{
  "version": 1,
  "bootstrap_version": "1.0.0",
  "spec_version": 1,
  "mode": "universal",
  "platform": "claude-code",
  "skills_dir": "~/.claude/skills",
  "games_root": null,
  "knowledge_root": null,
  "profile_mode": "rederive",
  "profile_path": null,
  "installed_skills": ["start-game-dev", "49-game-dev", "ai-gamedev-workflow"],
  "pointed_at_only": ["threatlens", "1password-secrets", "ffmpeg-skill"],
  "ccgs_pin": null,
  "install_log": [],
  "assumptions": [],
  "consent": { "platform_profiling": "no" },
  "muted_at": null,
  "installed": "2026-12-01",
  "updated": "2026-12-01"
}
```

| Field | Values and meaning |
|---|---|
| `mode` | `universal` · `project` · `off` (they declined — see below) |
| `profile_mode` | `rederive` (default) · `save` · `none` |
| `install_log` | Every path written, with its `.bak-<timestamp>` partner if one was made. **This is what makes uninstall possible** |
| `assumptions` | Values taken from a `(Recommended)` option because nobody could answer |
| `consent` | What the person agreed to. Absent keys mean no |
| `muted_at` | ISO date they declined. Non-null with `mode: "off"` means never ask again |

## Step 2 — the absence of this file is the install trigger

No state file, at either location → this is a **fresh install**. Go to step 4.

Do not interpret a missing file as an error, and do not create one yet.

## Step 3 — branch before you ask anything

| State | What you do |
|---|---|
| **No file** | Fresh install. Continue to step 4 |
| **`mode: "off"`** | 🛑 **Stop.** Say: *"Setup was declined on `<muted_at>`. Say 'unmute' if you want to change that."* Ask nothing. Survey nothing. **Muting means muted** |
| `bootstrap_version` matches the manifest | **Already installed.** Run step 4's survey read-only, then ask **one** maintenance question: `Verify the install` / `Check for updates` / `Uninstall` / `Nothing, thanks`. Do not run the interview |
| `bootstrap_version` older than the manifest | **Stale.** Show the `CHANGELOG.md` entries between the two versions, then ask once whether to update. An update re-runs steps 7–9 only for files whose manifest hash changed |
| `install_log` records a step that never completed | **Partial.** Resume **exactly that step**. Do not restart from step 1, and do not re-ask answered questions |
| File exists but will not parse | **Treat as absent, and say so.** Rename it to `config.json.bak-<timestamp>` before writing a new one. Never delete it — it may be the only record of where a previous install put things |

## Step 3b — search for what a previous run left behind

Required, even on a fresh install: a person may have installed before and deleted the state file, or installed with a different tool. **Read-only.** Glob for:

- `~/.claude/skills/{start-game-dev,49-game-dev,ai-gamedev-workflow}/SKILL.md`
- `**/.claude/skills/{start-game-dev,49-game-dev,ai-gamedev-workflow}/SKILL.md`
- `**/.claude/gamedev/config.json`
- `**/gamedev-profile/profile.json` and `~/.claude/gamedev-profile/`
- `.cursor/rules/gamedev.mdc`, `.windsurf/rules/gamedev.md`
- `AGENTS.md` or `CLAUDE.md` containing `claude-gamedev-skills bootstrap`
- Any `*.bak-*` beside a path you would write to

**Anything found here changes the install from "fresh" to "existing, unrecorded".** Report it in step 5 and treat those files as the person's, not yours: name them, and ask before touching any of them. A file you did not write is never yours to overwrite, whatever its name.

Check the version stamp of any skill you find. A stamped file from an older version is an **update** candidate; an unstamped file is **hand-written or hand-modified** and must be merged, never replaced.

---

*Next: `spec/03-survey.md`.*
