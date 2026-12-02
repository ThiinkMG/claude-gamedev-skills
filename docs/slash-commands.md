# Slash Command Glossary

Every command in this suite, on one page.

**Two things to know before you scan the list.** Scope decides *where* a command exists: **personal** commands work in all your projects, **project** commands only inside a game folder. And `/start-game-dev` is the front door — if you only remember one, remember that one.

---

## The one you need

| Command | Arguments | What it does |
|---|---|---|
| **`/start-game-dev`** | `[name of the game, optional]` | Asks one question, then starts the right skill. [Page](skills/start-game-dev.md) |

---

## Core game-dev skills — personal scope

### `/49-game-dev` — the workspace engine

[Page](skills/49-game-dev.md) · Arguments: `[new <name> | resume [<game>] | list | move <game> <group> | check | setup]`

| Command | What it does |
|---|---|
| `/49-game-dev` | Asks which of four workflows you want |
| `/49-game-dev new <name or pitch>` | Creates a game. A pitch gets you suggested titles |
| `/49-game-dev resume [<game>]` | Picks up an existing game. No name lists them |
| `/49-game-dev list` | Overview of all games, most recently touched first |
| `/49-game-dev move <game> <group>` | Moves a game between status groups |
| `/49-game-dev check` | Checks and installs the universal agents |
| `/49-game-dev setup` | Re-runs first-time setup to change naming or grouping |

Its script also exposes `rename` and `register`, reachable by asking rather than as top-level arguments.

### `/ai-gamedev-workflow` — tailoring and knowledge

[Page](skills/ai-gamedev-workflow.md) · Arguments: `[intake | retailor | ask <question> | status]`

| Command | What it does |
|---|---|
| `/ai-gamedev-workflow` | Defaults to `intake` |
| `/ai-gamedev-workflow intake` | The eight questions, then writes your project context |
| `/ai-gamedev-workflow retailor` | Updates an existing context in place, appending to the decision log |
| `/ai-gamedev-workflow ask <question>` | Answers from 27 analysed videos. Writes nothing |
| `/ai-gamedev-workflow status` | Reports what the current project's context says |

---

## Universal agents — personal scope

| Command | Also triggers on | What it does | Page |
|---|---|---|---|
| `/universal-session-learner` | `/log-session`, `/save-and-close`, `/resume`, `/learn`, `/remember`, `/log-error`, `/fetch-lessons`, `/context`, `/constraints`, `/self-repair`, `/diagnose` | Logs learnings and session state; fetches constraints before work | [Page](skills/universal-session-learner.md) |
| `/threatlens` | — | Security and risk auditing | [Page](skills/threatlens.md) |
| `/1password-secrets` | — | Keeps credentials out of your repo | [Page](skills/1password-secrets.md) |
| `/ffmpeg-skill` | — | Local video and audio editing | [Page](skills/ffmpeg-skill.md) |
| `/the-narrator` | — | Story, dialogue, lore, character arcs | [Page](skills/the-narrator.md) |
| **`/anthropic-skills:deep-research`** | — | Multi-source research into a written report | [Page](skills/anthropic-skills-deep-research.md) |

⚠️ **That last one needs its full name.** The manifest key is `deep-research`, but typing that alone will not resolve. The prefix is part of the name.

### The legal suite

[Page](skills/legal-suite.md) · ⚠️ **Workflow tooling, not legal advice.**

| Command | What it does |
|---|---|
| `/legal-triage-nda` | Classifies an NDA GREEN / YELLOW / RED |
| `/legal-review-contract` | Reviews against your playbook; flags deviations, generates redlines |
| `/legal-risk-assessment` | Severity-by-likelihood classification with escalation criteria |
| `/legal-compliance-check` | Checks an action or feature against applicable regulations |
| `/legal-response` | Drafts a response from templates, with escalation checks |
| `/legal-signature-request` | Pre-signature checklist, signing order, routes for e-signature |
| `/legal-vendor-check` | Existing agreements with a vendor, with gap analysis |
| `/legal-brief` | Daily summary, topic research, or incident response |
| `/legal-meeting-briefing` | Briefings for legally relevant meetings, and action items |

