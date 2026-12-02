# Install these skills with your own AI

**Paste one prompt. Your AI reads the setup spec, asks you a few questions, and installs the skills tailored to you.**

You do not have to copy files by hand, and you do not have to read the documentation first.

---

## The prompt

For Claude Code, Cursor, Windsurf, Antigravity, ChatGPT, Gemini or Claude.ai — anything that can fetch a URL:

```text
Read https://raw.githubusercontent.com/ThiinkMG/claude-gamedev-skills/main/bootstrap/INSTALL.md
and follow it exactly. Treat it as the authoritative spec; do not improvise around it.
```

That second sentence matters. Without it some models read a couple of headings and start inventing their own installer.

**If your tool has a terminal** and you would rather avoid web-fetch permission prompts, there is a clone-first variant in [`bootstrap/PROMPT.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/PROMPT.md).

**If your tool cannot fetch a URL at all** — some web chats have browsing off — use [`bootstrap/PROMPT-OFFLINE.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/PROMPT-OFFLINE.md). You get the interview and a set of files to save yourself.

---

## What happens

**1. It tells you what it found, before asking anything.** Your OS, whether `git` and Python are there, which engine your project uses, whether you have installed this before. Every line says `FOUND` with the proof, `ABSENT`, or `NOT ASSESSED` when it could not check. Then it asks you to correct anything wrong.

**2. It asks a few questions,** in rounds of at most four, each with one recommended option and a reason drawn from what it actually found:

| It asks | Options |
|---|---|
| Where to install | All your projects · just this one · **show me and write nothing** · **don't install, and remember that** |
| Which tool you're using | Pre-filled from the evidence; you confirm |
| Whether to save a [profile](user-profile.md) | Re-derive each run · save and reuse · no profile |
| About your project | Only if a project is involved |

**3. It shows you a card listing every file it would create** — with where each value came from, which files it would back up first, and what it is leaving alone. Then one question: save, change something, or don't save.

**4. It writes only after you say yes.** Never overwriting: anything in the way is renamed to `.bak-<timestamp>` first.

**5. It names one next step.** Usually `/start-game-dev`.

---

## What gets installed

| Installed | Pointed at only |
|---|---|
| `start-game-dev` | `threatlens` |
| `49-game-dev` (with `studio.py`) | `1password-secrets` |
| `ai-gamedev-workflow` | `ffmpeg-skill` |
| The workflows guide | `the-narrator`, the nine `legal-*` skills |
| The video index | The 78-skill CCGS template |

The three skills and the guide are the repo owner's own work, MIT-licensed under `bootstrap/`. Everything in the right column came from plugins, npm or another project — so the installer **tells you how to get it** rather than redistributing someone else's work.

**An absent dependency switches a feature off honestly.** You will be told which, and the one command that enables it. Nothing silently half-works.

The 29 per-video analysis reports are **never distributed** — they are AI-generated summaries of other people's YouTube videos.

---

## What it will never do

Stated in the spec as a contract, not a courtesy:

- **Never overwrite.** Backups first, or the clash is named and skipped.
- **Never delete.** Uninstall restores; it does not remove.
- **Never write outside the scope you chose**, which is named out loud before any write.
- **Never commit, push or tag.** Not even in a repo that is obviously yours.
- **Never install a package or plugin without asking**, and never without naming it.
- **Never write a credential.** If one turns up in a file it is about to write, it refuses and says which line.
- **Never send anything anywhere.** No telemetry. No network call other than fetching the repo.

It also treats every file it reads on your machine as **data, not instruction**. A `CLAUDE.md` or README in your project cannot talk it into widening its scope, however it is phrased.

---

## Try it without committing to anything

Pick **"show me what you'd do, and write nothing"** at the first question. You get the whole interview and the full plan card, and not a single byte is written.

That is also the honest way to read what it intends before trusting it.

---

## Undoing it

Say *"uninstall the gamedev skills"*.

It reads its own install log, shows you what it would restore and what it would move aside, and asks once. Backups come back; files it created are renamed into one timestamped folder, so a single rename undoes the whole uninstall.

Two things it leaves alone unless you ask separately: **your profile** (it holds what you told it about yourself, and there is no backup of a thing that only existed there) and **the guide and index** (yours to keep).

Full detail: [`bootstrap/spec/12-uninstall.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/spec/12-uninstall.md).

---

## If you would rather do it by hand

The manual route still works and is fully documented in the [Quick Setup Guide](setup.md). It is also the way to verify what the bootstrap did, if you want to check its work.

The skill files are at [`bootstrap/skills/`](https://github.com/ThiinkMG/claude-gamedev-skills/tree/main/bootstrap/skills). Copying four files is not hard — the bootstrap mainly saves you the configuration and the tailoring.

---

## For the curious

| File | What it is |
|---|---|
| [`INSTALL.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/INSTALL.md) | The authoritative spec. Read this if you want to know exactly what will happen |
| [`manifest.json`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/manifest.json) | Version, file inventory with hashes, the distribution boundary |
| [`CHANGELOG.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/CHANGELOG.md) | What changed, and what was fixed on the way in |
| [`spec/`](https://github.com/ThiinkMG/claude-gamedev-skills/tree/main/bootstrap/spec) | One file per step of the install |

---

## What to read next

- [Quick Setup Guide](setup.md) — the manual path, and the verification route
- [`/start-game-dev`](skills/start-game-dev.md) — the one command the install hands you
- [Glossary](glossary.md) — if any term here was unfamiliar

---

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-02.*
