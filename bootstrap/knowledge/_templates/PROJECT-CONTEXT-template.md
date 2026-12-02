<!-- Relative links below are written for this file's DESTINATION
     (_projects/<slug>/PROJECT-CONTEXT.md), not for this template's own
     location, so ../../ is correct there and broken here. A link checker
     flagging them is reading the template rather than the output. -->

# PROJECT CONTEXT — {{PROJECT_NAME}}

> **Authoritative for this project only.** An agent working here must read this file at the start of every session and must **not** read any other project's context. Update this file in place when decisions change; append to the decision log rather than rewriting history.
>
> General reference: [`../../AI-Game-Dev-Workflows-2026.md`](../../AI-Game-Dev-Workflows-2026.md) · Evidence cache: [`../../VIDEO-INDEX.md`](../../VIDEO-INDEX.md)

- **Created:** {{DATE}}
- **Last updated:** {{DATE}}
- **Status:** Phase {{PHASE}} — {{PHASE_NAME}}

---

## 1. The locked stack

Decided. An agent should **not** re-propose alternatives to these unless asked.

| Slot | Choice | Notes |
|---|---|---|
| Engine | **{{ENGINE}}** | {{ENGINE_RATIONALE}} |
| Dimension / style | {{STYLE}} | |
| LLM / agent | {{LLM_PRIMARY}} ({{LLM_TIER}}) | {{LLM_SECONDARY_LINE}} |
| Engine bridge | {{MCP}} | |
| 3D generation | {{GEN3D}} | |
| Texturing | {{TEXTURING}} | |
| Rigging | {{RIGGING}} | |
| Animation | {{ANIMATION}} | |
| Audio | {{AUDIO}} | |
| Version control | {{VCS}} | |

**Budget guardrails:** {{BUDGET_MONTHLY}}/month · ceiling {{BUDGET_PER_ASSET}} per asset · hard stop {{BUDGET_TOTAL}}

---

## 2. The project

**Core loop (one sentence):** {{CORE_LOOP}}

**Genre:** {{GENRE}} · **Scope:** {{SCOPE}} · **Target:** {{TARGET}}

**Needs generated:** {{ASSET_NEEDS}}

**Explicitly out of scope:** {{OUT_OF_SCOPE}}

---

## 3. Active guide sections

Work through these, in this order. Everything else in the master guide is muted for this project.

{{ACTIVE_SECTIONS}}

## 4. Muted sections — do not apply here

Listed so neither you nor an agent spends time on them.

{{MUTED_SECTIONS}}

---

## 5. Phase gates

| Phase | Gate | Status | Date |
|---|---|---|---|
| 0 — Setup | Memory files, repo, Lab panel scaffolded | {{P0}} | {{P0_DATE}} |
| 1 — Prototype | **Core loop is fun to me** (hard 2–3 day gate) | {{P1}} | {{P1_DATE}} |
| 2 — Assets | Art pipeline running at target quality and cost | {{P2}} | {{P2_DATE}} |
| 3 — Ship | Build, store page, disclosure, pricing | {{P3}} | {{P3_DATE}} |

> ⚠️ **The Phase 1 gate is a real stop.** If the core loop is not fun within 2–3 days, pivot or scrap. You will not discover the fun on day 20 or day 90. Do not begin Phase 2 before this gate passes — polishing a game that isn't fun is the single most expensive mistake in the evidence.

---

## 6. Working agreements for this project

- **One change · test · review · next.** No secondary modifications until the first is verified by a run and a screenshot.
- **Only one agent edits code at a time.** Ideation threads are unlimited; exactly one has write access.
- **Screenshot every visual problem** and annotate it. Text alone loses spatial context.
- **Effort level:** start medium/high, drop to light for simple tasks, reserve maximum for when stuck and auditing.
- **Run the engine headless** where possible; agent drops build/test jobs into a watched directory.
- **I am the Producer.** The model has no taste and will validate contradictory choices. Creative direction is mine.
- {{CROSS_AUDIT_LINE}}
- **Hand off before context compacts:** generate `HANDOFF.MD`, start a clean session from it.

---

## 7. Memory files

| File | Holds |
|---|---|
| `design.md` | How systems actually work |
| `ideas.md` | What to try next |
| `problems.md` | Live bugs and roadblocks |
| `economy.md` | Balancing, stats, tuning values |
| `HANDOFF.MD` | Written on demand when migrating sessions |

---

## 8. Decision log

Append only. Date every entry and give the reason — the reasoning is what's worth keeping.

| Date | Decision | Reason |
|---|---|---|
| {{DATE}} | Intake completed; stack locked as above | Initial project setup |

---

## 9. Spend log

| Date | Item | Cost | Running total |
|---|---|---|---|
| | | | |
