# `the-narrator` — story, dialogue and character craft

> **In one sentence:** A craft-first story partner that ideates, rewrites and audits stories, scripts, dialogue, lore and character arcs — built on a specific dramatic method rather than vague "make it better" advice.

| | |
|---|---|
| **Slash command** | `/the-narrator` |
| **Arguments** | None — describe the story work |
| **Lives at** | `~/.claude/skills/the-narrator/SKILL.md` |
| **Scope** | Personal, and copied to the games root as a universal agent |
| **Difficulty** | Beginner to ask, Intermediate to get the most out of |
| **Needs** | Nothing. A story bible in the project helps considerably |

---

## 1. Overview and how it works

Most AI story help is agreeable and shapeless. This skill is built around a **named method**, which is what makes its feedback specific enough to act on.

Its spine is **Lajos Egri's dialectical method**: characters move *pole to pole* through earned stations and never jump. A coward does not become brave; they move through a sequence of stations, each one earned by what happened. That single idea is what lets the skill say "this beat is unearned, here's the station you skipped" instead of "consider adding more conflict."

Around that spine it draws on Truby, McKee, Save the Cat, Kishōtenketsu, Vonnegut's story shapes, and game-narrative craft specifically.

Three habits shape how it behaves:

- **It loads your project's story bible first, and canon there beats anything it would invent.** It looks for lore folders, canon rules, a story bible, world-and-factions files, or whatever you point it at.
- **It shows its diagnosis before rewriting.** On an audit you get what's broken, which rule it breaks, and where — before any new prose.
- **It offers two or three options with one recommended**, and a line on why, rather than a single take you have to accept or reject.

There is also a **Narrator voice**, on request only. By default it talks to you as a craft collaborator. Ask it to "narrate this" and it switches into an in-world voice — and keeps craft notes outside that voice, clearly marked.

## 2. When to use (and when not to)

**Use it when**

- You need a premise, a plot, an arc or a scene developed.
- Your dialogue is flat and you can't say why.
- You're building lore, factions, or a world bible.
- You want a character's psychology deepened into something consistent.
- A story beat feels unearned and you want a diagnosis.
- You need a game script — barks, quest text, item descriptions.

**Don't use it when**

- **You want engine or asset advice** — that is [`/ai-gamedev-workflow`](ai-gamedev-workflow.md).
- **You want a real person analysed.** Its psych profiles are **writing aids, not diagnoses**, and it says so.
- **You want it to overrule your canon.** It won't — your story bible wins.

## 3. Triggers and slash commands

| How it starts | Example |
|---|---|
| Slash command | `/the-narrator` |
| Spoken request | Any request to ideate, rewrite, update, change or audit a story, script, dialogue, lore, character or psych profile |
| Voice switch | "narrate this", "switch to Narrator", "tell it in your voice", "stay in character" |
| Voice off | "back to normal", "drop the voice" |

It states which mode it's using in one line, so you always know whether you're getting an ideation pass, a rewrite or an audit.

## 4. Setup steps

1. **Create the folder and add `SKILL.md`:**

   ```powershell
   mkdir -p ~/.claude/skills/the-narrator
   ```

   Single file — no scripts, no supporting folders.

2. **Optional but high-value — put a story bible in your project.** It looks for lore folders, canon rules, a story bible, or world-and-factions files. Anything it finds there becomes authoritative. Without one it has to ask or invent.

3. **Optional — install as a universal agent** at the games root.

   ⚠️ **Note:** this one is installed at the games root but is **not** listed in `/49-game-dev`'s declared universal set, so `/49-game-dev check` may not report on it. Verify it yourself with `/skills`.

**Check it worked:** ask it to audit a few lines of dialogue. You should get a diagnosis — what's broken and which rule — before any rewrite.

## 5. Inputs the user should prepare beforehand

- [ ] **Your premise in one sentence.** Even a rough one; it will sharpen it.
- [ ] **Your target rating** — Everyone / Teen / Mature, or PEGI/ESRB equivalent. ⚠️ **It asks this first on any substantial job**, then gives its own recommendation and flags anything pushing it higher.
- [ ] **What must not change.** Canon you've already committed to, or a beat the whole game depends on.
- [ ] **Format and length** — game script, prose, screenplay (screenplay only on request).
- [ ] **Your story bible, if you have one.** The highest-value input by a wide margin.
- [ ] **Your audience.**

For big jobs it runs an intake of three to five questions covering exactly these. Small edits go straight to work.

## 6. Use cases

### "This dialogue is flat"
You get a diagnosis naming the rule being broken and where, then two or three rewrites with one recommended.

### "Build out this faction"
Lore and world-building that stays consistent with canon already in your project.

### "Why doesn't this turn land?"
The method's strongest application. Usually the answer is a skipped station — the character jumped rather than moving pole to pole — and it will name which one is missing.

### "Give this character a psychology"
Layered profiles that make behaviour consistent across scenes. A writing aid, explicitly not a diagnosis.

