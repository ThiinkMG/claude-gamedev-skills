# Augment & Tailor

**Copy-paste prompts for adapting these skills to your own project.** Every one is complete — paste it, change the bracketed parts, send it.

The skills ship with defaults that suit a solo developer on Windows building games in a particular workspace. If that isn't you, these prompts move them toward what you need without rewriting anything.

> ⚠️ **Read before you paste.** These prompts change files on your machine — sometimes a skill's own definition. Before using any of them:
> 1. **Have version control, or a copy.** The single most repeated failure in the analysed evidence is having no way back.
> 2. **Ask for the diff first.** Every prompt below asks to be shown the change before it's applied. Keep that clause.
> 3. **Change one thing at a time.** The hardest-won rule in the evidence: one agent allowed to change several systems at once produced **24+ overlapping bugs**.

---

## 1. Point the skills at your own folders

> ✅ **The installer does this for you now.** Paths in the distributed source are tokens that [the bootstrap](bootstrap.md) fills in from your answers, and `studio.py` resolves its root at runtime from `--root`, then `$GAMEDEV_GAMES_ROOT`, then your config. Use the prompt below only if you installed by hand, or to move an existing install.

```text
Two of my game-dev skills have hardcoded paths that don't match my setup.

- The games root should be [YOUR GAMES ROOT PATH]
- The knowledge-base folder should be [YOUR KNOWLEDGE BASE PATH], or leave it
  out entirely if I don't have one

Read ~/.claude/skills/49-game-dev/SKILL.md and
~/.claude/skills/ai-gamedev-workflow/SKILL.md, find every hardcoded path, and
show me a diff of the changes before applying anything. Tell me if any path is
referenced somewhere I wouldn't expect, like inside scripts/studio.py.
```

---

## 2. Change how your games are named and organised

No file editing needed — this is a supported flow.

```text
/49-game-dev setup

I want to change how games are organised. Current layout isn't working for me.
I'd like: [DESCRIBE WHAT YOU WANT — e.g. "flat folders, no numbering, just the
game name in kebab-case" or "grouped by year then genre"].

Show me what the folder structure will look like before you change anything, and
tell me whether existing games need moving.
```

---

## 3. Add a question to the intake

The eight questions suit general game development. Add your own.

```text
I want to add a question to the /ai-gamedev-workflow intake.

The question: [YOUR QUESTION]
Why it matters: [WHAT IT CHANGES ABOUT THE ADVICE]
The options: [YOUR OPTIONS, and which you'd recommend]

Read ~/.claude/skills/ai-gamedev-workflow/SKILL.md first. Add it so it fits the
existing pattern — a recommendation shown, "other" allowed, and the answer
recorded in PROJECT-CONTEXT.md. If the answer should mute or activate guide
sections, wire that in too. Show me the diff before applying.
```

---

## 4. Make a skill quieter (or louder)

For when a skill triggers on things you didn't mean, or misses things you did.

```text
[SKILL NAME] keeps activating when I [SITUATION], and I don't want it to.

Read its SKILL.md and look at the `description` field — that's the text Claude
matches against. Narrow it so it stops claiming [THE PHRASES CAUSING THIS],
while keeping the explicit slash command working.

Then check no other installed skill now has a gap where those phrases used to
land. Give me ten test phrases with expected routing, and show me the diff
before applying.
```

To go the other way, invert it: *"[SKILL] should also activate when I say [PHRASES]. Widen its description, then confirm it hasn't stolen triggers from another skill."*

---

## 5. Make the session logger match your project's conventions

```text
I want universal-session-learner to match how this project already works.

Changes I want:
- Session logs should go in [YOUR PATH] instead of learning_docs/Sessions/
- [ANY OTHER CHANGE — different filename format, extra section, etc.]

Read its SKILL.md first. Keep two things exactly as they are: the Quick Resume
block, because that's what makes a log resumable, and the secret-scanning step,
because learning_docs is committed markdown and that's the main leak path. Show
me the diff.
```

---

## 6. Set up your own universal agents

```text
I want to set up universal agents at my games root so every project inherits
them, the way the existing setup does.

The skills I want available everywhere: [LIST THEM]

Explain how the mechanism actually works before changing anything — I want to
understand why one install at the root reaches every game. Then set it up,
putting copies somewhere that won't register them twice, and show me what you'll
write before you write it.
```

---

## 7. Add your own tools to the knowledge base

```text
I use tools that aren't in the guide. Add them.

[TOOL NAME] — [WHAT IT DOES] — [PRICE AND TIER] — [does it have an API? an MCP
server? a public repo?] — [what I actually use it for]

Add each to the right section of the tool catalogue in the guide, matching the
existing column format. Where you can't confirm a price or a capability
yourself, mark it as unverified rather than guessing. Then tell me whether any
existing recommendation should change now these exist.
```

