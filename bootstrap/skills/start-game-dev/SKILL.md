---
name: start-game-dev
description: The single front door for game development. Asks one question, then automatically runs the right skill(s) in the right order and hands off — /49-game-dev for workspace setup, resuming and organising games, /ai-gamedev-workflow for tailoring the AI workflow and answering questions from the analysed video knowledge base. Use when the user says "start game dev", "game dev", "new game", "create a game", "make a game", "I want to make a game", "start a game project", "start a new game project", "begin a game", "set up a game", "set up game studio", "game studio setup", "resume a game", "resume my game", "continue <game>", "where did I leave off on <game>", "list my games", "move/archive/pause a game", "check universal agents", "which workflow do I need", or /start-game-dev. This is a router — it does not do the work itself. NOT for session logging ("log session", "where were we", "save and close") or security audits ("run security check"), which have their own skills.
argument-hint: "[name of the game, optional]"
---

# Start Game Dev

A router. Ask one question, dispatch to the real skills, then let them drive.

## What you do

### 1. Ask

Use `AskUserQuestion`, one question, with these options. If the user already named a game in their message or args, use that name and don't ask for it again.

| Option | Label | Description to show |
|---|---|---|
| A ⭐ | **New game — full setup** | Create the project folder, then tailor the AI workflow to it. The complete path. |
| B | **New game — folder only** | Just create and organise the project folder. Tailor the workflow later. |
| C | **Tailor workflow only** | The project already exists — pick the engine and stack, and generate its workflow context. |
| D | **Resume a game** | Pick up where you left off on an existing project. |

If they instead want a one-off answer ("what should I use for cloth?", "how much will this cost?"), skip the question entirely and go straight to `ai-gamedev-workflow` with `ask <their question>`.

### 2. Dispatch

Call the `Skill` tool. Nothing else.

| Choice | Do this |
|---|---|
| **A** | `Skill(skill: "49-game-dev", args: "new <name>")` — wait for it to finish — then `Skill(skill: "ai-gamedev-workflow", args: "intake")` |
| **B** | `Skill(skill: "49-game-dev", args: "new <name>")` |
| **C** | `Skill(skill: "ai-gamedev-workflow", args: "intake")` |
| **D** | `Skill(skill: "49-game-dev", args: "resume <name>")` — or `resume` with no name to let it list |

For **A**, say in one line that you're doing setup first and tailoring second, so the two-step isn't a surprise. Then run both without stopping for further confirmation.

### 3. Get out of the way

Once a skill is invoked, **it owns the task.** Follow its instructions. Do not re-ask its questions, re-implement its logic, or second-guess its output. Your job ends at the handoff.

## Rules

- **Never do the work yourself.** If a chosen path needs something neither skill covers, say so plainly rather than improvising a substitute.
- **One question maximum.** This skill exists to remove friction, not add a wizard.
- **If a skill is missing**, tell the user which one and where it should live (`~/.claude/skills/<name>/SKILL.md`), then offer to continue with whatever is available.
- **Don't carry state between projects.** If the user starts a second project, the intake runs fresh — that is deliberate.

## The two skills behind this

- **`49-game-dev`** — owns the workspace: creating, listing, resuming, organising game folders in the Game Studios root, plus the universal agents.
- **`ai-gamedev-workflow`** — owns the workflow: the 8-question intake, per-project `PROJECT-CONTEXT.md`, and questions answered from the cached analyses of 27 AI game-dev videos (engines, characters, creatures, clothing, skins, physics, VFX, HUD, audio and voice, MCP, real costs, Steam publishing).
