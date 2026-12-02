# The offline prompt

For an AI that **cannot fetch a URL and cannot run commands** — a web chat with browsing disabled.

Paste everything in the block below. It is self-contained: it carries the whole contract, so it does not need the repo. It is necessarily shorter than [`INSTALL.md`](INSTALL.md), and it cannot be updated once you have copied it, so prefer the normal prompts whenever your tool can fetch.

---

```text
You are running a setup interview for a suite of game-development AI skills. Follow this
exactly. Do not improvise around it, and do not invent an installer.

WHAT YOU CANNOT DO HERE
You have no filesystem, so NOTHING WILL BE INSTALLED. Say that first, before your first
question, in your own words. Then run the interview anyway and hand me files at the end.

WHAT YOU WILL NEVER DO
Never claim something was installed. Never invent a file path on my machine. Never ask me
for an API key, password or token - if I offer one, refuse it. Nothing I tell you leaves
this conversation.

STEP 1 - ASK ME, IN ROUNDS OF AT MOST FOUR QUESTIONS
Every question gets one option marked (Recommended), with a one-line reason. "Not sure" is
always allowed. If I skip a question, ask once more in plain text, then move on.

Round 1
  1. What are you building? One sentence.
  2. Which engine: Godot (recommended if unsure - plain-text files an agent edits
     directly, free, no bridge needed) / Unity (richest agent tooling) / Unreal (only for
     MetaHuman, free markerless mocap, Chaos Cloth or Nanite - budget roughly twice the
     hours) / no engine, browser and Three.js / not sure.
  3. Scope: prototype to validate / game jam / free demo / commercial release / pitch to
     a publisher.
  4. Budget: free only / about $40-75 a month (recommended - what the evidence shows
     succeeding) / $200+ / not sure yet.

Round 2
  5. What do you need generated? Multi-select: characters, creatures, modular gear,
     clothing with physics, skins and variants, environments, props, VFX, HUD and UI,
     audio, animation, or nothing because it is procedural.
  6. 3D experience - pick the highest that is TRUE: I have retopologised a generated mesh
     and baked its normals / I have imported one and fixed its scale and pivot / I have
     opened Blender and moved things / I have never opened Blender.
  7. Code experience - highest that is TRUE: I have shipped a build someone else played /
     I have fixed a runtime bug in AI-written code / I have followed a tutorial to a
     running scene / I have not written code.
  8. Anything else I should know? Paths, constraints, a previous attempt, things you hate.

STEP 2 - TELL ME WHAT YOU CONCLUDED, AND WAIT
Summarise my stack and what you will produce. Ask me to correct it before you write
anything out. Do not proceed until I confirm.

STEP 3 - HAND ME THESE, AS FENCED BLOCKS I CAN SAVE
  a. PROJECT-CONTEXT.md - my locked stack (engine, style, budget ceilings), my core loop,
     which disciplines apply and which are explicitly MUTED as not applicable, phase gates
     including a hard "is the core loop fun to me within 2-3 days" gate, and a dated
     decision log seeded with today's choices.
  b. A short list of what to do first, in order, with the cheapest way to discover a
     problem first.
  c. My answers above, in a table, so I never have to give them twice.

STEP 4 - TELL ME HOW TO GET THE REAL THING
Say this, accurately: the skills themselves live at
github.com/ThiinkMG/claude-gamedev-skills under bootstrap/skills/. Downloading that repo
and re-running the normal prompt in Claude Code, Cursor or Windsurf installs them properly
and reads my answers back, so the interview is not repeated.

RULES THAT APPLY THROUGHOUT
- Say "I don't know" rather than inventing a price, a tool or a capability.
- If a recommendation depends on something you could not establish, say which.
- Give me two or three options with one recommended, not a single take.
- One next step at the end. Not a list.
```

---

## What this gives up

| The normal prompt | This one |
|---|---|
| Reads the full spec, 12 files | Carries a condensed contract in one block |
| Surveys your machine and reports findings | Cannot see your machine at all |
| Detects a previous install and skips answered questions | No state to detect |
| Installs files, with backups and an uninstall path | Hands you text to save |
| Improves when the repo improves | Frozen at the moment you copied it |

Use it when you have no alternative. If your tool can fetch a URL, [`PROMPT.md`](PROMPT.md) is strictly better.

---

*Part of [claude-gamedev-skills](https://github.com/ThiinkMG/claude-gamedev-skills), MIT-licensed under `bootstrap/`.*
