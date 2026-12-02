# `/start-game-dev` — the single front door for game development

> **In one sentence:** It asks you one question, then starts the right tool for you automatically, so you never have to remember which game-dev command to type.

| | |
|---|---|
| **Slash command** | `/start-game-dev` |
| **Arguments** | `[name of the game, optional]` |
| **Lives at** | `~/.claude/skills/start-game-dev/SKILL.md` |
| **Scope** | Personal — available in all your projects on this machine |
| **Difficulty** | Beginner — this is the one to learn first |
| **Needs** | `/49-game-dev` and `/ai-gamedev-workflow` installed. It does no work itself |

---

## 1. Overview and how it works

There are two other game-dev skills, and each owns a different job. `/49-game-dev` handles folders and files — creating a game project, finding an old one, moving things around. `/ai-gamedev-workflow` handles decisions and knowledge — which engine to use, what a character will cost, what 27 analysed tutorial videos say about cloth simulation.

That split is sensible once you know it, and annoying before you do. If you guess wrong you either get a folder you didn't want or advice about a project that doesn't exist yet.

`/start-game-dev` removes the guess. It is a **router**: it asks a single question, works out which skill (or which two, in order) your answer implies, starts them, and then steps out of the way.

**It performs no work of its own.** It creates no folders, writes no files and answers no questions about game development. Everything you see after the first question comes from the skill it handed off to. This matters when something looks wrong — the fix almost always belongs to the skill that was running at the time, not to the router.

One deliberate detail: when you pick the full-setup path, it runs **two** skills in sequence — the folder first, then the workflow tailoring — and tells you it is doing so before it starts, so the second step isn't a surprise.

## 2. When to use (and when not to)

**Use it when**

- You want to start a new game and don't want to think about which command does what.
- You want to pick up a project you haven't touched in weeks.
- You know roughly what you want but not which skill provides it.
- You are new to this skill suite and want one thing to remember.

**Don't use it when**

- **You have a one-off question** like "what should I use for cloth?" or "how much will this cost?" — type `/ai-gamedev-workflow ask <your question>` and skip the menu entirely. The router will forward you there anyway, so you save a step.
- **You know exactly which subcommand you want** — `/49-game-dev list` is faster than routing to it.
- **You want to save or close out a work session** ("log session", "where were we") — that is the `universal-session-learner` skill.
- **You want a security review** ("run security check") — that is the `threatlens` skill.

Those last two matter: the router was deliberately written *not* to claim session-logging or security phrases, so that those skills keep working. If you find `/start-game-dev` answering a "log session" request, something has gone wrong with the trigger wording.

## 3. Triggers and slash commands

| How it starts | Example | Notes |
|---|---|---|
| Slash command | `/start-game-dev` | Always works |
| Slash command with a name | `/start-game-dev Lantern Hollow` | Skips the "what's it called?" question |
| Spoken phrase | "start game dev", "game dev", "new game", "create a game", "make a game", "I want to make a game", "start a game project", "start a new game project", "begin a game", "set up a game", "set up game studio", "game studio setup", "resume a game", "resume my game", "continue \<game\>", "where did I leave off on \<game\>", "list my games", "move/archive/pause a game", "check universal agents", "which workflow do I need" | All of these activate it automatically — you do not need to name the skill |

Those phrases are quoted from the skill's own `description`, which is the text Claude matches against. Close variations usually work too, but these are the ones that are certain.

**Phrases that deliberately do *not* trigger it:**

| Phrase | Skill that owns it |
|---|---|
| "log session", "where were we", "save and close", "remember this" | `universal-session-learner` |
| "run security check", "is this secure", "audit this" | `threatlens` |
| "which engine should I use", "what should I use for cloth", "how much will this cost" | `ai-gamedev-workflow` (ask it directly) |

## 4. Setup steps

Skills are plain folders containing a file called `SKILL.md`. There is nothing to compile and nothing to install in the usual sense — you put the folder in the right place and Claude Code finds it.

Verified against the official documentation at <https://code.claude.com/docs/en/skills>.

