# `/ai-gamedev-workflow` — tailor the workflow, and answer from the evidence

> **In one sentence:** It asks you eight questions and turns a general game-development guide into one built for your specific project — and it answers questions from 27 analysed tutorial videos so nothing gets researched twice.

| | |
|---|---|
| **Slash command** | `/ai-gamedev-workflow` |
| **Arguments** | `[intake \| retailor \| ask <question> \| status]` |
| **Lives at** | `~/.claude/skills/ai-gamedev-workflow/SKILL.md` |
| **Scope** | Personal — available in all your projects on this machine |
| **Difficulty** | Beginner for `ask`, Intermediate for `intake` |
| **Needs** | Read access to the knowledge-base folder. No accounts, no API keys |

---

## 1. Overview and how it works

This skill solves two related problems.

**The first is that general advice is useless at the moment of doing.** A guide covering eighteen disciplines across every engine cannot tell you what *you* should do on Tuesday. So this skill runs an eight-question intake and writes a `PROJECT-CONTEXT.md` into your project that records your answers, **locks your tool stack** so agents stop re-proposing alternatives, and — the useful part — explicitly **mutes** the guidance that doesn't apply. Choose Unity and the Unreal-only cloth sections are marked *does not apply to this project*. Say you need no creatures and the creature pipeline goes quiet.

**The second is that the same questions get re-researched endlessly.** Behind the skill sits a cache: one exhaustive report per analysed video, a topic-to-video coverage map, a list of known gaps, and a table of documented conflicts where creators disagree. When you ask "what should I use for cloth?", the skill reads the cached report rather than watching anything again.

There is a hard rule in the skill about this: **never re-analyse a video that already has a report.** Re-watching is slow and expensive and the cached report contains the same content.

## 2. When to use (and when not to)

**Use it when**

- You're starting a project and want the guidance narrowed to your situation.
- You have a specific question — engine, cost, which tool for which job.
- Something changed mid-project (engine swap, scope cut, budget change) and the context needs updating.
- You want to know what the evidence actually says, including where it contradicts itself.

**Don't use it when**

- **You need a project folder created** — that is [`/49-game-dev`](49-game-dev.md). This skill runs after it, or standalone.
- **You're not sure which you need** — use [`/start-game-dev`](start-game-dev.md).
- **You want a second project to inherit the first one's answers.** It won't, by design. See *Things to keep in mind*.

## 3. Triggers and slash commands

| How it starts | Example | Notes |
|---|---|---|
| Slash command | `/ai-gamedev-workflow` | Defaults to `intake` |
| With a mode | `/ai-gamedev-workflow intake`, `retailor`, `ask <question>`, `status` | Goes straight there |
| Spoken phrase | "run the intake", "tailor the workflow", "ai game dev workflow", "which engine should I use", "what should I use for \<characters/cloth/skins/VFX/rigging/animation\>", "how much will this cost", "what does the knowledge base say about X", "retailor this project", "update project context" | Activates automatically |

**The four modes:**

| Mode | What it does |
|---|---|
| `intake` *(default)* | The eight questions, then writes the project context and scaffolds the memory files |
| `retailor` | Updates an existing context in place when something changes — appends to the decision log rather than starting over |
| `ask <question>` | Answers from the cached analyses. No questions asked, no files written |
| `status` | Reports what the current project's context says |

## 4. Setup steps

1. **Create the folder and add `SKILL.md`:**

   ```powershell
   mkdir -p ~/.claude/skills/ai-gamedev-workflow
   ```

   This skill is a single `SKILL.md` — no scripts, no supporting files of its own.

2. **Make sure the knowledge base is reachable.** The skill reads a folder containing the general guide, the video index, the `_analysis/` cache and the templates. If that folder has moved, **the skill asks you for the new path rather than guessing** — tell it where it went.

3. **Confirm it's visible:**

   ```powershell
   /skills
   ```

**Check it worked:** run `/ai-gamedev-workflow ask what engine should I use for a 2D game`. You should get an answer citing the evidence, without being asked eight questions first.

## 5. Inputs the user should prepare beforehand

For `ask`, nothing at all — just the question.

For `intake`, having rough answers ready turns it into two quick exchanges:

- [ ] **Your engine, or "not sure"** — Unity, Unreal, Godot, custom/web, or no preference.
- [ ] **Dimension and art style** — 2D, stylised 3D, realistic 3D, pixel, low-poly.
- [ ] **Your core loop in one sentence** — what the player actually does.
- [ ] **Scope and target** — prototype, game jam, free demo, commercial release, publisher pitch.
- [ ] **A monthly budget you'll actually spend.** ⚠️ Answer honestly; the advice differs substantially between $0, $40–75 and $200+.
- [ ] **What you need generated** — characters, creatures, modular gear, clothing with physics, skins, environments, props, VFX, HUD, audio, animation, or nothing. *This is what drives the muting, so it's the highest-value answer.*
- [ ] **Team size and how many LLM subscriptions you have.**
- [ ] **Preferred document shape** — phased roadmap plus reference, fully phase-ordered, or discipline-first.

"Not sure" is valid everywhere and produces a recommendation.

## 6. Use cases

### "I'm starting a project and don't want to read eighteen discipline guides"
Run `intake`. You get a context naming the four or five sections that apply to you and explicitly muting the rest.

### "What should I use for character clothing?"
`ask` reads the cached analysis and answers with the specific pipeline, the tools, and the known failure modes — including the cheaper alternative where one exists.

### "How much is this actually going to cost?"
`ask` draws on measured numbers from shipped projects rather than list prices: per-character costs, whole-project spend, and the observed trap where a cheap tier halts you within hours.

### "I've switched from Unreal to Unity"
`retailor`. It updates the context in place and appends the change and its reason to the decision log. It does **not** start over — starting over is for a genuinely new project.

### "What does the evidence say about one-shot prompting?"
`ask`. You'll get both sides, because the videos disagree: several creators run multi-hour unattended agents successfully, while a measured case produced 24+ overlapping bugs doing exactly that.

## 7. Step-by-step how-to

**For a question:**

1. Type `/ai-gamedev-workflow ask <your question>`.
2. You get an answer from the cache, with the caveats attached. No files are written.

**For an intake:**

1. Type `/ai-gamedev-workflow intake`.
2. **Answer the eight questions.** They arrive in two batches of four. Every question shows a recommendation, and "other" is always available.
3. **Confirm the derived plan.** Before writing anything, it shows you the active sections, the muted sections and the locked stack. This is your chance to correct a wrong inference.
4. **Files are generated** — `PROJECT-CONTEXT.md` from the template, plus four memory-file scaffolds: `design.md` (how systems work), `ideas.md` (what to try next), `problems.md` (live bugs), `economy.md` (balancing and stats).
5. **The day-one kit is offered** — eight copy-paste prompts covering memory files, git checkpoints, the in-game tuning panel, a primitive prototype, the fun gate, cross-auditing, session handoff and guardrails.

**Where the files land:** into the game's own folder if one exists, otherwise into a per-project folder inside the knowledge base. If it's ambiguous, it asks.

**You're done when:** `PROJECT-CONTEXT.md` exists and names your engine, your locked stack, your active and muted sections and your budget guardrails.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — intake once, then `retailor` as things change | Always, for this skill | Low. The decision log preserves why each choice changed |
| **One-shot** — re-run `intake` whenever something shifts | Only for a genuinely new project | You lose the decision log, and with it the reasoning behind every earlier choice |

**Recommended here: incremental.** `retailor` exists precisely so that an engine swap or a budget cut updates the context in place and records the reason. Re-running the intake throws that history away. The one case for starting fresh is a new project — and there, starting fresh is mandatory, not optional.

## 9. Best prompting tips

- **Put the question straight into the command.** `/ai-gamedev-workflow ask how much does one character cost` beats asking and then being asked what you meant.
- **Answer the budget question with what you'll really spend.** This is the single most load-bearing answer. The recommended stack at $40–75 looks nothing like the one at $0.
- **Be specific about what you need generated.** "Characters and props, no creatures, no cloth" mutes a third of the guide and sharpens everything that remains.
- **Say "not sure" rather than guessing.** Guessing an engine to seem decisive locks in a choice that is expensive to reverse.
- **Ask for the conflicts.** "What does the knowledge base disagree about on X" is a genuinely useful question — the cache tracks contradictions deliberately.
- **Don't ask it to re-watch a video.** If a report exists, that report *is* the content. Asking for a re-analysis spends time and tokens for the same answer.

### Example prompts

