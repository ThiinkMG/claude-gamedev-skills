# Day-One Kit — copy-paste prompts

Run these in order on a brand-new project, after the intake has produced `PROJECT-CONTEXT.md`. Each block is meant to be pasted straight into your coding agent. Replace `{{...}}` with your values first.

---

## Step 1 — Scaffold project memory

```text
Set up project memory for this game. Create these files in the project root and
populate them with what you can infer from PROJECT-CONTEXT.md, leaving clearly
marked TODOs where you need my input:

  design.md    - how each system actually works. One H2 per system.
  ideas.md     - things to try next, newest at the top, each with a one-line why.
  problems.md  - live bugs and roadblocks. Each entry: symptom, suspected cause,
                 what I have already tried, status.
  economy.md   - every tunable value in one table: name, current value, sane
                 range, what it affects.

Rules for you from here on:
- Read PROJECT-CONTEXT.md at the start of every session.
- Update design.md whenever a system changes, in the same change as the code.
- Log every bug in problems.md before you start fixing it, and mark it resolved
  when a test passes - not when you think it is fixed.
- Never invent a tunable value silently. If you add one, add it to economy.md.
```

---

## Step 2 — Version control and checkpoints

```text
Initialise a private git repo for this project if there isn't one.

Add a .gitignore appropriate for {{ENGINE}} - exclude build output, caches,
library/import folders, and anything generated. Do not commit large binaries.

Then commit the current state as "baseline".

From now on: whenever we reach a state where the game runs without errors,
tell me and offer to commit it as a named checkpoint. I want to be able to
roll back to any working build instantly.
```

---

## Step 3 — Build the Lab (do this before any levels)

This is the highest-leverage step in the whole kit. It replaces the ask-AI → rebuild → test loop with a slider you drag while playing.

```text
Before we build any levels or content, add an in-game debug panel - the "Lab".

Requirements:
- Toggle with a single key (F1), hidden by default, excluded from release builds.
- A slider or field for EVERY tunable value in economy.md, live-editable while
  the game is running. Changes apply immediately with no restart.
- Group controls by system with collapsible headers.
- Buttons: Reset (back to defaults), Randomize (within the sane ranges in
  economy.md), Save Preset, Load Preset, and Compare (A/B two presets).
- A readout of current values I can copy as text, so I can paste tuned numbers
  back to you.
- Wire it to read its defaults from economy.md's values, so the file and the
  panel never drift apart.

Do not add content until this works. I need to tune feel before anything else.
```

---

## Step 4 — Prototype the core loop on primitives

```text
Build the simplest playable version of this core loop:

  {{CORE_LOOP}}

Constraints:
- Primitives only. Capsules, cubes, flat colours. No models, no textures,
  no audio, no UI beyond what the loop needs to be legible.
- Everything that affects feel must be exposed in the Lab.
- It must be playable end to end, even if crude.

Work in one change at a time: make the change, run it, show me a screenshot or
tell me how to test, and wait. Do not make a second change until I confirm the
first. If you think something else also needs changing, tell me instead of
doing it.
```

---

## Step 5 — The fun gate

Not a prompt. Your call, and it's the most important decision in the project.

> **Play it yourself for 2–3 days, tuning only via the Lab.**
>
> **Is the core loop fun to you, right now, with no art?**
>
> - **Yes** → proceed to Phase 2 and start the asset pipeline.
> - **No** → pivot the mechanic or scrap the project. You will not find the fun on day 20 or day 90, and no amount of art will supply it.
>
> Record the verdict and the date in `PROJECT-CONTEXT.md` §5.

---

## Step 6 — Cross-audit when stuck

With two or more providers. Use it the moment an agent starts going in circles.

**To the stuck model:**

```text
Stop and write me a blocker brief instead of trying again. Include:
- What I am trying to achieve, in one sentence.
- What you have attempted, and the exact result of each attempt.
- The relevant code or config, trimmed to only what matters.
- Your current hypothesis and why you are not confident in it.
- The specific question you would ask a senior engineer.

Plain prose and code only. Assume the reader has no history with this project.
```

**To the second model:**

```text
Second opinion requested. Another agent is stuck on this and may have anchored
on a wrong assumption. Here is its blocker brief:

[paste]

Do not assume its framing is correct. Tell me:
1. What it is likely getting wrong, including anything it took for granted.
2. The approach you would take instead, and why.
3. The single cheapest test to tell which of you is right.
```

Then take the answer back to the first model as new information — not as an instruction to obey blindly.

---

## Step 7 — Session handoff

Run this when a thread slows down, starts forgetting constraints, or warns about context.

```text
We are migrating to a fresh session. Write HANDOFF.MD containing:
- Current state: what works, what is half-built, what is broken.
- The last 5 decisions and why we made them.
- Exactly what I was about to do next.
- Any constraint you have been given that is not already written in
  PROJECT-CONTEXT.md or design.md - things that only exist in this chat.
- Open questions you need me to answer.

Be concrete. A new agent should be able to continue from this file alone,
without reading our conversation.
```

Then start a clean session with: *"Read PROJECT-CONTEXT.md, design.md, problems.md and HANDOFF.MD, then tell me what you understand the current state to be before doing anything."*

---

## Step 8 — Guardrails to set once

```text
Standing rules for this project:

- Asset licences are mine to approve. If a solution needs a marketplace asset,
  tell me the licence terms and let me decide. Never assume an asset permits
  AI-assisted use - several explicitly forbid it.
- Profile before you claim performance. If you add lights, particles or
  instanced meshes, report the frame cost. Do not add shadow-casting lights in
  bulk.
- Flag cost. If a step will consume significant generation credits or tokens,
  say so and give me the estimate before running it.
- No silent scope additions. If you think the project needs something that is
  not in PROJECT-CONTEXT.md, propose it; do not build it.
```
