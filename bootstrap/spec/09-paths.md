# Paths and tokens

**The source in this repo contains no personal path, and never will.** Tokens are substituted at write time, into the installed copy only. That is what lets CI fail the build if a real path ever appears here.

## The token set

| Token | Means | If it has no value |
|---|---|---|
| `{{GAMES_ROOT}}` | The Claude Code Game Studios root — one folder holding the template plus every game | `49-game-dev` requires `--root` and asks once |
| `{{KNOWLEDGE_ROOT}}` | Where the synthesis guide and video index were installed | `ai-gamedev-workflow`'s `ask` mode is unavailable and says so |
| `{{PROFILE_PATH}}` | The profile folder | Profile features off |
| `{{SKILLS_DIR}}` | `~/.claude/skills` or `<project>/.claude/skills` | Resolved from the scope answer; never empty |

**Never substitute an empty string.** A skill whose path is `""` fails confusingly later. A skill that says "this feature is unavailable because no knowledge root is configured" does not.

## Where the tokens appear

| File | What |
|---|---|
| `skills/49-game-dev/SKILL.md` | Body: the default root line. ⚠️ Its **description** carries no path at all — descriptions are matched against user text, so a stranger's copy must never mention someone else's drive |
| `skills/ai-gamedev-workflow/SKILL.md` | The knowledge-base root |
| `skills/start-game-dev/SKILL.md` | **None.** It refers only to generic `~/.claude/skills/<name>/SKILL.md` |
| `skills/49-game-dev/scripts/studio.py` | **None.** It resolves at runtime instead — see below |

## studio.py resolves at runtime, not at install

A path substituted into code goes stale the moment someone moves their folder. So `studio.py` carries a precedence chain instead, in `resolve_root()`:

```
--root on the command line
  -> $GAMEDEV_GAMES_ROOT
    -> games_root in .claude/gamedev/config.json  (project scope, then user scope)
      -> fail loudly
```

**It fails loudly rather than guessing.** There is no default root, because a default root belonging to whoever wrote the script is worse than an error message.

The same chain is documented here and implemented there. If you change one, change both.

### The plugin cache is per-OS

`studio.py` reads Claude Code's plugin cache to find installed universal agents. The location differs:

| OS | Path |
|---|---|
| Windows | `%APPDATA%/Claude/rpm` |
| macOS | `~/Library/Application Support/Claude/rpm` |
| Linux and other | `$XDG_CONFIG_HOME/Claude/rpm`, else `~/.config/Claude/rpm` |

Handled by `_plugin_cache()`. **A missing cache is a normal state, not an error** — `universals check` must report the agents as `source-not-found` and carry on, because a person may simply not have those plugins.

> This was a real bug: the original was Windows-only, so on macOS and Linux every universal agent reported `source-not-found` whether or not it was installed.

## Expanding `~`

Expand it against the real home directory and write the **absolute** path into config and state. Never write a literal `~` into a file another tool will read — too many tools do not expand it, and the failure is silent.

Displaying `~/...` back to the person is fine, and friendlier.

## Directory creation

Create parents as needed. Creating a directory is not overwriting, so it needs no backup — but it is still a write, so it belongs on the plan card.

---

*Back to `INSTALL.md`, or on to `spec/12-uninstall.md`.*
