# Uninstall and revert

**A public installer without an uninstaller is a trust problem.** This is the other half of the contract made in `INSTALL.md`.

Triggered by: *"uninstall the gamedev skills"*, *"undo that install"*, `/start-game-dev uninstall`, or the `Uninstall` option in the maintenance question.

## What uninstall is

**Restore, not delete.** Every file this bootstrap wrote either replaced something — in which case the backup comes back — or was new, in which case it is renamed aside rather than removed.

That asymmetry is deliberate. A person who uninstalls and then changes their mind should lose nothing.

## The sequence

**1. Read `install_log` from the state file.** It records every path written and its backup partner.

If there is no state file, or it has no `install_log`, say so plainly:

> I have no record of what was installed here, so I cannot safely undo it. I can tell you the paths this installer *would* have used, and you can check them yourself — but I will not delete anything I cannot prove I created.

Then list the standard paths and stop. **Do not guess and delete.**

**2. Classify every path.** Read-only:

| Finding | What it means |
|---|---|
| Exists, stamped with our version, unmodified since | Ours. Safe to revert |
| Exists, stamped, **content changed since** | They edited it. ⚠️ Flag separately and ask per file |
| Exists, **not stamped** | Not ours, whatever the log says. Leave it, and say why |
| Missing | Already gone. Report, carry on |
| Has a `.bak-<timestamp>` partner | The backup will be restored over it |

**3. Show the plan, then ask once.** Same discipline as the install card:

```
UNINSTALL PLAN                                                  nothing done yet

RESTORE FROM BACKUP                                                            1
  ~/.claude/skills/49-game-dev/SKILL.md
    <- 49-game-dev/SKILL.md.bak-20261202-0143

MOVE ASIDE (created by this installer, no backup existed)                      9
  ~/.claude/skills/start-game-dev/            -> .removed-20261202-0210/
  ~/.claude/skills/ai-gamedev-workflow/       -> .removed-20261202-0210/
  ~/.claude/gamedev/config.json               -> .removed-20261202-0210/

YOU EDITED THESE - I will not touch them unless you say so                     1
  ~/.claude/skills/49-game-dev/scripts/studio.py   (changed since install)

LEAVING ALONE                                                                  2
  ~/.claude/gamedev-profile/      your profile - say "delete my profile" to remove it
  ~/gamedev-knowledge/            the guide and index - yours to keep

Proceed?   [Restore and move aside]  [Only restore backups]  [Cancel]
```

**4. Act on an explicit yes only.** Move aside into one timestamped `.removed-<timestamp>/` folder, so a single rename undoes the whole uninstall.

**5. Leave the state file behind, with `mode: "off"`.** This is the one thing uninstall *writes*. It means a later run says *"setup was declined on `<date>`"* rather than cheerfully reinstalling. `muted_at` is set to today.

If they want it gone entirely, that is a separate explicit request.

## The profile is not part of the install

It holds what the person told you about themselves, and it survives an uninstall by default. Removing it needs its own request — *"delete my profile"* — and its own confirmation, because there is no backup of a thing that only ever existed here.

The knowledge files are the same: theirs to keep.

## What uninstall never does

- **Never `rm -rf` anything.** Rename, always.
- **Never touch a path not in `install_log`.**
- **Never remove a file it cannot prove it created** — an unstamped file stays, and the reason is said out loud.
- **Never revert an edited file without asking per file.** Their edit may be the only copy of work they care about.
- **Never uninstall the pointed-at dependencies.** `threatlens`, `ffmpeg-skill` and the rest were never installed by this, and removing them would exceed the scope the person approved.

## Verify, then report

After acting, read back: each restored file is where it should be, each moved-aside path is gone from its original location and present in `.removed-<timestamp>/`. Report file by file.

Then say the one thing they need: *"Everything is in `.removed-20261202-0210/`. Rename it back if you change your mind."*

---

*Back to `INSTALL.md`.*
