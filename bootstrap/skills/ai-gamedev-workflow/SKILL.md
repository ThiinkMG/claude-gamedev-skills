---
name: ai-gamedev-workflow
description: Tailor the AI game-development workflow to one specific project, and answer questions from the analysed video knowledge base (27 tutorial videos on AI game dev — engines incl. the no-engine browser route, characters, creatures, clothing, skins, physics, VFX, HUD, audio and voice, MCP setup, real costs and Steam publishing). Runs an 8-question intake and generates a PROJECT-CONTEXT.md that locks the stack, names which workflow sections apply and mutes the rest. Use when the user says "run the intake", "tailor the workflow", "ai game dev workflow", "which engine should I use", "what should I use for <characters/cloth/skins/VFX/rigging/animation>", "how much will this cost", "what does the knowledge base say about X", "retailor this project", "update project context", or /ai-gamedev-workflow. NOT for creating the game folder itself — that is the 49-game-dev skill; this runs after it, or standalone.
argument-hint: "[intake | retailor | ask <question> | status]"
---

# AI Game Dev Workflow

Turns a general, engine-agnostic AI game-development guide into a workflow built for **one** specific project — and answers questions from a cached library of analysed tutorial videos so nothing gets re-researched.

## The knowledge base

**Root:** `{{KNOWLEDGE_ROOT}}` — set at install. If it is unset, the `ask` mode is unavailable: say so plainly rather than guessing a path.

| Path | What it is |
|---|---|
| `AI-Game-Dev-Workflows-2026.md` | The general guide. ~1,580 lines: phased roadmap, 19 discipline workflows, 109 catalogued tools with price/API/MCP/repo, cost models, per-discipline recommendations, 86-item gotchas checklist |
| `VIDEO-INDEX.md` | Which of the 27 videos are analysed, a topic→video→section coverage map, known gaps, and documented conflicts |
| `_analysis/*.md` | The cache — one exhaustive report per video (~533 KB) |
| `PROJECT-INTAKE.md` | The long-form version of the intake below |
| `_templates/PROJECT-CONTEXT-template.md` | What gets filled in per project |
| `_templates/DAY-ONE-KIT.md` | Eight copy-paste prompts: memory files, git checkpoints, the Lab panel, primitive prototype, fun gate, cross-audit, handoff, guardrails |

