# `universal-session-learner` — never repeat a mistake, never lose context

> **In one sentence:** It writes down what you learned and where you stopped, so the next session picks up in under five minutes and the same mistake doesn't happen twice.

| | |
|---|---|
| **Slash command** | `/universal-session-learner`, plus `/log-session`, `/save-and-close`, `/resume`, `/learn`, `/remember`, `/log-error`, `/fetch-lessons`, `/context`, `/constraints`, `/self-repair`, `/diagnose` |
| **Arguments** | None — it routes on what you say |
| **Lives at** | `~/.claude/skills/universal-session-learner/SKILL.md` |
| **Scope** | Personal, and copied to the games root as a universal agent |
| **Difficulty** | Beginner |
| **Needs** | `git` for its secrets pass. Nothing else |

---

## 1. Overview and how it works

Two jobs that share one memory: **learnings** and **session logs**.

A learning is a mistake you don't want to repeat, written as a rule. A session log is where you stopped, written so you can resume. These are deliberately one skill rather than two, because they constantly reference each other — a session log should link the learnings it produced, and a new session should open by loading the relevant learnings. Split across two skills, that handoff gets dropped.

Everything lands in a `learning_docs/` folder, organised by month, with an `INDEX.md` for each half so anything is findable in under thirty seconds:

```
learning_docs/
├── Context_Learning/
│   ├── December 2026/
│   │   └── 2026-12-01_Context_Session_1.md
│   └── INDEX.md
└── Sessions/
    ├── December 2026/
    │   └── 2026-12-01_Session_1.md
    └── INDEX.md
```

**The key idea is that a learning is only worth writing if it gets checked *before* similar work starts.** The skill is built to auto-trigger at the start of an implementation task, not just when you ask it to remember something.

Every session log opens with a **Quick Resume** block — blocking issues, active file, last action, branch, run command — because the measure of a good log is whether someone can be productive again in under five minutes from that block alone.

## 2. When to use (and when not to)

**Use it when**

- You're stopping for the day, or finishing a milestone.
- You hit an error, solved it, and don't want to solve it again.
- You're starting work in an area that has bitten you before.
- The same thing has failed twice and you need to work out why.
- You're resuming and can't remember where you were.

**Don't use it when**

- **You want to remember something about yourself or your preferences across all projects** — that is Claude's own memory, not this. This skill records project learnings and session state.
- **You want a security audit** — that is [`threatlens`](threatlens.md), though this skill can invoke a security pass as part of logging.
- **The work was trivial.** A one-line fix doesn't need a session log. Logs that record nothing make the index harder to search.

## 3. Triggers and slash commands

| Intent | Slash commands | Spoken phrases |
|---|---|---|
| **Log a learning** | `/learn`, `/remember`, `/log-error` | "remember this", "log this error", "don't repeat this", "I don't want to see this error again" |
| **Fetch learnings** | `/fetch-lessons`, `/context`, `/constraints` | "what have we learned about X", "any past issues with X", "check for constraints before we start" |
| **Self-diagnose** | `/self-repair`, `/diagnose` | "why did that fail", "debug yourself", "you keep making the same mistake", "check your assumptions" |
| **Log or resume a session** | `/log-session`, `/save-and-close`, `/resume` | "log session", "document this", "save progress", "wrap up", "done for now", "where were we", "continue from last session", "pick up where we left off" |