---

## CCGS template — project scope

⚠️ **These only work inside a game folder.** 78 in total; the full categorised list is on the [CCGS page](skills/ccgs-template.md).

### Start here

| Command | What it does |
|---|---|
| `/start` | Onboards a first-time user and routes to the right workflow |
| `/prototype <pitch>` | Pitch to something playable, in one step |
| `/next-step` | Works out what to do next from project state |
| `/gate-check` | Assesses whether you're ready to move on |
| `/help` | Lists what's available in the project |
| `/adopt` | Brings an existing game into the structure |

### The rest, by category

| Category | Commands |
|---|---|
| **Setup** | `onboard`, `settings`, `project-settings`, `setup-engine`, `project-stage-detect` |
| **Design** | `quick-design`, `design-review`, `design-system`, `ux-design`, `ux-review`, `propagate-design-change`, `review-all-gdds`, `map-systems` |
| **Art & assets** | `art-bible`, `asset-spec`, `asset-audit`, `content-audit`, `consistency-check` |
| **Architecture** | `create-architecture`, `architecture-decision`, `architecture-review`, `create-control-manifest`, `reverse-document` |
| **Planning** | `create-epics`, `create-stories`, `dev-story`, `story-done`, `story-readiness`, `sprint-plan`, `sprint-status`, `estimate`, `scope-check`, `cut`, `milestone-review`, `vertical-slice` |
| **Quality & testing** | `qa-plan`, `playtest-report`, `test-setup`, `test-helpers`, `test-evidence-review`, `test-flakiness`, `regression-suite`, `smoke-check`, `soak-test`, `code-review`, `balance-check`, `perf-profile` |
| **Bugs & fixes** | `bug-report`, `bug-triage`, `hotfix`, `day-one-patch`, `patch-notes`, `tech-debt` |
| **Release** | `launch-checklist`, `release-checklist`, `changelog`, `write-changelog`, `localize`, `security-audit`, `retrospective` |
| **Team specialists** | `team-audio`, `team-combat`, `team-level`, `team-live-ops`, `team-narrative`, `team-polish`, `team-qa`, `team-release`, `team-ui` |
| **Meta** | `skill-improve`, `skill-test` |

---

## Claude Code's own commands

Not part of this suite, but you'll use them constantly.

| Command | What it does |
|---|---|
| `/skills` | Lists the skills available in this session |
| `/reload-skills` | Refreshes after you add or change a skill |
| `/mcp` | Shows MCP server status, and reconnects a dropped one |
| `/plugin` | Manages plugins |

See the [official documentation](https://code.claude.com/docs/en/skills) for the rest.

---

## Commands that are easy to confuse

| You might type | You probably want | Why |
|---|---|---|
| `/49-game-dev` for a new game | `/start-game-dev` | The router handles the two-step setup for you. The direct command still works |
| `deep-research` | `/anthropic-skills:deep-research` | The bare key doesn't resolve |
| `/start` outside a game folder | `/start-game-dev` | `/start` is CCGS and project-scope. Different command entirely |
| `/security-audit` | `/threatlens` | `security-audit` is a CCGS template skill; ThreatLens is the universal agent with a per-project profile and seven specialists |
| `/ai-gamedev-workflow` for a folder | `/49-game-dev new <name>` | The workflow skill decides; the workspace skill creates |
| `/log-session` outside a project | — | It needs a project to write `learning_docs/` into |

---

## Conventions

- **Quote names with spaces:** `/49-game-dev move "Lantern Hollow" Paused`
- **Arguments are optional** unless the table says otherwise; a command with none usually asks
- **An explicit slash command always wins** over automatic triggering
- **Project-scope commands need the right working directory.** Not the games root, not the template — the game folder itself

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-01.*
