# `/49-game-dev` — the game workspace engine

> **In one sentence:** It does all the file and folder work for your games — creating them, finding them, organising them — so you never have to remember where anything lives.

| | |
|---|---|
| **Slash command** | `/49-game-dev` |
| **Arguments** | `[new <name> \| resume [<game>] \| list \| move <game> <group> \| check \| setup]` |
| **Lives at** | `~/.claude/skills/49-game-dev/SKILL.md` plus `scripts/studio.py` |
| **Scope** | Personal — available in all your projects on this machine |
| **Difficulty** | Intermediate — usually reached through `/start-game-dev` rather than directly |
| **Needs** | Python 3, `git`. Optionally the `op` CLI for secrets. Normally routed from `/start-game-dev` |

---

## 1. Overview and how it works

This skill owns your **games root** — one folder that holds a clean project template plus every game you have ever started. Each game is its own self-contained project.

The important design decision: **every file operation goes through a script**, `scripts/studio.py`, rather than being improvised. That script exposes nine subcommands (`status`, `universals check|install`, `init`, `new-game`, `register`, `list`, `resume`, `rename`, `move`). Because the work is in a script rather than in prose instructions, the same action produces the same result every time — and the script **never deletes anything**.

Creating a new game clones the template, points the clone's `upstream` remote at the template's GitHub repo (so template upgrades still reach it) with no `origin`, and registers the game in a local registry.

**It is not the front door.** Its triggers were deliberately narrowed so that general phrases like "new game" and "resume my game" belong to [`/start-game-dev`](start-game-dev.md). Typing `/49-game-dev` directly still works and always will — that is an explicit instruction, and explicit always wins.

## 2. When to use (and when not to)

**Use it when**

- You know exactly which operation you want: `/49-game-dev list` beats routing to it.
- You want to check or install the universal agents: `/49-game-dev check`.
- You want to change how your games are named or grouped: `/49-game-dev setup`.
- You're renaming a game that finally has a real title.

**Don't use it when**

- **You're not sure what you want** — use [`/start-game-dev`](start-game-dev.md) and answer one question.
- **You want advice rather than files** (which engine, what will this cost) — that is [`/ai-gamedev-workflow`](ai-gamedev-workflow.md).
- **You want to delete a game.** It won't. "Remove" and "archive" both mean *move to the Archive group*. If you genuinely want files gone, do it yourself, deliberately, outside this skill.

## 3. Triggers and slash commands

| How it starts | Example | Notes |
|---|---|---|
| Slash command | `/49-game-dev` | Asks which of four workflows you want |
| With a subcommand | `/49-game-dev new Lantern Hollow`, `/49-game-dev list`, `/49-game-dev resume`, `/49-game-dev move "Lantern Hollow" Paused`, `/49-game-dev check`, `/49-game-dev setup` | Goes straight to that workflow |
| Routed | — | `/start-game-dev` hands off to it |

**Phrases that deliberately do *not* trigger it:** "new game", "create a game", "make a game", "resume my game", "list my games". Those belong to [`/start-game-dev`](start-game-dev.md). This narrowing is intentional — it stops the two skills competing for the same words.

## 4. Setup steps

1. **Create the folder and copy the whole skill directory:**

   ```powershell
   mkdir -p ~/.claude/skills/49-game-dev
   ```

   ⚠️ **Copy `scripts/` as well as `SKILL.md`.** This skill cannot work without `scripts/studio.py`. Copying only `SKILL.md` gives you a skill that loads and then fails.

2. **Check Python is available:**

   ```powershell
   python --version
   ```

3. **Confirm the skill is visible:**

   ```powershell
   /skills
   ```

4. **Run first-time setup**, which asks four questions about how you want games named and organised:

   ```powershell
   /49-game-dev setup
   ```

   The four questions are folder naming, prefix, grouping, and where games live. Each offers a recommendation. Your answers are written to `<root>/.studio/config.json` and the group folders are created.

**Check it worked:** `/49-game-dev list` runs without error and reports your games (or an empty list).

## 5. Inputs the user should prepare beforehand

- [ ] **A games root folder** — one directory to hold the template and every game. Pick somewhere with space.
- [ ] **Decisions on four organisational questions** — naming style, whether to prefix, how to group, and whether games sit in a `Games` subfolder. *All have recommendations; you can accept them all.*
- [ ] **A working title or a one-line pitch** for a new game. *Optional — a pitch is enough.*
- [ ] **Python 3 and `git` on your PATH.**
- [ ] **The `op` CLI and 1Password desktop app** — *only* if a game will hold a real credential. A single-player prototype with no network needs nothing.

## 6. Use cases

### "Start a new game properly"
Clones the template into a correctly named and grouped folder, registers it, and opens a first session in it. You get a complete project scaffold rather than an empty directory.

### "Which game was I working on?"
`/49-game-dev list` sorts by last modified and shows, per game, its recent commits, uncommitted changes, whether a checkpoint or session log exists, and its prototypes.

### "Pick up where I left off"
`/49-game-dev resume` stamps the access time, then reads the project checkpoint, the latest session log's next-steps section, and the game brief, and summarises in four to six lines what you last did, what's in progress, and what's next.

### "This prototype finally has a real name"
`/49-game-dev rename` gives a game its proper title while keeping its number and creation date, moves it into the right genre folder, cleans up the emptied old folder, and updates the registry.

### "Did I ever install the shared agents?"
`/49-game-dev check` reports each universal agent's state and installs anything missing.

## 7. Step-by-step how-to

Every run begins with a silent status check. If everything is in order you won't see it.

1. **Status check (automatic).** Reports the config, how many games are registered, and each universal agent's state. If all agents are fine, nothing is said.

