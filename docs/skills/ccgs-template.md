# Claude Code Game Studios (CCGS) — the project template

> **In one sentence:** The project template that gets cloned into every new game, carrying 78 project-level skills and 49 role agents — so a brand-new game folder already knows how to run a studio.

| | |
|---|---|
| **Slash commands** | 78 of them. The ones you'll use first: `/start`, `/prototype`, `/next-step`, `/gate-check` |
| **Arguments** | Vary per skill |
| **Lives at** | `<games-root>/Claude-Code-Game-Studios`, cloned into each game |
| **Scope** | **Project** — these load only inside a game folder |
| **Difficulty** | Beginner to start, Advanced to use fully |
| **Needs** | A game created by [`/49-game-dev`](49-game-dev.md). ⚠️ **Upstream project, not part of this suite** |

---

## ⚠️ What this page is and isn't

**CCGS is third-party, upstream work.** It is not one of the skills this site documents in depth, and it is not maintained here. This page is an **overview and orientation** so you understand what lands inside a game folder and where to look for more.

The canonical source is the upstream repository: **[Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)**. For details on any individual template skill, read its own `SKILL.md` inside your game folder, or the upstream docs — not this page.

---

## 1. Overview and how it works

When [`/49-game-dev`](49-game-dev.md) creates a game, it does not make an empty folder. It **clones this template**, which arrives carrying:

- **78 project-level skills** at `.claude/skills/`
- **49 role agents** at `.claude/agents/`

These are *project* scope, not personal — they load only in sessions whose working directory is that game folder. That is why starting a session in the right place matters so much: outside the folder, none of this exists.

They differ from the three personal skills in this suite in a visible way. A template skill's frontmatter carries `user-invocable: true`, an explicit `allowed-tools` list and a `model` setting — so each one is locked to specific tools and a specific model. The personal skills declare only `name`, `description` and `argument-hint`.

The clone keeps an `upstream` remote pointing at the template's GitHub repository and has **no `origin`**, so template upgrades can still reach an existing game while you add your own remote when you're ready to publish.

### The 78 skills by category

| Category | Skills |
|---|---|
| **Getting started** | `start`, `onboard`, `adopt`, `prototype`, `help`, `settings`, `project-settings`, `setup-engine`, `project-stage-detect` |
| **Design** | `quick-design`, `design-review`, `design-system`, `ux-design`, `ux-review`, `propagate-design-change`, `review-all-gdds`, `map-systems` |
| **Art & assets** | `art-bible`, `asset-spec`, `asset-audit`, `content-audit`, `consistency-check` |
| **Architecture** | `create-architecture`, `architecture-decision`, `architecture-review`, `create-control-manifest`, `reverse-document` |
| **Planning** | `create-epics`, `create-stories`, `dev-story`, `story-done`, `story-readiness`, `sprint-plan`, `sprint-status`, `estimate`, `scope-check`, `cut`, `milestone-review`, `vertical-slice`, `next-step` |
| **Quality & testing** | `qa-plan`, `playtest-report`, `test-setup`, `test-helpers`, `test-evidence-review`, `test-flakiness`, `regression-suite`, `smoke-check`, `soak-test`, `code-review`, `gate-check`, `balance-check`, `perf-profile` |
| **Bugs & fixes** | `bug-report`, `bug-triage`, `hotfix`, `day-one-patch`, `patch-notes`, `tech-debt` |
| **Release** | `launch-checklist`, `release-checklist`, `changelog`, `write-changelog`, `localize`, `security-audit`, `retrospective` |
| **Team specialists** | `team-audio`, `team-combat`, `team-level`, `team-live-ops`, `team-narrative`, `team-polish`, `team-qa`, `team-release`, `team-ui` |
| **Meta** | `skill-improve`, `skill-test` |

### The 49 role agents

Named by discipline — `art-director`, `creative-director`, `game-designer`, `gameplay-programmer`, `engine-programmer`, `ai-programmer`, `audio-director`, `economy-designer`, `analytics-engineer`, `accessibility-specialist`, `community-manager`, `devops-engineer` and so on. They give a solo developer something like a studio's range of perspectives on a decision.

## 2. When to use (and when not to)

**Use it when**

- You've just created a game and want the guided path: `/start`.
- You have a pitch and want something playable fast: `/prototype`.
- You don't know what to do next: `/next-step`.
- You're at a milestone and want an honest assessment: `/gate-check`.
- You want a specific discipline's view — audio, combat, UI, live ops.

**Don't use it when**