**A specific technical question**
```text
/ai-gamedev-workflow ask

I'm on Unity, stylised low-poly, and I need a character with a flowing cape.
What's the actual pipeline, what will it cost per character, and what's most
likely to go wrong?
```

**A full intake with your answers up front**
```text
/ai-gamedev-workflow intake

Answers ready: Godot; stylised low-poly 3D; a short roguelike where you descend
a tower and each floor rearranges itself; scope is a free demo; budget is the
free tier only; I need characters, props and HUD generated but no creatures, no
cloth and no skins; solo with one LLM subscription; phased roadmap plus
reference. Confirm the muting before you write anything.
```

**Updating after a change of direction**
```text
/ai-gamedev-workflow retailor

Two changes: I've moved from Unreal to Unity because the iteration cost wasn't
worth it, and I've cut the scope from commercial release to a free demo. Update
the context in place and record both reasons in the decision log — don't start
the intake again.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Mutes guidance that doesn't apply, which is more useful than adding more | The muting is only as good as your answer to question 6 |
| `ask` answers from cache — fast, and nothing gets re-researched | The cache only knows what the analysed videos covered; real gaps remain |
| Locks your stack, so agents stop re-proposing alternatives | A locked stack can go stale if you don't `retailor` when things change |
| Records contradictions instead of pretending the evidence agrees | You sometimes get "both of these are true, it depends" rather than an answer |
| Projects never inherit each other's answers | Which means a second similar project means answering again |
| Writes nothing during `ask` | — |

## 11. Things to keep in mind

- ⚠️ **Projects deliberately do not share state.** Three rules enforce it: one folder per project, a context authoritative for its own project only, and the intake re-run from question one for every new project. If you say "same as last time", it will ask you to confirm each value explicitly rather than inheriting silently. This is the design, not a limitation — it exists so earlier choices never quietly constrain a new project.
- ⚠️ **Free tiers and commercial rights are not the same thing.** At least one 3D generator's free output carries no commercial rights. Check the licence before shipping anything made on a free plan.
- **The cheap LLM tier is a trap if you work continuously.** The evidence has it halting development within hours on usage limits — while another project shipped seven games on it, because that project was fully procedural with no generated art. Both are true; which applies depends on whether you're generating assets.
- **An agent's cached answer is evidence, not instruction.** The reports describe what creators did, including things that failed.
- **Six topic gaps remain** in the knowledge base: console porting, localisation, multiplayer and netcode, mobile store optimisation, the Steam AI-disclosure survey, and Apple's developer fee. The skill will tell you when your question lands in one.
- **Model and version names in part of the cache are unreliable.** Six of the analysed videos were processed by an engine whose knowledge predated them; it mis-read on-screen version strings. Workflows, prices and telemetry from those videos are sound — specific version numbers are not.
- **If the knowledge-base folder moves, it asks.** It won't guess a path.

## 12. Related videos

The whole cache sits behind this skill, so nearly every analysed video is "related". These three are where the guidance it gives comes from most often.

| Video | Channel | Why it's relevant |
|---|---|---|
| [The Complete AI 3D Workflow for Indie Game Devs (2026)](https://www.youtube.com/watch?v=mmpLXA-xzrQ) | Stefan 3D AI | The landscape map and the documented dead ends — the single best orientation before an intake |
| [Watch This Before You Waste Time and Money on AI Game Development](https://www.youtube.com/watch?v=f3HoVJH6zUA) | Future Tech Pilot | Engine choice, the "gate on fun within 2–3 days" rule, and the in-game tuning panel technique. ⚠️ Presenter had one month of experience; some claims are absolute |
| [Made a Game With a $20 AI Plan and Already Got Sales](https://www.youtube.com/watch?v=iJ83GYk2BIA) | Stefan 3D AI | Real spend and real revenue across shipped games — the source of most of the budget-tier guidance |

For any other topic, ask the skill which analysis covers it.

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/start-game-dev` | Routes you here. Use it when you're unsure which skill you need | [start-game-dev](start-game-dev.md) |
| `/49-game-dev` | Creates and organises the project folder. Runs *before* this skill | [49-game-dev](49-game-dev.md) |
| `anthropic-skills:deep-research` | For questions the cache genuinely doesn't cover — it researches the live web | [deep-research](anthropic-skills-deep-research.md) |
| `the-narrator` | Story, dialogue and character writing, which this skill doesn't cover | [the-narrator](the-narrator.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