---

## 8. Generate a project-specific checklist

Turns general guidance into something you can work through.

```text
/ai-gamedev-workflow status

Using my project context, generate a checklist of everything I need to do for
[THE THING YOU'RE BUILDING — e.g. "my first animated character", "the HUD",
"getting a vertical slice ready"].

Only include steps that apply to my locked stack — skip anything from a muted
section. For each step give me the tool, the rough cost, and the single most
likely thing to go wrong. Order it so the cheapest way to discover a problem
comes first.
```

---

## 9. Adapt to a different engine

```text
I'm using [ENGINE] and much of the guidance assumes something else.

Read my PROJECT-CONTEXT.md, then tell me:
1. Which guide sections no longer apply, and should be muted
2. Which [ENGINE]-specific things the guide doesn't cover at all
3. Whether any locked tool in my stack should change

Don't rewrite the general guide — it's deliberately engine-agnostic. Update my
project context, and append the reasons to its decision log.
```

---

## 10. Build the Lab

Not a skill change, but the highest-leverage prompt on this page.

```text
Before we build any levels, add an in-game debug panel to my project.

Runtime sliders for every tunable value — movement, speed, timing windows,
damage, spawn rates, anything I'd otherwise ask you to change and rebuild for.
Plus buttons for presets, compare, randomize and reset.

The point is that I tune while playing, live, with no rebuild and no round trip
through you. "Make the timing 20% slower" should become a slider drag.

Start with the values most likely to decide whether this game feels good, and
tell me which ones you picked and why.
```

---

## 11. Set up the prompt contract

Turns a long agent run from a gamble into something checkable.

```text
I want you to work on [TASK] as a contract, not a wish. Specifically:

ROLE: Act as lead gameplay engineer, technical artist, level designer AND QA
tester. The QA part is not optional.

SELF-VALIDATION: Compile it, run it, read the logs, and fix your own errors
before you tell me you're done. Report concrete evidence — what you created,
what compiled, what you tested, measured performance, error and warning counts.

DO NOT BUILD: [LIST WHAT YOU DON'T WANT — e.g. multiplayer, crafting, quests,
skill trees, extra enemies]. Don't expand scope beyond what I asked.

STOP CONDITION: [SOMETHING CHECKABLE — e.g. "zero map-check errors and the
player can complete the loop start to finish"].

BACKUP FIRST: Duplicate anything you're about to change destructively.
```

---

## 12. Set up sessions per subsystem

For a project that will run for weeks rather than days.

```text
This project is going to run for [TIMEFRAME] and I don't want one conversation
rotting as it grows.

Help me set up separate sessions per subsystem, the way the longest-running
project in the evidence did — it ran eleven standing sessions for an 11-week,
160,000-line game.

Based on what I'm building, propose which sessions I should keep standing, what
each one owns, and what effort level suits each (low for plain syntax, high for
architecture). Also tell me how to keep them from contradicting each other —
only one of them should have write access to the code at a time.
```

---

## 13. Audit your own setup

```text
Audit my game-dev skill setup and tell me what's wrong with it.

Check: every skill's description for trigger overlaps or gaps; whether any
hardcoded path doesn't exist on this machine; whether any skill references a
script, file or MCP server that isn't installed; whether any count or figure in
a skill's own text is now stale.

Report findings by severity. Change nothing — I want the list first.
```

---

## Things to keep in mind

- ⚠️ **A skill you've edited is yours to maintain.** Divergence from the original means future updates need merging by hand. Note what you changed and why.
- ⚠️ **Ask for the diff, always.** Every prompt above includes that clause. Keep it.
- ⚠️ **Never put a credential value into one of these prompts.** Use a reference — see [`1password-secrets`](skills/1password-secrets.md).
- **Projects deliberately don't share state.** If you're tempted to make a second project inherit the first's answers, that's working against the design — the point is that earlier choices never quietly constrain a new project.
- **Keep the general guide general.** Tailoring belongs in your project context. Editing the guide per project is how it stops being reusable.
- **One change at a time.** The 24-bug case is the standing warning.

---

## Related pages

- [`/ai-gamedev-workflow`](skills/ai-gamedev-workflow.md) — the supported tailoring route, no editing required
- [`/49-game-dev`](skills/49-game-dev.md) — `setup` changes organisation without touching files
- [Quick Setup Guide](setup.md) — if you haven't installed the skills yet
- [Official skills documentation](https://code.claude.com/docs/en/skills) — the authority on frontmatter and paths

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-01.*