- **You're outside a game folder.** These are project-scope. Nothing loads.
- **You want workspace operations** — creating or finding games is [`/49-game-dev`](49-game-dev.md).
- **You want AI asset-pipeline advice** — that is [`/ai-gamedev-workflow`](ai-gamedev-workflow.md). CCGS is about running a project; the workflow skill is about which AI tools to use and what they cost.
- **You're inside the template folder itself.** ⚠️ Never build there — see below.

## 3. Triggers and slash commands

All 78 are invoked by their slash command inside a game folder. The ones worth knowing immediately:

| Command | What it does |
|---|---|
| `/start` | Onboards a first-time user and picks the right workflow. Use when you have no idea or engine yet, or want to bring in an existing game |
| `/prototype <pitch>` | The one-step route from a pitch to something playable. `/49-game-dev` uses this automatically when you supply a pitch |
| `/next-step` | Works out what to do next from the project's current state |
| `/gate-check` | Assesses whether the project is ready to move on |
| `/help` | Lists what's available in the project |
| `/adopt` | Brings an existing game into the structure |

**Note the boundary:** `/start` handles onboarding and routing, while a request for a game itself — "make me a game where…" — belongs to `/prototype`. The template draws that line explicitly.

## 4. Setup steps

You don't install CCGS directly. You get it by creating a game:

1. **Create a game**, which clones the template:

   ```powershell
   /49-game-dev new "Lantern Hollow"
   ```

2. **Open a session whose working directory is the game folder.** ⚠️ This is the step that matters most. The project's hooks, deny rules and ask-first permission mode **only load when a session starts at the folder holding the game's `CLAUDE.md`**. Open a session elsewhere and you get none of the safeguards.

   ```powershell
   cd "<game path>"
   ```

   ```powershell
   claude "/start"
   ```

3. **Run `/start`** (or `/prototype <pitch>` if you have a pitch).

4. **Confirm the template skills loaded:**

   ```powershell
   /skills
   ```

   You should see dozens of entries, not just your three personal skills.

5. **Updating the template** is a deliberate action, run only when you want it:

   ```powershell
   git -C "<template path>" pull
   ```

**Check it worked:** `/help` inside the game folder lists the project's skills.

## 5. Inputs the user should prepare beforehand

- [ ] **A game created by `/49-game-dev`.**
- [ ] **A session opened in the game folder.** Not the games root, not the template.
- [ ] **A pitch or a working title.**
- [ ] **Your engine**, or a willingness to let `/setup-engine` guide you.
- [ ] **A sense of your target** — prototype, jam entry, commercial release. Several skills behave differently depending on project stage.

## 6. Use cases

### "I just made a game folder, now what?"
`/start`. It onboards you and routes you to the right workflow rather than leaving you to pick from 78 options.

### "I have a pitch and want to see if it's fun"
`/prototype <pitch>`. The fastest route to something playable — which pairs with the single most repeated piece of advice in the analysed evidence: find out whether the loop is fun within two or three days.

### "I've lost the thread"
`/next-step` reads the project state and tells you what's next.

### "Is this actually ready?"
`/gate-check`. Worth running before you convince yourself you're further along than you are.

### "I want a specialist's view on the combat"
`/team-combat`, and similar for audio, level design, UI, narrative, polish, QA, release and live ops.

### "I have a half-finished game made outside this structure"
`/adopt` brings it in.

## 7. Step-by-step how-to

1. **Create the game** with `/49-game-dev new <name>`.
2. **Open a session in the game folder** — the safeguards depend on it.
3. **Run `/start`**, or `/prototype <pitch>`.
4. **Follow where it routes you.** With 78 skills, routing is the point; don't go shopping in the list.
5. **Use `/next-step` whenever you're unsure.**
6. **Install the security audit once there's code** — `install ThreatLens` from [`threatlens`](threatlens.md).
7. **Log the session at the end of each sitting** — "log session", via [`universal-session-learner`](universal-session-learner.md). This is what makes `/49-game-dev resume` useful later.

**You're done when:** the project has a brief, a checkpoint file, and a clear next step.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — `/next-step`, do it, `/gate-check` | Almost always | Low. The gates exist to catch a wrong direction early |
| **One-shot** — `/prototype` straight from a pitch | At the very start, to find out whether the idea is fun | Low here too, because a prototype is meant to be thrown away. The danger is *keeping* it and building on prototype foundations |

**Recommended: one-shot the prototype, then go incremental.** This is the one place where a one-shot is clearly right — you are buying an answer to "is this fun?" as fast as possible, and the evidence is consistent that you will not discover the fun on day 20 or day 90. After that, the gates and `/next-step` are the structure that keeps a long project coherent.

## 9. Best prompting tips