2. **Universal agents handled, if needed.** Missing or incomplete ones are installed, adding what's absent and skipping what exists. If an agent is **outdated** (its source skill changed since it was copied) you're asked before anything is refreshed — and the old copy is renamed with a timestamp, not deleted.

3. **First-time setup, if this is a new root.** Four questions, then the config is written.

4. **The workflow you asked for runs:**
   - **New game** — give a name, or a pitch and pick from two or three suggested titles. Choose a group if your grouping needs one. The template is cloned, the game registered, and a first session opens in the new folder.
   - **Resume** — pick from the list (most recent is recommended), then get the summary.
   - **Organize** — `move` changes a game's status group, `rename` gives it a real name, `list` gives an overview.

5. **Secrets, only if the game will hold one.** If the game needs a real credential, it hands off to the secrets skill, which asks which vault first and then writes `op://` references — never a plaintext value.

**You're done when:** the script's output confirms the operation and you have a path on disk.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — one subcommand at a time | Always, for this skill | Low. Each subcommand is one reversible operation |
| **One-shot** — chaining several operations in one request | Never, deliberately | Moving a game changes its path, which breaks any open session inside it. Batched moves and renames create locks and stale sessions |

**Recommended here: incremental, without exception.** This skill is file operations, and file operations want to be discrete and verifiable. There is no speed benefit to batching them, and a real cost: Windows holds folder locks, so a rename that follows a move in the same breath tends to fail halfway.

## 9. Best prompting tips

- **Use the subcommand.** `/49-game-dev list` is unambiguous; `/49-game-dev` makes it ask first.
- **Quote names with spaces.** `/49-game-dev move "Lantern Hollow" Paused`.
- **Give a pitch if you have no title.** It will suggest two or three and let you pick, which is better than naming a game badly and renaming it later.
- **Close sessions before moving or renaming.** Windows fails the operation with a lock error while any session, terminal or editor has its working directory inside the game folder.
- **Say so if you want a different root.** It defaults to the configured games root; name another workspace explicitly and it will use that.
- **Don't ask it for advice.** It is a file engine. Engine choices and costs belong to [`/ai-gamedev-workflow`](ai-gamedev-workflow.md).

### Example prompts

**Creating a game from a pitch**
```text
/49-game-dev new

I don't have a title. The pitch: a quiet fishing game on a flooded coastline,
where the water rises a little each in-game day and slowly closes off the spots
you used to fish. Suggest a few short working titles and keep the pitch on file.
```

**Finding out where you left off**
```text
/49-game-dev resume

I don't remember the exact folder name — it was something like Lantern Hollow,
and I last worked on it two or three weeks ago. Show me what's there and
summarise what I was in the middle of.
```

**Giving a prototype its real name**
```text
/49-game-dev rename

The game currently registered as "untitled-survivors" is now called Lantern
Hollow. Keep its number and creation date, and move it into the right genre
folder.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| All file work goes through one script, so results are repeatable | Needs Python 3, so it is not pure-prompt like the other two skills |
| Never deletes anything — "archive" means move | You have to clean up genuinely unwanted games yourself |
| Keeps a registry, so `list` and `resume` actually know what exists | A game created outside the skill is invisible until registered |
| Template clone keeps `upstream`, so template upgrades still reach old games | No `origin`, so you must add your own remote to publish a game |
| Outdated universal agents are backed up with a timestamp, not overwritten | Backup copies accumulate until you clear them |
| Narrowed triggers mean it never fights `/start-game-dev` | You must use the slash command to reach it directly |

## 11. Things to keep in mind

- ⚠️ **Never build a game inside the template folder.** The template is cloned for each game; editing it directly contaminates every future game. Template updates are a deliberate `git pull`, run only when you ask.
- ⚠️ **Copy the whole skill directory.** Without `scripts/studio.py` the skill loads and then fails.
- **Windows folder locks are the most common failure.** A rename or move fails while anything has its working directory inside the game folder — including a session sitting at an unanswered question, which cannot be closed remotely. Answer or close it, then retry.
- **Moving a game changes its path.** Any session open in the old location is pointing at a folder that no longer exists. Open a fresh session at the new path.
- **A game's first session must start in the game folder.** The project's hooks, deny rules and ask-first mode only load when the session's working directory is the folder holding the game's `CLAUDE.md`.
- **Never create a plaintext `.env` in a game folder**, and never let a credential value reach a session log, a learning file or a game brief. References only.
- **It reports what the script printed.** If the script's output doesn't confirm a step, the step didn't happen.

## 12. Related videos

No video documents this skill — it is personal tooling, which is why this site exists. These cover the practices it was built to support.

| Video | Channel | Why it's relevant |
|---|---|---|
| [This Is How I Actually Make Games With AI — My Setup](https://www.youtube.com/watch?v=czsNiALTgWQ) | Stefan 3D AI | How a multi-project AI workspace is actually organised, and why scoped sessions per area of work beat one long conversation |
| [I Spent 12 Days Making a Game With Claude… I Almost Quit](https://www.youtube.com/watch?v=gxeMisB4J9E) | Clydiie | Why version control and headless setup matter before you start. One project here had no version control and had to rely on manual folder copies |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/start-game-dev` | Routes you here. Use it when you're unsure which operation you want | [start-game-dev](start-game-dev.md) |
| `/ai-gamedev-workflow` | The decisions — engine, stack, costs, and answers from the video knowledge base | [ai-gamedev-workflow](ai-gamedev-workflow.md) |
| `1password-secrets` | Handles credentials when a game needs one. This skill hands off to it | [1password-secrets](1password-secrets.md) |
| `universal-session-learner` | Writes the session logs that `resume` reads back | [universal-session-learner](universal-session-learner.md) |
| CCGS template | The 78 project-level skills that land inside every game this skill creates | [ccgs-template](ccgs-template.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