1. **Decide the scope.** For these game-dev skills you want **personal** scope, because you will use them across many game projects:

   | Scope | Path | Loads in |
   |---|---|---|
   | **Personal** ← use this | `~/.claude/skills/<skill-name>/SKILL.md` | All your projects on this machine |
   | Project | `.claude/skills/<skill-name>/SKILL.md` | Only that repository (commit it to share with a team) |

   On Windows, `~` means your user folder — so the path is `C:\Users\<you>\.claude\skills\`.

2. **Create the folder** for the router:

   ```powershell
   mkdir -p ~/.claude/skills/start-game-dev
   ```

3. **Put `SKILL.md` inside it.** The file starts with a `---` line, followed by its frontmatter (`name`, `description`, `argument-hint`), then the instructions Claude follows.

4. **Install the two skills it routes to**, the same way — `49-game-dev` and `ai-gamedev-workflow`. The router depends on both. `49-game-dev` also carries a `scripts/` folder, so copy the whole skill directory, not just `SKILL.md`.

5. **Check Claude Code can see them:**

   ```powershell
   /skills
   ```

   You should see `start-game-dev`, `49-game-dev` and `ai-gamedev-workflow` listed.

6. **If a skill doesn't appear**, refresh:

   ```powershell
   /reload-skills
   ```

**You normally do not need to restart Claude Code.** It watches skill directories for changes and picks up new skills within your current session.

**Check it worked:** type `/start-game-dev`. You should get a single question with four options and nothing else. If instead you get a folder being created immediately, you are talking to `/49-game-dev` directly.

[SCREENSHOT: the output of `/skills` with the three game-dev skills visible in the list]

[SCREENSHOT: the four-option question that `/start-game-dev` asks, as it appears in the terminal]

## 5. Inputs the user should prepare beforehand

- [ ] **A working title, or a one-line pitch** — either is fine. If you only have a pitch ("a fishing game where the sea is rising"), the folder skill will suggest two or three titles and let you pick. *Optional, but it saves a round trip.*
- [ ] **A decision on whether you want the folder only, or the folder plus workflow tailoring** — this is the question you will be asked, so arriving with an answer makes it a single keystroke.
- [ ] **Your engine, if you already have one** — Unity, Unreal, Godot, or none/browser. If you don't, the workflow skill recommends one from four questions. *Optional.*
- [ ] **A rough monthly budget** — the tailoring step asks, and the honest answer changes its recommendations substantially. *Optional, but don't guess high.*
- [ ] **Nothing else.** No accounts, no API keys, no engine installed. The router itself touches none of that.

## 6. Use cases

### "I want to make a game and I don't know where to start"
The case it was built for. One question, pick the first option, and you end up with an organised project folder *and* a workflow tailored to it, without having learned the skill suite first.

### "Where did I leave off on that game from last month?"
Pick **Resume**. The folder skill lists your games most-recently-touched first, reads the project's checkpoint file and latest session log, and gives you a short summary of the last thing you did, what's in progress, and the next step.

### "I already have a project — I just need to decide the stack"
Pick **Tailor workflow only**. Nothing new is created; you get the eight-question intake and a `PROJECT-CONTEXT.md` that locks in your engine and tools so agents stop re-proposing alternatives.

### "I just want the folder, I'll figure out the rest later"
Pick **New game — folder only**. You get the project scaffold with no questions about budget or engine. You can run the tailoring any time afterwards.

### "What should I use for character clothing?"
Don't use the router. Type `/ai-gamedev-workflow ask what should I use for clothing` — a one-off question needs no menu, and the router would only forward you there.

## 7. Step-by-step how-to

1. **Type `/start-game-dev`.** Add the game's name if you have one: `/start-game-dev Lantern Hollow`.

2. **Answer the one question.** You get exactly four options:

   | Option | What it does |
   |---|---|
   | **New game — full setup** ⭐ | Creates the project folder, then tailors the AI workflow to it. The complete path. |
   | **New game — folder only** | Creates and organises the project folder. Tailor later. |
   | **Tailor workflow only** | The project exists; pick the engine and stack and generate its workflow context. |
   | **Resume a game** | Pick up where you left off on an existing project. |

3. **Let the handoff happen.** The router starts the matching skill and stops being involved. On the full-setup path it says in one line that setup comes first and tailoring second, then runs both without stopping to ask again.

4. **Follow the skill that is now running.** For a new game that means confirming a title, then a folder is created from the Game Studios template and registered. For tailoring, that means eight questions about engine, art style, genre, scope, budget, what you need generated, team size and document shape.

5. **Work in the new session.** For a new game, a fresh session opens with the project folder as its working directory — which matters, because the project's own rules and safeguards only load when a session starts there.

**You're done when:** you have a project folder on disk, and — if you chose full setup — a `PROJECT-CONTEXT.md` inside it naming your locked stack and which guidance applies to this project.

## 8. Incremental build vs. one-shot — which to use

This applies to the game you are about to build, not to the router itself — the router is always a single step.

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — one change, test, review, then the next | Almost always. Anything touching more than one system, anything you will keep | Low. You find the break immediately and undo one step |
| **One-shot** — one large prompt, one long unattended run | A throwaway prototype, or a single self-contained feature you can judge at a glance | High. One measured case produced **24+ overlapping bugs** from letting an agent change several systems at once. Metered runs have cost **$150–$250** per attempt |

**Recommended here: incremental.** The one-shot's appeal is wall-clock time, but its failure mode is a pile of entangled changes you cannot unpick — and if you are billed per token rather than on a subscription, you pay full price for the mess. The exception worth knowing: long runs *do* work when the prompt makes the agent check its own work before reporting back, which is a specific technique rather than a general licence to leave it running.

## 9. Best prompting tips

- **Name the game in the command.** `/start-game-dev Lantern Hollow` skips a question. Small, but free.
- **Skip the router for questions.** Anything phrased as a question belongs in `/ai-gamedev-workflow ask ...`.
- **Answer the budget question honestly.** The tailoring step gives genuinely different advice at $0, $40–75 and $200+. An optimistic answer gets you recommendations you won't follow.
- **Say if you have no engine preference.** "Not sure" is a supported answer and produces a recommendation. Guessing an engine to seem decisive locks in a choice that is expensive to reverse later.
- **Don't re-ask the router's question.** Once it has handed off, the running skill owns the conversation. Repeating yourself to the router just restarts the routing.
- **Let the two-step run.** On full setup, the pause between folder creation and tailoring is expected, not a stall.

### Example prompts

**Starting a brand-new game when you only have an idea**
```text
/start-game-dev

