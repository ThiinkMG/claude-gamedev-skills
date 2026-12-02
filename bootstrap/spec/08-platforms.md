# Platform tiers

**One flow, four outcomes.** Steps 1–9 are identical everywhere. Only the artifacts written and the degrade sentence differ.

The tier is decided once, at question 1.2, from `FOUND` evidence — never guessed from the person's phrasing.

> **Say the degrade sentence out loud before the plan card**, not after. A person who learns at the end that they got less than the documentation describes has been misled, even if nothing was untrue.

---

## Tier 1 — Claude Code

**Evidence:** `~/.claude/` exists, or `$CLAUDE_PROJECT_DIR` is set, or the person says so.

| Writes | Where |
|---|---|
| Three skills | `{{SKILLS_DIR}}/<name>/SKILL.md` + `49-game-dev/scripts/studio.py` |
| State | `.claude/gamedev/config.json` |
| Knowledge | `{{KNOWLEDGE_ROOT}}/`, if wanted |
| Profile | `{{PROFILE_PATH}}/`, if wanted |
| A `CLAUDE.md` block | Between managed markers — see below |

**Invocation:** `/start-game-dev`, `/49-game-dev`, `/ai-gamedev-workflow`. Verify with `/skills`; refresh with `/reload-skills`. No restart is normally needed, because Claude Code watches skill directories.

**Degrade: none.** *"Everything in the documentation works here."*

### The CLAUDE.md block

Only with permission, and only between markers:

```
<!-- GAMEDEV-SKILLS:START (managed by the bootstrap; edit via the installer) -->
...
<!-- GAMEDEV-SKILLS:END -->
```

Replace only between the markers. If the file exists without them, append the block. **If the file has content you did not write, never rewrite outside the markers** — and if the project's own `CLAUDE.md` states precedence rules, respect them and say so in the block.

---

## Tier 2 — Cursor and Windsurf

**Evidence:** `.cursor/` or `.windsurf/` found, or the person says so.

| Writes | Where |
|---|---|
| A rules file | `.cursor/rules/gamedev.mdc` or `.windsurf/rules/gamedev.md` |
| State | `.claude/gamedev/config.json` (same shape; the folder name is just a convention) |
| Profile, knowledge | As tier 1 |
| `studio.py` | Copied somewhere runnable, and the command given |

The rules file carries the router's decision logic and the three skills' instructions inlined as reference sections — because these tools have no skills concept to install into.

**Degrade, said before the card:**

> You get the decision logic and the full intake. You do **not** get `/start-game-dev` as a command — say "start game dev" in chat instead. The universal agents are a Claude Code concept with no equivalent here, so those features are off. `studio.py` still runs from your terminal.

---

## Tier 3 — Antigravity and other agentic editors

**Evidence:** an agentic editor the person names, with filesystem access, that is not tier 1 or 2.

| Writes | Where |
|---|---|
| A managed block | `AGENTS.md` at the project root, between the same markers as tier 1 |
| State, profile, knowledge, `studio.py` | As tier 2 |

**Degrade:**

> Conventions here are still settling, so I write `AGENTS.md`, which most agentic tools read. If yours reads a different file, tell me its name and I will write there instead — **I will not guess.** No slash commands, and no universal agents.

That last clause matters: guessing a config filename produces a file nobody reads, which looks like a working install and is not.

---

## Tier 4 — web chat, no filesystem

**Evidence:** no write access, or no shell. ChatGPT, Gemini, Claude.ai without a connected filesystem.

**Writes nothing. Nothing at all.**

Run the whole interview anyway — rounds 1 through 5 — and then emit the paste kit from `templates/platform/webchat/PASTE-KIT.md.tmpl`: their answers, the derived stack, the three skills as fenced blocks, a `PROJECT-CONTEXT.md` body, and the profile files if they chose one.

**Degrade, said first, before any question:**

> I cannot write files here, so **nothing will be installed.** I will still run the setup and then hand you everything I would have written, as files you can save yourself. Your answers are recorded in it, so if you re-run this in Claude Code later you will not have to give them twice.

**Lead the output with "nothing was installed."** Then emit the single most useful artifact first and offer the rest, rather than a wall of text nobody saves.

---

## Tier 5 — non-interactive

Not a platform; a mode. CI, a scheduled run, a subagent — anywhere nobody can answer.

See the non-interactive rules in `INSTALL.md` and `spec/05-plan-card.md`. In short: list the unasked questions, take the recommendations, mark them `assumed`, **stop at the card** unless `GAMEDEV_BOOTSTRAP_YES=1` is set.

---

## When evidence conflicts

If the person picks a tier the survey contradicts — "Claude Code" when `~/.claude/` is `ABSENT` — say what you found, once, and ask again:

> I did not find `~/.claude/` on this machine. Is Claude Code installed somewhere else, or did you mean a different tool?

Do not silently install into a directory that does not exist, and do not silently override their answer with your evidence. Ask.

---

*Back to `INSTALL.md`.*
