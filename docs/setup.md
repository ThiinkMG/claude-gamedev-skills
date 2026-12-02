# Quick Setup Guide

> ⚡ **Would you rather have this done for you?** [Paste one prompt](bootstrap.md) and your AI installs everything, tailored to you — with a dry-run option and an uninstaller. This page is the manual route, and the way to verify what the installer did.

**Goal: by the end of this page you will have the skills installed and have run your first workflow.** It takes about ten minutes, and you don't need an engine, an account or an API key to finish it.

Everything here was checked against the official documentation at <https://code.claude.com/docs/en/skills>. Where this guide and the official docs disagree, trust the docs — they move.

---

## What you need first

- [ ] **Claude Code installed and working.** Open a terminal, type `claude`, and check you get a prompt. If not, follow the [official installation guide](https://code.claude.com/docs) first.
- [ ] **A terminal you're comfortable in.** The examples below are PowerShell, because that is what this suite was built on. They work in any shell with minor changes.
- [ ] **About ten minutes.**

You do **not** need: a game engine, a paid subscription, an API key, Python, or Git. Those come later, and only if you want what they unlock.

---

## Step 1 — Understand where skills live

A skill is **a folder with a file called `SKILL.md` inside it**. There is nothing to compile and no installer. You put the folder in the right place, and Claude Code finds it.

There are two places that matter:

| Scope | Path | Loads in |
|---|---|---|
| **Personal** | `~/.claude/skills/<skill-name>/SKILL.md` | All your projects on this machine |
| **Project** | `.claude/skills/<skill-name>/SKILL.md` | Only that repository — commit it to share with a team |

**For this suite you want personal scope**, because you will use these skills across many different game projects.

> **On Windows,** `~` means your user folder. So `~/.claude/skills/` is `C:\Users\<your-name>\.claude\skills\`.

---

## Step 2 — Create the skill folders

Three skills make up the core suite. Create a folder for each:

```powershell
mkdir -p ~/.claude/skills/start-game-dev
```

```powershell
mkdir -p ~/.claude/skills/49-game-dev
```

```powershell
mkdir -p ~/.claude/skills/ai-gamedev-workflow
```

---

## Step 3 — Add the skill files

Put each skill's `SKILL.md` into its matching folder.

A `SKILL.md` has two parts: **frontmatter** between `---` lines, which tells Claude what the skill is and when to use it, and then the **instructions** Claude follows. A minimal one looks like this:

```markdown
---
name: my-skill
description: What this does, and the phrases that should trigger it.
---

# My Skill

Instructions for Claude go here.
```

Two of the three skills are a single `SKILL.md` and nothing else. **`49-game-dev` is different** — it carries a `scripts/` folder containing `studio.py`, which does all its file handling. Copy the **whole skill directory**, not just `SKILL.md`, or the skill will load and then fail when it tries to run its script.

[SCREENSHOT: a file explorer window showing ~/.claude/skills/ with the three skill folders, and 49-game-dev expanded to reveal its scripts/studio.py]

---

## Step 4 — Check Claude Code can see them

Start Claude Code, then run:

```powershell
/skills
```

You should see `start-game-dev`, `49-game-dev` and `ai-gamedev-workflow` in the list.

[SCREENSHOT: the output of /skills with the three game-dev skills visible]

**If one is missing:**

```powershell
/reload-skills
```

**You should not need to restart Claude Code.** It watches skill directories for file changes and picks up new skills within your current session. If a skill still doesn't appear after `/reload-skills`, check that the file is named exactly `SKILL.md` and that its first line is `---`.

---

## Step 5 — Run your first workflow

This is the part that proves it works. Type:

```powershell
/start-game-dev
```

You should get **one question with four options** and nothing else:

| Option | What it does |
|---|---|
| **New game — full setup** | Creates the project folder, then tailors the workflow to it |
| **New game — folder only** | Creates the project folder only |
| **Tailor workflow only** | For a project that already exists |
| **Resume a game** | Picks up an existing project |

[SCREENSHOT: the four-option question as it appears in the terminal]

### The safest first run

**Pick "Tailor workflow only."** It asks you eight questions and writes one file. It creates no project folders, clones no templates and touches nothing else — so if you don't like the result, you delete one file.

The eight questions cover: engine, dimension and art style, genre and core mechanic, scope and target, budget tier, what you need generated, team and providers, and document shape. Every question offers a recommendation, and "not sure" is a valid answer everywhere.

**You're done when** you have a `PROJECT-CONTEXT.md` naming your engine, your locked tool stack, and which guidance applies to your project.

---

## Step 6 — Optional: the universal agents

The core three skills work on their own. The universal agents add capabilities you'll want eventually but don't need today:

| Agent | Adds | Page |
|---|---|---|
| `universal-session-learner` | "Log session" and "where were we" — resumable work | [page](skills/universal-session-learner.md) |
| `threatlens` | Security and risk auditing | [page](skills/threatlens.md) |
| `1password-secrets` | Keeps API keys out of your repo | [page](skills/1password-secrets.md) |
| `ffmpeg-skill` | Video and audio editing — needs FFmpeg 6.1+ and Python 3.10+ | [page](skills/ffmpeg-skill.md) |
| `the-narrator` | Story, dialogue and character work | [page](skills/the-narrator.md) |
| nine `legal-*` skills | Contract review, NDA triage, compliance | [page](skills/legal-suite.md) |
| `anthropic-skills:deep-research` | Multi-source research — **built in, nothing to install** | [page](skills/anthropic-skills-deep-research.md) |

Install them the same way as Step 2 and 3. The deep-research one is already available and needs no folder — see its page for the one naming trap.

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| A skill doesn't appear in `/skills` | Claude hasn't noticed the folder, or the file is misnamed | `/reload-skills`. Confirm the file is exactly `SKILL.md` and begins with `---` |
| `/start-game-dev` creates a folder immediately | You're talking to `/49-game-dev` directly | Check you typed the router's name. The router always asks a question first |
| `/49-game-dev` loads but errors when it runs | You copied only `SKILL.md`, not the `scripts/` folder | Re-copy the whole skill directory |
| A skill triggers when you didn't want it | Its `description` matches what you typed | Use the explicit slash command instead, which always wins |
| "Log session" starts the wrong skill | Trigger wording overlap | `universal-session-learner` owns that phrase. Invoke it explicitly: `/universal-session-learner` |
| Renaming or moving a game fails | Windows holds a lock while any session, terminal or editor sits inside that folder | Close them, then retry |

---

## What to read next

- [**Game Dev Learning Center**](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd) — if you'd rather be walked through it in order than look things up. Its learning path picks up exactly where this guide ends
- [`/start-game-dev`](skills/start-game-dev.md) — the front door, in full
- [Slash Command Glossary](slash-commands.md) — every command on one page
- [Glossary](glossary.md) — if any term above was unfamiliar
- [Augment & Tailor](augment-and-tailor.md) — once the defaults no longer fit you

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-01.*
