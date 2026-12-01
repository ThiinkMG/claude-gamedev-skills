# `anthropic-skills:deep-research` — the research universal

> **In one sentence:** It researches a topic across many sources and writes the result up as a report — and unlike every other skill on this site, it is **built in**, so there is nothing to install.

| | |
|---|---|
| **Slash command** | `/anthropic-skills:deep-research` |
| **Arguments** | None — give it the question |
| **Lives at** | **Nowhere on disk.** It is built in |
| **Scope** | Built in — available wherever Claude Code runs |
| **Difficulty** | Beginner |
| **Needs** | A tool for spawning subagents. Without one, research the question directly instead |

---

## ⚠️ The naming trap — read this before anything else

**The skill's name is `anthropic-skills:deep-research`, with the `anthropic-skills:` prefix.**

In this suite's universal-agent manifest the entry is keyed `deep-research`. **That key is not the invocable name.** Typing `deep-research` on its own will not resolve. You need the full name, prefix included.

This is the single most likely thing to go wrong with this skill, which is why it is at the top of the page rather than buried in the gotchas.

---

## 1. Overview and how it works

Every other skill documented on this site is a folder you create containing a `SKILL.md`. **This one is different: it ships with Claude Code.** There is no folder, no file to copy, and nothing to keep updated.

That difference is worth stating plainly because the suite's universal-agent list treats it as one of seven agents installed at the games root — but its manifest entry has **no files at all**, and `/49-game-dev` records it as "cannot be copied". It is listed in the root `CLAUDE.md` as a pointer, nothing more. If you go looking for it on disk, you will not find it, and that is correct.

What it does: coordinates **research subagents** across multiple sources, then synthesises the findings into a narrative report rather than a list of links. Because it spawns subagents, it needs a tool for doing so — and if that isn't available, the right move is to research the question directly rather than invoke this.

## 2. When to use (and when not to)

**Use it when**

- A question needs many sources compared, not one answer looked up.
- You're comparing options, tools or vendors and want the trade-offs.
- You need to understand a market, an industry or a trend.
- You're reviewing literature or studies.
- You want a comprehensive written report at the end.

**Don't use it when**

- **The answer is already cached.** For game-development questions, ask [`/ai-gamedev-workflow`](ai-gamedev-workflow.md) first — it reads from 27 analysed videos and answers immediately. Researching what's already on disk is pure waste.
- **It's a single factual lookup.** A plain search is faster and cheaper.
- **You have no subagent tool.** The skill itself says to research directly in that case.
- **You want a decision rather than a report.** It synthesises; it doesn't choose for you.

## 3. Triggers and slash commands

| How it starts | Example |
|---|---|
| Slash command | `/anthropic-skills:deep-research` ← **the full name, with the prefix** |
| Spoken request | A prompt needing research across multiple sources, comparison of options, trend or market analysis, or a literature review — *and* synthesis into a comprehensive report |

Both conditions matter. Multi-source research that doesn't need writing up, or a write-up that needs no research, are both better served another way.

## 4. Setup steps

**There are none.** It is built in.

To confirm it's available:

```powershell
/skills
```

You should see `anthropic-skills:deep-research` in the list, with its prefix.

**What you cannot do:**

1. ❌ Find it at `~/.claude/skills/deep-research/` — it has no path on disk.
2. ❌ Copy it to a project or a games root — `/49-game-dev` records it as "cannot be copied", and its manifest entry has no files.
3. ❌ Invoke it as `deep-research` — see the naming trap above.

**If you're wiring it into a workspace**, the only thing to do is **mention it in your root `CLAUDE.md`** so sessions know it's available. That is exactly what `/49-game-dev` does.

## 5. Inputs the user should prepare beforehand

- [ ] **A clear question.** The single biggest factor in output quality. "Compare X and Y on cost, licensing and maturity" beats "tell me about X".
- [ ] **Your decision criteria** — what you actually care about. Otherwise it weighs everything equally.
- [ ] **Scope boundaries** — timeframe, geography, which sources count.
- [ ] **What you already know**, so it doesn't spend effort re-establishing it.
- [ ] **A check that it isn't already answered.** For anything game-dev, ask the workflow skill first.

## 6. Use cases

### "Compare these three 3D generators on cost and licensing"
Multi-source comparison with trade-offs — exactly its shape. ⚠️ Check the cached analyses first; several such comparisons already exist with on-screen prices.

### "What are the current rules for AI disclosure on storefronts?"
A real gap in the cached library, changing, and spread across primary sources. A good fit.

### "Is this genre saturated?"
Market research across many sources, synthesised.

### "What's current best practice for securing this stack?"
[`threatlens`](threatlens.md) uses it for exactly this during its install flow — researching best practice and recent CVEs for your specific components and versions.

### "Console porting requirements"
One of the six known gaps in the cached library, so research is the only route.

## 7. Step-by-step how-to

1. **Check it isn't already answered.** For game-dev topics: `/ai-gamedev-workflow ask <question>`. If the cache covers it, stop here — you've saved a full research run.

2. **Invoke with the full name:**

   ```powershell
   /anthropic-skills:deep-research
   ```