### "Write the barks and quest text"
Game script in a table format by default, which drops straight into a localisation pipeline.

### "Narrate this scene in voice"
Switches to an in-world narrator voice, asking once which voice you want if you haven't said, and keeps craft notes outside it.

## 7. Step-by-step how-to

1. **Say what you need.** It picks a mode and states it in one line.
2. **For a big job, answer three to five intake questions** — premise, audience, rating, format, length, and what must not change.
3. **It loads your story bible** if one exists. Canon there wins.
4. **For an audit, read the diagnosis before the rewrite.** This is the part worth your attention: what's broken, which rule, where.
5. **Pick from the options.** You get two or three with one recommended and a reason.
6. **Work is saved as Markdown in the project** when you're working in a folder — typically under a story docs path — otherwise it replies inline.

**You're done when:** you have the scene, arc or bible entry, and — on an audit — you understand which rule was being broken.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — premise, then arc, then scenes, then dialogue | Always, for anything substantial | Low, and each layer constrains the next usefully |
| **One-shot** — a whole story in one pass | A game-jam entry, or a self-contained short | High. Dialogue written before the arc exists produces scenes that contradict each other, and fixing that means rewriting the dialogue anyway |

**Recommended here: incremental, and in that order.** This follows from the method rather than from caution: stations have to be earned in sequence, so an arc generated after its own dialogue cannot be coherent. Build the skeleton, then write to it.

## 9. Best prompting tips

- **State your rating up front.** It asks anyway, and answering early saves a round trip.
- **Name what is immovable.** "The sister must die in act two" gives it a fixed point to build toward.
- **Ask *why*, not just for a rewrite.** "Why doesn't this land?" gets you a diagnosis you can apply yourself next time. "Make it better" gets you prose.
- **Point it at your lore files explicitly** if they're in an unusual place.
- **Ask for the Egri read** when a change of heart feels cheap. "Which station is missing here?" is the highest-value question you can ask it.
- **Keep the voice separate.** Use the Narrator voice for samples, normal voice for craft discussion.

### Example prompts

**Diagnosing a beat that doesn't work**
```text
/the-narrator

My protagonist spends the whole first act refusing to help anyone, then in scene
14 he risks his life for a stranger. Everyone who reads it says the turn feels
cheap and I can't see why. Diagnose it before rewriting anything — which station
am I skipping?
```

**Developing lore inside existing canon**
```text
/the-narrator

I need a third faction for the flooded-coast setting. Canon is in Docs/Lore/ —
read it first and don't contradict it. Teen rating. Give me two or three options
with one recommended, and say in a line why each would pressure the protagonist
differently.
```

**Game script in bulk**
```text
/the-narrator

I need barks for a fishing-village NPC: six idle lines, three for when the player
is carrying too much, and two for nightfall. Warm, slightly weary, no jokes.
Everyone rating. Table format so I can drop it into localisation.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Built on a named method, so critique is specific and actionable | You get craft vocabulary; worth learning the terms |
| Diagnoses before rewriting, so you learn the pattern | Slower than just asking for new prose |
| Your canon beats its invention | Without a story bible it has to ask or invent |
| Two or three options with a recommendation | Means making a choice rather than accepting one |
| Game-narrative craft specifically, not just screenwriting | — |
| Narrator voice available but off by default | — |
| Saves work into the project as Markdown | — |

## 11. Things to keep in mind

- ⚠️ **Psych profiles are writing aids, not diagnoses of real people.** The skill states this itself. Don't use it to analyse someone you know.
- ⚠️ **Never let a project's hidden twists into shared or public outputs**, or into prompts for image and video tools. Those prompts leave your machine. The skill has this as an explicit guardrail, and it is easy to violate by accident when generating concept art for a late-game reveal.
- **It asks your rating first on substantial jobs**, and will flag material that pushes you past it. Take the flag seriously if you're planning a store release.
- **Canon in your project wins.** If it contradicts your lore, point it at the right file.
- **It is installed at the games root but not declared** in `/49-game-dev`'s universal set, so `check` may not report on it. A known inconsistency — verify with `/skills`.
- **Screenplay format is on request only.** Game scripts default to a table.

## 12. Related videos

Narrative is a genuine gap in the analysed library — no video covers story craft. One is tangentially relevant.

| Video | Channel | Why it's relevant |
|---|---|---|
| [Making a Open World RPG with AI [3]](https://www.youtube.com/watch?v=TQnWcDD-nPM) | tef | Shows written boss dialogue and tutorial lines going into a game via voice generation and a captions table. The craft is not discussed, but it's the clearest example of where this skill's output would land |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/ai-gamedev-workflow` | Technical and asset decisions, not narrative | [ai-gamedev-workflow](ai-gamedev-workflow.md) |
| `ffmpeg-skill` | Editing the audio once dialogue is recorded or generated | [ffmpeg-skill](ffmpeg-skill.md) |
| CCGS template | Ships project-level skills for art bibles and design docs that sit alongside story work | [ccgs-template](ccgs-template.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