I don't have a title yet. The idea is a quiet fishing game set on a flooded
coastline, where the water level rises a little every in-game day and slowly
closes off the places you used to fish. Solo project, I have no engine
preference, and my budget is about $40 a month.
```

**Coming back to a project after a break**
```text
/start-game-dev

Resume — I think it was called Lantern Hollow but I'm not certain of the exact
folder name. I last worked on it a few weeks ago and I can't remember what I
was in the middle of.
```

**Tailoring a project that already exists**
```text
/start-game-dev

The project folder already exists and I don't want anything new created. I just
want the workflow tailored: Godot, stylised low-poly 3D, a small roguelike, free
tier only, and I need characters and props generated but no cloth or creatures.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| One command to remember instead of three skills and their subcommands | Adds a question and a handoff to work you could have started directly |
| Chains folder creation and workflow tailoring in the correct order automatically | Useless for one-off questions — it just forwards you |
| Each project starts its tailoring fresh, so choices never leak between games | That also means no shortcut for a second similar project; you answer the intake again |
| Does no work itself, so there is nothing new to break | Depends entirely on two other skills; if one is missing, that path stops |
| Self-documents the path it chose, so you learn the underlying commands by watching | A thin layer to explain if you already know the suite |

## 11. Things to keep in mind

- ⚠️ **It does nothing by itself.** If a folder lands in the wrong place or an intake answer is recorded wrongly, the cause is in `/49-game-dev` or `/ai-gamedev-workflow`. Debug the skill that was running, not the router.
- **One question, by design.** If you find yourself answering a wizard, something is wrong — the whole point is to remove friction, not add a form.
- **Projects deliberately do not share state.** Starting a second game re-runs the intake from the first question. That is intentional, so earlier choices never silently constrain a new project.
- **Resuming needs a session log to resume *from*.** If you never ran "log session" on the old project, the skill has less to tell you — it falls back to recent commits and uncommitted changes.
- **If a skill is missing**, the router tells you which one and where it should live (`~/.claude/skills/<name>/SKILL.md`), then offers to continue with whatever is available, rather than improvising a substitute.
- **Windows folder locks.** Renaming or moving a game fails while any session, terminal or editor has its working directory inside that folder. Close them first.
- **Nothing here costs money.** The router makes no API calls to paid services. Cost arrives later, when you start generating assets.

## 12. Related videos

These cover the thinking the router hands you over to, not the router itself — no video documents these skills, which is what this site is for.

| Video | Channel | Why it's relevant |
|---|---|---|
| [The Complete AI 3D Workflow for Indie Game Devs (2026)](https://www.youtube.com/watch?v=mmpLXA-xzrQ) | Stefan 3D AI | The landscape overview, and which approaches are already dead ends. The best single starting point before your first project |
| [This Is How I Actually Make Games With AI — My Setup](https://www.youtube.com/watch?v=czsNiALTgWQ) | Stefan 3D AI | How a working setup is actually organised — scoped sessions per area of work, and what the subscriptions really cost |
| [Watch This Before You Waste Time and Money on AI Game Development](https://www.youtube.com/watch?v=f3HoVJH6zUA) | Future Tech Pilot | Engine choice and prototype discipline, including the "gate on fun within 2–3 days" rule. ⚠️ The presenter had one month of experience and some claims are absolute — weigh it against the measured evidence |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/49-game-dev` | The filesystem work — creates, lists, resumes, renames and moves game folders, and installs the shared universal agents. The router sends you here for anything involving folders | [49-game-dev](49-game-dev.md) |
| `/ai-gamedev-workflow` | The decisions — an eight-question intake that produces a per-project `PROJECT-CONTEXT.md`, plus answers drawn from 27 analysed tutorial videos. The router sends you here for tailoring and questions | [ai-gamedev-workflow](ai-gamedev-workflow.md) |
| `universal-session-learner` | Logs what you learned and where you stopped, so the next session resumes quickly. Deliberately outside the router's triggers | [universal-session-learner](universal-session-learner.md) |
| `threatlens` | Security and risk review of a project's code. Deliberately outside the router's triggers | [threatlens](threatlens.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