- **Start with `/start` or `/prototype`**, not by browsing 78 skills.
- **Always open the session in the game folder.** Most confusing CCGS problems trace back to this.
- **Give `/prototype` the whole pitch**, including the feel you want.
- **Use `/next-step` instead of deciding yourself** when you're unsure — it reads state you may have forgotten.
- **Run `/gate-check` before you believe you're ready.** Its value is in disagreeing with you.
- **Don't fight the routing.** The skills are locked to specific tools and models deliberately.
- **Remember the two layers.** CCGS runs the project; `/ai-gamedev-workflow` decides the AI tooling. Asking CCGS which 3D generator to use is asking the wrong layer.

### Example prompts

**First session in a new game**
```text
/start

Brand new project, no engine chosen yet. I want a short, finishable game rather
than something ambitious — I've abandoned big projects before. Route me to
whatever gets me to a playable thing fastest.
```

**Straight from a pitch**
```text
/prototype

A quiet fishing game on a flooded coastline. The water rises a little each
in-game day and slowly closes off the spots you used to fish, so the map shrinks
as you get better at it. I want to find out within a couple of days whether the
core loop is actually enjoyable — don't build systems I haven't validated yet.
```

**An honest check at a milestone**
```text
/gate-check

I think the vertical slice is done. Be sceptical — tell me what's missing or
untested rather than confirming it, and specifically whether anything here is
prototype scaffolding I've started treating as foundation.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| A new game folder arrives knowing how to run a studio | 78 skills is a lot to meet at once — rely on routing |
| Skills locked to specific tools and models, so behaviour is predictable | Less flexible than the personal skills by design |
| 49 role agents give a solo developer a studio's range of views | More agents means more token spend |
| Gates and `/next-step` keep a long project coherent | Only works if you actually run them |
| `upstream` remote preserved, so template upgrades reach old games | No `origin`, so you add your own remote to publish |
| ⚠️ Third-party and maintained upstream — you benefit from others' work | ⚠️ Which also means it's outside your control, and this site can't document its internals |

## 11. Things to keep in mind

- ⚠️ **Never build a game inside the template folder.** It is cloned per game; editing it directly contaminates every future game. `/49-game-dev` enforces this, and you should too.
- ⚠️ **A session must start in the game folder** or the project's hooks, deny rules and ask-first mode don't load. This is the most common source of "why isn't this working".
- ⚠️ **This is upstream third-party work.** For anything specific, read the skill's own `SKILL.md` in your game folder or the upstream repository — not this page.
- **Template updates are deliberate.** `git -C "<template>" pull`, run when you ask, never automatically.
- **Project scope, not personal.** None of these 78 exist outside a game folder.
- **Two layers, two questions.** CCGS answers "how do I run this project?". `/ai-gamedev-workflow` answers "which AI tool, and what will it cost?".
- **The template also ships a `security-audit` skill**, which is distinct from [`threatlens`](threatlens.md). ThreatLens installs a per-project profile and dispatches seven verified specialists; check what the template's version does before relying on either.
- **It runs `/prototype` automatically** when you give `/49-game-dev new` a pitch instead of a title.

## 12. Related videos

No video covers CCGS. These cover the project discipline it encodes.

| Video | Channel | Why it's relevant |
|---|---|---|
| [Watch This Before You Waste Time and Money on AI Game Development](https://www.youtube.com/watch?v=f3HoVJH6zUA) | Future Tech Pilot | The two-to-three-day fun gate and prototype discipline — the reasoning behind `/prototype` and `/gate-check`. ⚠️ Presenter had one month of experience |
| [I Spent 12 Days Making a Game With Claude… I Almost Quit](https://www.youtube.com/watch?v=gxeMisB4J9E) | Clydiie | What a project looks like without structure: 24+ overlapping bugs from changing several systems at once, and the one-change-test-review rule that followed |
| [This Game Was Built Only With AI in 11 Weeks](https://www.youtube.com/watch?v=6a5VLKPlJRo) | Stefan 3D AI | An 11-week, ~160,000-line shipped game with ~2,000 commits and 480 automated test suites — evidence that this amount of structure is what long AI projects actually need |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/49-game-dev` | Clones this template and manages game folders. Runs *before* anything here | [49-game-dev](49-game-dev.md) |
| `/ai-gamedev-workflow` | The AI tooling layer — which generator, what it costs | [ai-gamedev-workflow](ai-gamedev-workflow.md) |
| `threatlens` | Project security auditing, distinct from the template's own `security-audit` | [threatlens](threatlens.md) |
| `universal-session-learner` | Session logging, which makes `/49-game-dev resume` work | [universal-session-learner](universal-session-learner.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
