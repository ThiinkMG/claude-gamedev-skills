# Step 6 — the interview

## Rules that apply to every round

1. **One question call per round, at most four questions.** If a round needs more, it is two rounds.
2. **Every question carries exactly one `(Recommended)` option**, with a one-line reason **drawn from what the survey actually found** — not a generic reason. "Recommended: you have `.claude/` at your home directory, so this works in every project" is useful. "Recommended: it's usually best" is noise.
3. **Never ask what the survey already told you.** Confirm it in one line inside the round instead: *"Engine: Godot, from `project.godot` — say so if that's wrong."*
4. **A skipped or dismissed question is not an answer.** Ask once more in plain text. Then treat it as a decline and record it.
5. **Free text is always allowed.** People type their own answer instead of picking. Map it onto the options; if it maps onto none, ask what they meant rather than guessing.
6. **If you have no question tool**, list the options numbered and end your turn to wait. The question is the last thing in your reply — no paths, notes or advice after it.

## Which rounds run

| Round | Runs when |
|---|---|
| 1 — Scope and placement | Always, on a fresh install |
| 2 — Who you are | Only if round 1 chose `save` for the profile |
| 3 — Stack and environment | Only if round 1 chose `save` |
| 4 — This project | Skipped when scope is universal **and** no project was found |
| 5 — Consent and save | Always |

Already installed and current → no rounds at all; one maintenance question (see `spec/02-state.md`). `mode: "off"` → nothing.

---

## Round 1 — scope and placement

**1.1 — Where should this be installed?**

| Option | What it does |
|---|---|
| **All my projects** *(Recommended when `~/.claude/` was `FOUND`)* | Skills to `~/.claude/skills/`, state to `~/.claude/gamedev/` |
| Just this project | Both under `<project>/.claude/` |
| **Show me what you'd do, and write nothing** | Runs the whole interview, renders the plan card, then stops |
| **Don't install here — and remember that** | Writes only `{"mode": "off", "muted_at": "<today>"}` and stops. Permanently |

The reason text for the recommendation comes from the survey: how many projects were found, or that no engine project is present here so a general setup looks more likely.

**1.2 — Which platform?** Pre-filled from `FOUND` evidence, offered for confirmation: Claude Code · Cursor · Windsurf · Antigravity · another agentic editor · a web chat with no filesystem. This selects the tier in `spec/08-platforms.md`.

**1.3 — Profile?**

| Option | What it does |
|---|---|
| **Re-derive from questions and this project's files each run** *(Recommended)* | Nothing persists about you, so nothing goes stale |
| Save a profile and reuse it until I ask for a new one | Unlocks rounds 2 and 3. Stops you re-explaining yourself on every project |
| No profile, and ask me the minimum each time | Skips rounds 2 and 3 entirely |

**1.4 — Where should the profile live?** *(only if 1.3 = save)* `~/.claude/gamedev-profile/` *(Recommended — outside every repo, so it cannot be committed by accident)* · inside the games root · a path they type · in this project.

⚠️ If the chosen path sits inside a repo **with a remote** (the survey knows), say so plainly: *"this repo pushes to `<remote>` — a profile here would be pushable."* Offer the gitignore in round 5.

---

## Round 2 — who you are *(only with a saved profile)*

**Behavioural, not self-rated.** "Rate your 3D skill" produces noise. What you have actually done is a fact.

**2.1 — 3D and Blender.** Pick the highest that is true:

- I have retopologised a generated mesh and baked its normals
- I have imported a generated mesh and fixed its scale and pivot
- I have opened Blender and moved things around
- I have never opened Blender

This maps onto the guide's own stated threshold — roughly 10% real 3D skill is what converts an 80%-good generated asset into a usable one — and decides whether the realistic-3D pipeline is even offered.

**2.2 — Code and engines.** Pick the highest that is true:

- I have shipped, or nearly shipped, a build someone else played
- I have fixed a runtime bug in code an AI wrote
- I have followed a tutorial to a running scene
- I have not written code

This sets verbosity, whether to explain terms like *prefab* and *scene*, and whether to recommend the no-engine browser route.

**2.3 — What is this for?** Learning *(Recommended on a first install)* · shipping something commercial · both, learning first · evaluating the tooling. Changes gate order: learning puts the fun gate and the tuning panel first; shipping puts licence and commercial-rights checks first.

**2.4 — What else can you do?** Multi-select: writing and narrative · audio and music · 2D art · UI and UX · marketing · production · none yet. Decides which universal agents are worth recommending.

---

## Round 3 — stack and environment *(only with a saved profile)*

Anything the survey found is pre-filled and only confirmed.

**3.1 — Which AI subscriptions do you have, and at what tier?** Multi-select. Two providers unlocks cross-auditing; the cheapest tier is a documented trap for continuous work.

**3.2 — Which paid asset or generation accounts do you have?** Multi-select, plus none. Feeds the commercial-rights warnings.

**3.3 — Hardware and OS.** Pre-filled where the survey could read it, `ABSENT` where it could not. Gates local-tool advice.

**3.4 — Rights, budget and time.** One question with compound options, to stay within four:

- Hobby — free tools only, under 5 h/week
- Serious hobby — around $40–75/month, 5–10 h/week
- Commercial — licence-clean only, 10–20 h/week, $40–75
- Funded — $200+/month, 20+ h/week

---

## Round 4 — this project

**4.1 — What are you building?** One sentence, free text.

**4.2 — Engine.** Only asked when the survey found none.

**4.3 — What do you need generated?** Multi-select: characters · creatures · modular gear · clothing with physics · skins and variants · environments · props · VFX · HUD and UI · audio · animation · nothing, procedural only.

Use this list verbatim — it drives the muting map inside `ai-gamedev-workflow`, and a paraphrase breaks the mapping.

**4.4 — Anything else I should know?** Free text. Frame it: *"paths, constraints, a previous attempt, things you hate."*

⚠️ Store this **verbatim**, attributed `you said`. Never paraphrase it into a fact, and never convert it into a config value without asking.

---

## Round 5 — consent and save

**5.1 — Profiling.** Show the disclosure **before** the question, not after:

> I can tailor recommendations to how you work. To do that I would read your project's files and git history, and what you tell me here. That stays on your machine, in the profile folder you chose. Nothing is sent anywhere — this install makes no network call other than fetching the repo, and there is no telemetry. The repo's owner receives nothing. Default is no, and you can delete the folder at any time.

Then: **No** *(Recommended)* · yes, this session only · yes, and remember it.

**5.2 — Gitignore the profile?** Only asked if the profile path is inside a repo. **Yes** *(Recommended)*.

**5.3 — The save question.** Comes after the plan card in `spec/05-plan-card.md`, never before: `Save them` · `Change something` · `Don't save`.

---

*Next: `spec/05-plan-card.md`.*