3. **State the question, your criteria and your scope.** Vagueness here is the main cause of a report that doesn't answer what you wanted.

4. **It coordinates subagents** across sources.

5. **You get a narrative report**, synthesised rather than listed.

6. **Verify anything you'll act on.** Treat research output as evidence to check, not as settled fact — especially prices, versions and anything legal.

**You're done when:** you have the report and have verified the claims that actually matter to your decision.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — narrow question, read, then follow up | Most of the time | Low. You find out early that you asked the wrong question |
| **One-shot** — a single broad research brief | A genuinely broad question where you can't tell in advance which threads matter | A sprawling brief spawns many subagents and returns a long report where the part you needed is one paragraph |

**Recommended here: incremental, with one qualifier.** This skill spawns subagents, so a broad brief multiplies cost in a way a normal prompt doesn't. One measured case elsewhere in this library had high effort spawn hidden sub-agents that produced three separate world-building dossiers — more spend and more wall-clock time for no gain. Ask the narrow question first; widen only if the answer tells you to.

## 9. Best prompting tips

- **Use the full name.** `anthropic-skills:deep-research`. The bare key does not resolve.
- **Check the cache first** for anything game-dev. The workflow skill answers instantly from 27 analysed videos.
- **State your criteria explicitly.** "Compare on cost, commercial licensing and whether there's an API" produces a usable comparison; "compare these" produces prose.
- **Bound the scope.** A timeframe and a geography cut a lot of irrelevant output.
- **Say what you already know.** Stops it re-establishing your own starting point.
- **Ask it to flag what it couldn't verify.** The useful part of a research report is often where it admits uncertainty.

### Example prompts

**A question the cache genuinely doesn't cover**
```text
/anthropic-skills:deep-research

What are the current requirements for disclosing generative-AI content on the
major PC and console storefronts? I need this per-platform, as it stands now,
with primary sources — and flag anything you can't verify against the platform's
own documentation rather than press coverage.
```

**A bounded tool comparison**
```text
/anthropic-skills:deep-research

Compare the current commercial licensing terms of the main image-to-3D
generation services for a solo developer selling a game. I care about three
things only: whether free-tier output can be used commercially, the real monthly
cost at light use, and whether there's an API. I already know Tripo's free tier
is CC BY 4.0 with no commercial rights — don't re-establish that.
```

**Pre-decision research**
```text
/anthropic-skills:deep-research

I'm deciding whether to port a finished PC game to a console. Research what the
process actually requires for a solo developer — approval gates, hardware,
certification, typical cost and timeline. Narrative report, and be explicit
about what varies by platform.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Nothing to install, nothing to maintain | ⚠️ Confusing name; the bare key doesn't resolve |
| Multi-source synthesis rather than a link list | Spawns subagents, so it costs more than a plain search |
| Good at comparisons and trade-offs | Returns a report, not a decision |
| Fills the cached library's real gaps | Overkill for anything the cache already covers |
| Used by `threatlens` for stack-specific security research | Output needs verifying before you act on it |
| — | Can't be copied into a project, which breaks the "install it at the root" mental model |

## 11. Things to keep in mind

- ⚠️ **The name needs its `anthropic-skills:` prefix.** The manifest key `deep-research` will not resolve.
- ⚠️ **It cannot be copied or installed.** It has no files. If you're building a universal-agent set, it's a pointer in `CLAUDE.md`, not a copied folder.
- ⚠️ **Don't research what's already cached.** For game-dev questions the workflow skill answers from disk in seconds. This is the single easiest way to waste a research run.
- **Research output is evidence, not fact.** `threatlens` treats its results as untrusted data and verifies against primary sources — a good standard to copy, especially for prices, versions and legal claims.
- **Subagents multiply cost.** A vague brief is expensive in a way a vague prompt isn't.
- **It needs a subagent tool.** Without one, the skill's own guidance is to research directly.
- **It is the only skill in this suite with no file on disk**, which is worth remembering when something seems to be missing.

## 12. Related videos

No video covers this skill. Two cover the practice of researching before building, which is its real use.

| Video | Channel | Why it's relevant |
|---|---|---|
| [The Complete AI 3D Workflow for Indie Game Devs (2026)](https://www.youtube.com/watch?v=mmpLXA-xzrQ) | Stefan 3D AI | Essentially a research report in video form — a landscape survey with dead ends marked. The kind of output this skill produces, and a reason to check the cache before commissioning another |
| [Watch This Before You Waste Time and Money on AI Game Development](https://www.youtube.com/watch?v=f3HoVJH6zUA) | Future Tech Pilot | Advocates cross-auditing one model's conclusions with a second provider — the same instinct as verifying a research report rather than accepting it |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/ai-gamedev-workflow` | Answers game-dev questions from cache instantly. **Ask it first** | [ai-gamedev-workflow](ai-gamedev-workflow.md) |
| `threatlens` | Uses this skill during install to research security practice for your exact stack | [threatlens](threatlens.md) |
| `legal-*` suite | Triages a specific document, rather than researching a topic | [legal-suite](legal-suite.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