**It also auto-triggers**, without being asked: when a build error is hit and resolved; when you correct an assumption Claude made; when the *same* error happens twice (then it's marked Critical); when a workaround is implemented; when an API returns something unexpected; at the start of an implementation task, to fetch constraints; and when you signal you're stopping.

## 4. Setup steps

1. **Create the folder and add `SKILL.md`:**

   ```powershell
   mkdir -p ~/.claude/skills/universal-session-learner
   ```

2. **Nothing else.** The skill creates `learning_docs/` and its subfolders automatically on first use. There is no configuration file and no initialisation step.

3. **Optional — install it as a universal agent** at your games root, so every game inherits it, via `/49-game-dev check`. It is copied to `<root>/.claude/universal/skills/` and listed in the root `CLAUDE.md`. Because Claude Code loads parent-folder `CLAUDE.md` files, one install at the root covers every game beneath it.

**Check it worked:** type "log session" at the end of some real work. You should get a `learning_docs/Sessions/<Month Year>/` file and a path reported back to you.

## 5. Inputs the user should prepare beforehand

Nothing. That is the point — a logging tool that needs preparation doesn't get used.

Two things improve the output if you have them:

- [ ] **A sense of what you actually changed.** It reads the repository, but your framing of *why* is the part it can't derive.
- [ ] **Any decision you made and rejected alternatives for.** The log has a Key Decisions section, and "what we decided not to do, and why" is the part that saves future-you the most time.

## 6. Use cases

### "Done for now"
Writes the session log, self-scores it, updates the index, runs a secrets pass, and reports the path. Next session you read the Quick Resume block and keep going.

### "You keep making the same mistake"
Triggers self-diagnosis. It stops rather than retrying, reviews the last ten to fifteen actions, finds the divergence point — a hallucinated path, a wrong library assumption, an ignored instruction — logs it as **Critical**, and states the correction out loud.

### "Check for constraints before we start"
Scans the learning index, filters by task category plus anything from the last seven days, checks whether files in scope are flagged as problem areas, and states the constraints explicitly before touching anything.

### "Remember this"
Checks for duplicates first, finds the root cause rather than just the symptom, writes the learning as an actionable rule starting "Always…" or "Never…", and files it by category and severity.

### "Where were we?"
Finds the most recent session log and surfaces its Quick Resume block.

## 7. Step-by-step how-to

**Logging a session:**

1. Say "log session" (or `/log-session`).
2. **Unlogged learnings are swept up first.** Anything from this session that should have been a learning gets written before the log is generated, so the log can link to them.
3. **The log is generated** — Quick Resume, todo list by priority, accomplishments, key decisions with rejected alternatives, code changes, issues and solutions, learnings, knowledge gaps, and notes for next session.
4. **It self-scores**, on five measures: time-to-productive, completeness, Quick Resume quality, searchability, and secret-safety. Below 4 out of 5 and it fills the gaps before finishing.
5. **The index is updated** so the session is findable.
6. **A secrets pass runs** — see *Things to keep in mind*.
7. **The path is reported** so you don't have to hunt for it.

**Fetching context at the start of work:**

1. Say "check for constraints" — or just start an implementation task, which auto-triggers it.
2. It reports critical constraints, relevant patterns, known pitfalls, problem areas in scope, and how the project provisions secrets.
3. It states explicitly how many constraints it will apply before proceeding.

**You're done when:** the log's path is reported and its self-score is 4 or better.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — log learnings as they happen, then one session log at the end | Always | Low |
| **One-shot** — reconstruct everything at the end of a long session | When you forgot to log as you went | High. Detail is already gone, especially the exact error text and the alternatives you rejected |

**Recommended here: incremental.** The skill's auto-triggers are designed for this — a learning logged at the moment the error is fresh contains the exact message and the actual fix. Reconstructed later, it becomes a vague note that won't match anything next time you search. If a session is about to be compacted, log before it happens, not after.

## 9. Best prompting tips

- **Say "log session" before you think you need to**, especially before a long context gets compacted. Reconstruction loses the specifics.
- **Mention what you rejected.** "We went with X instead of Y because Z" is worth more than a list of what you built.
- **Name the area when fetching.** "What have we learned about the asset pipeline" filters better than "any constraints?".
- **Use "you keep making the same mistake" when it's true.** It triggers a genuine diagnostic pass rather than another retry.
- **Say when a log is thin.** It self-scores, but you're the judge of whether the Quick Resume would actually get you going.
- **Don't paste an error containing a token.** Redact it first — see below.

### Example prompts

**Closing out a real session**
```text
log session

Context for the log: I decided to keep the asset pipeline synchronous even
though async would be faster, because the debugging cost wasn't worth it at this
scale — record that and the reason. I'm mid-way through the inventory UI, and the
save system is untested. Nothing is committed.
```

**Checking constraints before starting**
```text
/constraints

I'm about to change how the game loads character meshes at runtime. What have we
learned about the asset pipeline, and is anything in that area flagged as a
problem?
```

**Forcing a diagnostic**
```text
/self-repair

That's the third time the same import has failed and you've tried a slightly
different path each time. Stop and work out what assumption is wrong, then log it
as Critical before trying anything else.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Learnings get checked *before* similar work, not just filed away | Only as good as its triggers firing — a learning never fetched is wasted |
| Quick Resume genuinely restores context fast | Needs real content; a log of a trivial session is noise |
| Self-scores and fills its own gaps | Self-scoring is a judgement, not a guarantee |
| Learnings and sessions cross-link, so neither half drifts | Two directory trees and two indexes to keep tidy |
| Creates its own structure, zero configuration | `learning_docs/` is committed markdown, which makes it a real leak path |
| Includes a secrets scan on every log | — |

## 11. Things to keep in mind

- ⚠️ **`learning_docs/` is committed markdown, and that makes it the single most-missed leak path in a project** — precisely because it looks like notes rather than code. Nothing scans it and no build step catches it, and it follows the repo into every clone and fork.
- ⚠️ **Never let a credential value into a learning file, a session log, an index, or a pasted error.** That includes API keys, tokens, connection strings with passwords, webhook secrets, signing keys and session cookies. Record the **reference** (`op://vault/item/field`), never the value. If a value already made it into a committed doc, **the secret is leaked — say so and rotate it.** Deleting the line does not undo it, because the history keeps it.
- **The skill scans its own drafts** for key-like patterns before writing, and redacts to the first four characters. A log that fails the secret-safety check is not considered done, whatever else it scores.
- **The secrets pass respects a mute.** If you've asked it to stop reminding you about 1Password, it says nothing. Muting silences the *offer* — never the scan-and-redact.
- **It never asks you to paste a credential into chat.**
- **Logs are only useful if resumed from.** If you never log, `resume` falls back to recent commits and uncommitted changes, which is much thinner.
- **Duplicate learnings are checked for**, but the check is a search — near-duplicates with different wording can slip through.

## 12. Related videos

No video documents this skill. These cover the practices it exists to support — in particular that context management is the central skill of long AI projects, not an afterthought.

| Video | Channel | Why it's relevant |
|---|---|---|
| [This Is How I Actually Make Games With AI — My Setup](https://www.youtube.com/watch?v=czsNiALTgWQ) | Stefan 3D AI | Scoped sessions per area of work, and the clean-state handoff technique that stops a long conversation rotting |
| [This Game Was Built Only With AI in 11 Weeks](https://www.youtube.com/watch?v=6a5VLKPlJRo) | Stefan 3D AI | The strongest evidence for this way of working: an 11-week, ~160,000-line shipped game run on eleven standing sessions, one per subsystem |
| [I Spent 12 Days Making a Game With Claude… I Almost Quit](https://www.youtube.com/watch?v=gxeMisB4J9E) | Clydiie | What happens without discipline — one agent allowed to change several systems at once produced 24+ overlapping bugs and nearly ended the project |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `threatlens` | Security auditing. This skill can run a security pass as part of logging, then hands off | [threatlens](threatlens.md) |
| `1password-secrets` | Owns the actual secret handling. This skill only ever records the reference | [1password-secrets](1password-secrets.md) |
| `/49-game-dev` | Its `resume` workflow reads the session logs this skill writes | [49-game-dev](49-game-dev.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
