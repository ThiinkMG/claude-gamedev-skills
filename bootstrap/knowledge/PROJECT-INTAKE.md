# Project Intake — the self-tailoring entry point

**This is the tool that turns the general guide into a workflow built for one specific project.**

> ⚡ **Just type `/start-game-dev`.** It asks one question and runs the right thing automatically — no need to remember the order.
>
> Behind it:
> - **`/49-game-dev`** — the workspace: create, list, resume, organise game folders.
> - **`/ai-gamedev-workflow`** — this intake, plus `retailor`, `ask <question>` and `status`. Also triggers on "which engine should I use" or "what should I use for cloth".
>
> Manual order if you prefer: `/49-game-dev new <name>` → `/ai-gamedev-workflow intake`.

The master guide ([`AI-Game-Dev-Workflows-2026.md`](AI-Game-Dev-Workflows-2026.md)) is deliberately **general and engine-agnostic**. It never changes per project. This file is the mechanism that takes it and produces something tailored.

---

## How it works

```
                 AI-Game-Dev-Workflows-2026.md      (general default — never edited per project)
                 VIDEO-INDEX.md + _analysis/        (the evidence cache)
                               │
                               ▼
                  PROJECT-INTAKE.md  ◄── you are here
                   (asks 8 questions)
                               │
                               ▼
        _projects/<project-name>/PROJECT-CONTEXT.md  (generated, tailored, authoritative for THIS project)
        _projects/<project-name>/design.md · ideas.md · problems.md · economy.md
```

**Three rules that keep projects from bleeding into each other:**

1. **One folder per project** under `_projects/`. Nothing is shared except the general guide and the evidence cache.
2. **`PROJECT-CONTEXT.md` is authoritative for its own project only.** An agent working on project A must never read project B's context.
3. **Re-run the intake from scratch for every new project.** Do not copy a previous answer set forward — that is exactly the "feeling cornered" this is designed to avoid.

---

## For the agent: how to run an intake

When the user says *"new project"*, *"start a project"*, *"run the intake"*, or points you at this file:

1. **Ask the 8 questions below**, in order, as a batch where the tool allows it. Always present the recommendation, and always allow "other" or "not sure".
2. **Never assume an answer** from a previous project or from an earlier conversation. If the user says "same as last time", ask them to confirm each value rather than inheriting silently.
3. **Generate `_projects/<slug>/PROJECT-CONTEXT.md`** from [`_templates/PROJECT-CONTEXT-template.md`](_templates/PROJECT-CONTEXT-template.md), filling in every answer plus the derived sections (active/muted guide sections, phase order, budget tier, stack).
4. **Scaffold the memory files** — `design.md`, `ideas.md`, `problems.md`, `economy.md` — and run the day-one kit in [`_templates/DAY-ONE-KIT.md`](_templates/DAY-ONE-KIT.md).
5. **Re-read `PROJECT-CONTEXT.md` at the start of every later session** on that project, and **update it in place** whenever a decision changes. It is a living file, not a one-time output.

---

## The 8 intake questions

### 1. Engine

| Option | Recommend when |
|---|---|
| **Godot** ⭐ *default for beginners* | No engine preference yet; 2D or stylised 3D; you want an agent editing plain-text `.tscn`/`.gd` with no bridge, headless, no local install |
| **Unity** ⭐ *default overall* | You want the richest agent tooling — AnkleBreaker MCP (330+ tools, free), official CLI, AI UI Generator. Most-used engine across the evidence |
| **Unreal** | You specifically need MetaHuman, free markerless mocap, Chaos Cloth Dataflow, or Nanite/Lumen. Budget **~2× the agent hours** (measured: 33 h vs Unity's 15 h on the same game) |
| **Custom / web / other** | You're comfortable with the fully-scripted approach (§3.18) |

### 2. Dimension and art style
2D · stylised 3D · realistic 3D · pixel/sprite · low-poly.
⭐ **Stylised or low-poly 3D** is the sweet spot — described as "heaven" for AI asset generation. Realistic 3D needs the high-poly → retopo → bake → Substance path and costs far more per asset.

### 3. Genre and core mechanic
One sentence on the core loop.
⭐ If budget is the binding constraint, **pick a design that needs little or no generated art** — the cheapest shipped project in the evidence cost **$20 total and produced 7 games** because it was 100% procedural with zero art assets.

### 4. Scope and target
Prototype to validate · game jam entry · free demo · commercial release · publisher pitch.
⭐ **Prototype-to-publisher** is the one path in the evidence that actually paid — $3,000–4,000 upfront offers within a week. The median AI-flagged Steam game earns **$300 lifetime**.

### 5. Budget tier

| Tier | Monthly | What it buys |
|---|---|---|
| Free | $0 | Fully free pipeline (§6.1 route, Hunyuan + Blender + AccuRIG). ⚠️ Tripo's free output has **no commercial rights** |
| ⭐ **Sweet spot** | **$40–75** | LLM $20 + Tripo/3D AI Studio ~$20 + ~$5–15 metered textures. What the evidence shows succeeding |
| Deep development | **$200–350** | Max-tier LLM ($200 = 20× tier) + pro asset tools. ⚠️ The **$20 LLM tier is a trap if you work continuously** — 5-hour limits halt you |
| Team | $1,200+ | Scales linearly per seat; one 3-person team spent $6,000 over 5 months |

### 6. What you need generated
Characters · creatures · modular/swappable gear · clothing with physics · skins/variants · environments · props · VFX · HUD/UI · audio · animation · nothing (procedural only).
*This is what selects which guide sections are active and which get muted.*

### 7. Team and providers
Solo or team size · how many LLM subscriptions.
⭐ **Two providers enables cross-auditing** (universal rule 14) — one summarises its blockers, the other gives a second opinion. Worth the second subscription if you're working seriously.

### 8. Document shape
⭐ **Phased roadmap + discipline reference** *(recommended)* · fully phase-ordered · discipline-first only.
See the comparison in the master guide's §0. The tailored context can present either.

---

## What tailoring actually does

Given the answers, `PROJECT-CONTEXT.md` records:

- **Active sections** — the guide sections that apply, in the chosen order.
- **Muted sections** — explicitly listed as *do not apply to this project*, so neither you nor an agent wastes time on them. Choosing Unity mutes §3.15/§3.16 (Unreal cloth); choosing "no creatures" mutes §3.3 and §6.4.
- **The locked stack** — exact tools and tiers chosen, so an agent stops re-proposing alternatives.
- **Budget guardrails** — the per-asset and per-month ceilings you set.
- **Phase gates** — including the 2–3 day fun gate, with a date.
- **Decision log** — appended as choices change, so the reasoning survives.

### Re-tailoring mid-project

If something changes — engine swap, scope cut, budget change — **update `PROJECT-CONTEXT.md`, don't start over.** Append to the decision log with the date and reason. Starting over is only for a genuinely new project.

---

## Starting a second project

Create a new folder under `_projects/`, run this intake again from question 1, and generate a fresh context. **Do not read or copy the first project's context.** The only things shared are the general guide and the evidence cache — both of which are project-neutral by design.