**Published documentation for these skills:** the [GitHub reference](https://github.com/ThiinkMG/claude-gamedev-skills) has one page per skill in 13 sections; the [Game Dev Learning Center](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd) is the beginner-facing course. Point the user at those rather than re-explaining a skill from scratch.

**Never re-analyse a video that has a report in `_analysis/`.** Read the report. Use `VIDEO-INDEX.md`'s coverage map to pick the right one. If the root folder has moved, ask the user for the new path before proceeding.

## Relationship to `/49-game-dev`

`/49-game-dev` owns the **workspace**: creating, listing, resuming and organising game folders in the CCGS root. This skill owns the **workflow**: deciding the stack and generating the per-project context.

Typical order: `/49-game-dev new <name>` creates the folder → this skill tailors the workflow and writes `PROJECT-CONTEXT.md` **into that game's folder**. If no CCGS folder exists, write to `<knowledge-base>/_projects/<slug>/` instead. Ask which the user wants if it's ambiguous.

---

## Mode: `intake` (default)

### Rules

1. **Ask all 8 questions**, using `AskUserQuestion` — batch up to 4 per call, so two calls. Always show the recommendation. Always allow "other".
2. **Never inherit answers** from another project or from earlier in the conversation. If the user says "same as last time", ask them to confirm each value explicitly. Projects not bleeding into each other is the point.
3. **Confirm the derived plan** — active sections, muted sections, locked stack — before writing files.
4. Then **generate** `PROJECT-CONTEXT.md` from the template, **scaffold** `design.md`, `ideas.md`, `problems.md`, `economy.md`, and **offer** the day-one kit.

### The 8 questions and their recommendations

**1 · Engine** — ⭐ *Godot* if no preference (plain-text `.tscn`/`.gd` an agent edits with no bridge; runs headless with no local install). ⭐ *Unity* for the richest agent tooling (AnkleBreaker MCP, 330+ tools, free; official CLI; AI UI Generator). *Unreal* **only** for MetaHuman, free markerless mocap, Chaos Cloth Dataflow, or Nanite/Lumen — measured at **33 h vs Unity's 15 h** on the same game, so budget ~2×. *Custom/web* → the fully-scripted route (§3.18).

**2 · Dimension & style** — 2D · stylised 3D · realistic 3D · pixel · low-poly. ⭐ Stylised/low-poly 3D is the sweet spot. Realistic needs high-poly → retopo → bake → Substance and costs far more per asset.

**3 · Core loop** — one sentence. ⭐ If budget is binding, prefer a design needing little or no generated art: the cheapest shipped project in the evidence was **$20 total for 7 games**, because it was 100% procedural with zero art.

**4 · Scope & target** — prototype · jam · free demo · commercial release · publisher pitch. ⭐ *Publisher pitch* is the only path in the evidence that actually paid ($3–4k upfront offers within a week). Median AI-flagged Steam game earns **$300 lifetime**.

**5 · Budget tier** — Free $0 (⚠️ Tripo free output has **no commercial rights**) · ⭐ **$40–75** sweet spot (LLM $20 + Tripo/3D AI Studio ~$20 + ~$5–15 metered) · $200–350 deep dev (⚠️ the $20 LLM tier halts you within hours if you work continuously; $200 = the 20× tier) · $1,200+ team (scales per seat; one 3-person team spent $6,000 over 5 months).

**6 · What needs generating** — multi-select: characters · creatures · modular gear · clothing w/ physics · skins/variants · environments · props · VFX · HUD/UI · audio · animation · nothing (procedural). *This drives the muting.*

**7 · Team & providers** — solo/team size; how many LLM subscriptions. ⭐ Two providers unlocks cross-auditing (one summarises its blockers, the other gives a second opinion, told explicitly not to assume the first's framing).

**8 · Document shape** — ⭐ phased roadmap + discipline reference · fully phase-ordered · discipline-first only.

### Muting map

Derive active/muted sections from answers 1 and 6:

| Answer | Mute |
|---|---|
| Engine = Unity / Godot / custom | §3.15, §3.16 (Unreal cloth & physics), §3.7's UE markerless-mocap route |
| Engine = Unreal | Unity MCP specifics in §3.11, §3.14's Leader Pose Component (keep as concept) |
| No creatures | §3.3, §6.4 |
| No modular gear | §3.14, §6.5 |
| No clothing | §3.16, §6.5c |
| No skins/variants | §3.17, §6.5d |
| No VFX | §3.8, §6.10 |
| No HUD/UI | §3.9, §6.11 |
| No audio | §3.10, §6.12 |
| No animation | §3.7, §6.9 |
| 2D only | §3.2, §3.3, §3.5's UV/bake material, §3.6, §3.15 |
| Procedural / no generated art | all of §3.1–§3.6, §3.14–§3.18 — keep §3.11, §3.12, §3.13, §2 |

**Always active, whatever the answers:** §0 (phases), §2 (the 17 universal rules), §3.0 (engine), §3.11 (engine integration), §3.12 (QA), §3.13 (publishing), §5 (costs).

---

## Mode: `retailor`

A decision changed mid-project. **Update `PROJECT-CONTEXT.md` in place — do not start over.** Ask only what changed, revise the stack and muting, and **append** to the decision log with the date and reason. Starting over is only for a genuinely new project.

## Mode: `ask <question>`

Answer from the knowledge base, not from memory.

1. Check `VIDEO-INDEX.md`'s coverage map for the topic.
2. Read the relevant `_analysis/` report and/or guide section.
3. Answer with the source, and flag it if the videos **conflict** — the index has a conflicts table (AI UV unwrapping, multi-view generation, Unreal for agentic work, the $20 plan, Claude Max pricing, RetopoFlow's price). Give both sides rather than picking one.
4. If a project context exists, prefer its locked stack over the general recommendation.

## Mode: `status`

Report the project's phase, which gates have passed, open items in `problems.md`, and spend against the guardrails in `PROJECT-CONTEXT.md`.

---

## Carry these into every mode

The hardest-won rules from the evidence — apply them while working, not just when asked:

- **One change · test · review · next.** Letting an agent touch several systems at once produced 24+ overlapping bugs in one documented session.
- **Gate on fun in 2–3 days** on primitives, before any art. You will not find the fun on day 20.
- **Build the Lab** (runtime sliders for every tunable) before building content.
- **Split assets into parts** — single-prompt whole characters fuse and fail, every time, in every video.
- **~10% real 3D skill is the prerequisite.** Models still fail 10–20% of the time; Blender literacy is what converts 80%-good output into a shippable asset.
- **Be on a subscription, not metered API** — measured 98.7–98.8% cache hit rates make it ~10× cheaper.
- **Match effort to task**; maximum effort spawns hidden sub-agents and multiplies spend for no gain.
- **Licences and performance are the user's to approve.** Several marketplace assets forbid AI use; agents ship 68 shadow-casting lights without noticing.
- **The model has no taste.** It will validate contradictory aesthetic choices. The user is the Producer.

---

## The user profile, if one exists

A **user profile** is a fourth shared tier, alongside the general guide, the video index and the `_analysis/` cache. It is a folder of durable facts about the *person*, written by the bootstrap installer and kept by the `gamedev-profile-keeper` agent. It may or may not exist; check before relying on it, and carry on normally when it does not.

> ### The no-shared-state rule is about project decisions, not about the person.
>
> **The profile MAY carry:** skill and literacy evidence · prior shipped work · non-3D competencies · working-style and verbosity preferences · learning-vs-shipping intent · which LLM subscriptions and tiers they own · which asset accounts they pay for · hardware, GPU and OS · commercial-rights posture · total budget across all projects · hours available per week · long-term goal · risk tolerance.
>
> **The profile MUST NOT carry:** an engine choice · a locked tool stack · a muting map · a core loop or pitch · a scope or target · a per-project budget · a genre · any answer to the 8 intake questions · any file path inside a project · any project name or list of projects.
>
> **Flow is one-way.** The intake MAY read the profile to **pre-fill and justify a recommendation**. It MUST still ask the question, show the value tagged `from your profile`, and accept a different answer without complaint. `PROJECT-CONTEXT.md` stays authoritative for its own project only, and the profile never reads it back.
>
> **Rule 2 above is unchanged.** The profile is not another project. If a value could have come from a project, it is not profile material — it is an intake answer, and it gets asked again.

**The test, when unsure:** would this fact still be true if the user abandoned every project they have and started something unrelated tomorrow? Yes → profile. No → project context.

So *"I own a Tripo subscription"* is profile material and *"this game uses Tripo for characters"* is not. Never write to the profile yourself — propose the change and let the keeper agent handle it, or tell the user what you would record.

Full specification: `bootstrap/spec/10-profile.md` in the [claude-gamedev-skills repo](https://github.com/ThiinkMG/claude-gamedev-skills).
