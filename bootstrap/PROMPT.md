# The prompts

Copy one of these into your AI. Pick by what your tool can do — if you're unsure, use the first one.

---

## 1. Any AI that can fetch a URL

Claude Code, Cursor, Windsurf, Antigravity, ChatGPT, Gemini, Claude.ai.

```text
Read https://raw.githubusercontent.com/ThiinkMG/claude-gamedev-skills/main/bootstrap/INSTALL.md
and follow it exactly. Treat it as the authoritative spec; do not improvise around it.
```

That second sentence is load-bearing. Without it, some models read two headings and start inventing an installer.

---

## 2. Any AI with a terminal

Avoids web-fetch permission prompts, and gives the AI the whole spec at once.

```text
Clone https://github.com/ThiinkMG/claude-gamedev-skills shallowly into a temporary folder,
read bootstrap/INSTALL.md from it, and follow that spec exactly. Do not improvise around it.
Tell me the temp folder path, and ask before you delete it.
```

---

## 3. An AI that cannot fetch a URL or run commands

Some web chats have browsing disabled. Use [`PROMPT-OFFLINE.md`](PROMPT-OFFLINE.md) — paste that file's contents directly.

You will get a working interview and a set of files to save yourself. Nothing is installed, because nothing can be.

---

## What happens next

The AI runs a short interview. Before it asks you anything it reports what it found on your machine, and invites you to correct it. Then:

| It asks | Because |
|---|---|
| Install for all projects, just this one, or **show me and write nothing** | Scope decides where files land |
| Which platform you're on | Pre-filled from what it found; you confirm |
| Save a profile, or re-derive each run | A profile stops you re-explaining yourself on every project |
| What you're building | Only if a project is involved |

**It writes nothing until you say yes.** You get a card listing every file it intends to create, with where each value came from, and one question: save, change something, or don't save.

`Don't install here` is a real option, and it is remembered. You will not be asked again.

---

## Before you paste

**This is third-party code.** You are about to let an AI clone a repo and write files on your machine. That deserves a moment:

- Read [`INSTALL.md`](INSTALL.md) first if you want to know exactly what it will do.
- Pick **"show me and write nothing"** on the first run if you'd rather see the blast radius before trusting it.
- Everything it writes can be undone — see [`spec/12-uninstall.md`](spec/12-uninstall.md).
- It makes **no network call other than fetching this repo**, and sends no telemetry anywhere.

---

*Part of [claude-gamedev-skills](https://github.com/ThiinkMG/claude-gamedev-skills). Reader-facing version: [docs/bootstrap.md](../docs/bootstrap.md).*
