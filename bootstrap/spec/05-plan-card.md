# Step 7 — the plan card

**Nothing has been written yet. This is where the person sees exactly what will be, and says yes or no to all of it at once.**

## Provenance is the point

Every value on the card carries where it came from. A person cannot approve a plan whose values appeared from nowhere.

| Tag | Means |
|---|---|
| `you said` | They answered a question with it. Quote their wording where it was free text |
| `FOUND` | The survey proved it, and the card names the proof |
| `already set` | A previous install recorded it, and it is unchanged |
| `assumed` | Nobody could answer, so a `(Recommended)` option was taken. Also goes in `assumptions` |
| `default` | The spec's default, and nothing contradicted it |

## The shape

```
Here is everything I would write. Nothing has been written yet.

SCOPE
  Install for            All your projects          you said
  Skills directory       ~/.claude/skills           FOUND  ~/.claude/ exists
  State file             ~/.claude/gamedev/config.json

FILES I WOULD CREATE                                                  11
  ~/.claude/skills/start-game-dev/SKILL.md                            new
  ~/.claude/skills/49-game-dev/SKILL.md                               new
  ~/.claude/skills/49-game-dev/scripts/studio.py                      new
  ~/.claude/skills/ai-gamedev-workflow/SKILL.md                       new
  ~/.claude/gamedev/config.json                                       new
  ~/.claude/gamedev-profile/ (9 files)                                 new
  ~/gamedev-knowledge/AI-Game-Dev-Workflows-2026.md                   new
  ~/gamedev-knowledge/VIDEO-INDEX.md                                  new

FILES I WOULD BACK UP FIRST                                            1
  ~/.claude/skills/49-game-dev/SKILL.md
    -> 49-game-dev/SKILL.md.bak-20261202-0143   (yours, unstamped: I will
       merge rather than replace, and show you the merge first)

SETTINGS
  Games root             D:/Games                   you said
  Knowledge root         ~/gamedev-knowledge        default
  Engine                 Godot                      FOUND  project.godot
  Profile                saved, ~/.claude/gamedev-profile/   you said
  Profiling              no                         default
  Needs generating       characters, props, HUD     you said

SWITCHED OFF, because the dependency is absent
  Secrets management     1password-secrets ABSENT - install the plugin to enable
  Video and audio        ffmpeg-skill ABSENT - npx ffmpeg-skill setup
  Security auditing      threatlens ABSENT - install the plugin to enable

NOT TOUCHED
  Nothing outside ~/.claude/ and ~/gamedev-knowledge/
  No git operation. No package install. No network call beyond this repo.
```

## Rules

1. **Every file, listed individually.** A count is not a plan. `~/.claude/gamedev-profile/ (9 files)` is acceptable only when the nine are enumerated in `spec/10-profile.md` and you name that file.
2. **Backups are part of the plan, not an implementation detail.** Show the `.bak-<timestamp>` name you would use.
3. **An unstamped existing file is theirs.** Say you will merge and show the merge first. Never offer to replace it.
4. **`SWITCHED OFF` is required when anything is absent**, with the one command or plugin name that would enable it. This is the honest half of the card and the part people remember.
5. **`NOT TOUCHED` is required.** Naming the boundary is what makes the scope credible.
6. **Dry-run scope stops here.** If they chose *show me and write nothing*, print the card, say nothing was written, and go to `spec/07-handoff.md`. Do not ask the save question.

## The save question

One question, after the card:

- **`Save them`** → `spec/06-write.md`
- **`Change something`** → ask what, change it, **show the card again** with the new value tagged `you said`, then ask again
- **`Don't save`** → write nothing, say so plainly, and offer `mode: "off"` so they are not asked next time. Do not write `off` without asking

A skipped answer is not a yes. Ask once more in plain text, then treat it as `Don't save`.

## Non-interactive

Print the card, list every question that went unasked with the option taken, and **stop**. Write only if `GAMEDEV_BOOTSTRAP_YES=1` is set in the environment.

---

*Next: `spec/06-write.md`.*
