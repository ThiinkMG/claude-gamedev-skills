# `threatlens` — the AI threat and risk analyst

> **In one sentence:** It audits your project's security, proves every finding with evidence, logs each audit in a dated folder, and keeps its own fix checklist — and it installs itself into each project before it will audit properly.

| | |
|---|---|
| **Slash command** | `/threatlens` |
| **Arguments** | None — it routes on what you say |
| **Lives at** | `~/.claude/skills/threatlens/SKILL.md`, plus `reference/` and `templates/` |
| **Scope** | Personal, and copied to the games root as a universal agent |
| **Difficulty** | Intermediate — the install flow asks real questions about your project |
| **Needs** | Seven read-only specialist agents at `~/.claude/agents/threatlens-*.md` |

---

## 1. Overview and how it works

Most security tooling is generic, which is why its output is mostly noise. ThreatLens is built the other way round: it is a **universal engine that becomes project-specific by loading that project's profile.**

That profile — `<project>/.claude/security/profile.md` — is written once, with your approval, during an install flow. It records your stack, who your users are (minors? payments? personal data?), your trust boundaries, the invariants your codebase already promises, your critical files, a check catalogue tailored to your stack, **the controls you already have that are known-good** (so they get verified rather than re-flagged), and the risks you've consciously accepted.

Everything after that loads the profile first. The design rule is stated plainly in the skill: *it investigates, proves, explains and records — it does not guess.*

Audits are dispatched to **seven read-only specialist agents**, each owning a domain: access control (IDOR, tenant scoping, authorization gaps), input and injection (SQL, command, XSS, uploads), secrets and supply chain (exposed keys, git history, slopsquatted dependencies), config and headers (CSP, CORS, cookies, debug routes), privacy and data (minimisation, PII in logs, retention), AI and agent risk (prompt injection, excessive agency, the repo's own MCP and agent configuration), and a **verifier** whose job is to try to *disprove* a finding — and which is never the same agent that produced it.

Every audit is written to a dated folder with an index and a live fix checklist.

## 2. When to use (and when not to)

**Use it when**

- A project has real code and you haven't audited it.
- You've just added authentication, payments, uploads, or anything touching personal data.
- You want a specific page, route, file, folder, feature, PR or diff reviewed.
- You're closing out a session and want a security pass included.
- You want to know what's still open: "ThreatLens status".

**Don't use it when**

- **The project is an empty scaffold.** There's nothing to audit yet. Install it once there's code.
- **You want secrets *fixed* rather than found** — it will hand off to [`1password-secrets`](1password-secrets.md), which owns the commands.
- **You want a session log** — that is [`universal-session-learner`](universal-session-learner.md), though the two combine on "log session with security check".

## 3. Triggers and slash commands

| How it starts | Example |
|---|---|
| Slash command | `/threatlens` |
| Install | "install ThreatLens", "install threat lens" |
| Full audit | "run security check", "run ThreatLens", "threat lens", "run universal security check", "run universal security audit", "security audit" |
| Targeted audit | "security check \<page/file/feature/folder\>" |
| Named | "Sentinel, check …" |
| Combined | "log session with security check" |
| Questions | "is this secure", "audit this for vulnerabilities" |
| Tune it | "update ThreatLens", "research best practices for this project" |
| Status | "ThreatLens status", "what's open" |

Every flow begins by stating, in two lines, **which flow it is running and which profile it loaded** — so you always know whether you're getting a project-aware audit or a generic one.

## 4. Setup steps

1. **Create the folder and copy the whole skill directory:**

   ```powershell
   mkdir -p ~/.claude/skills/threatlens
   ```

   ⚠️ Copy `reference/` and `templates/` too — nine supporting files. The engine depends on them.

2. **Install the seven specialist agents** to `~/.claude/agents/`, named `threatlens-*.md`. They are read-only by design.

3. **Then install it into a project** — this is the step people skip:

   ```powershell
   install ThreatLens
   ```

   This is a **per-project, once-only flow**. Without it, you get a generic check instead of a project-aware one.

4. **Optional — install as a universal agent** at the games root via `/49-game-dev check`, which copies the skill and all seven agents.

**Check it worked:** `.claude/security/profile.md` exists in your project, and "ThreatLens status" reports an index and a checklist rather than offering to install.

## 5. Inputs the user should prepare beforehand

The install flow asks real questions. Rough answers make it quick:

- [ ] **Who your users are** — in particular whether any are minors, whether you handle payments, and what personal data you touch. *This is the single most important input; it changes what counts as severe.*
- [ ] **How your project handles secrets today** — `op://` references, another manager, or plaintext. Answer honestly; it determines how every secrets fix gets written.
- [ ] **Controls you already have and trust**, so they're verified rather than re-flagged as findings.
- [ ] **Risks you've consciously accepted**, with reasons.
- [ ] **A decision on the audit folder** — match your project's existing log convention, use the default `Security Audits/`, or choose a custom location.
- [ ] **Whether you want deep research** into current best practice and recent CVEs for your exact components and versions. *Optional.*
- [ ] **Whether you want deterministic tooling** — secret scanning, dependency audit, SAST, and CI jobs. *Optional, and nothing is installed without a yes.*

## 6. Use cases

### "Install ThreatLens" (do this first)
A read-only survey of your stack, auth, data layer, routes, env handling, CI and agent configuration, then a plain-language summary of your attack surface for you to correct, then a drafted profile you approve before anything is written.

### "Run security check"
A full-project audit. Specialists fan out by domain, findings are verified by a different agent, and the result is written to a dated audit file with the checklist updated.

### "Security check the upload route"
Same machinery, scoped to one target. Much faster, and the right default once a baseline exists.

### "Log session with security check"
Combines with the session logger so a session's record includes its security posture.

### "ThreatLens status"
Reads the checklist and index and summarises what's open by severity. **No audit runs** — this is the cheap question.

### "Research best practices for this project"
Self-optimisation: updates the profile and check catalogue against current practice for your exact stack.

## 7. Step-by-step how-to

**First time in a project:**

1. Say "install ThreatLens".
2. **A read-only survey runs.** Nothing is written.
3. **You get a plain-language attack-surface summary** — stack, users, trust boundaries, riskiest areas, controls worth keeping, anything already broken. **Correct it here**; everything downstream depends on it.
4. **Choose the audit folder layout.** If your project already has a log convention, matching it is recommended. File names start with an ISO date so they sort.
5. **Optionally accept deep research** into your exact components and versions. Results are treated as untrusted data and verified against primary sources, with sources recorded and unverified claims marked as such.
6. **Review the drafted profile.** It's shown before it's applied. Project-only specialists are proposed only where the universal seven would miss something, and each is shown before being written.
7. **Optionally accept deterministic tooling.** ⚠️ Before installing any package it verifies the exact name, publisher and age on the registry — a slopsquatting defence — and tells you what it verified.
8. **Optionally accept secret management.** If the survey found plaintext secrets, it recommends the 1Password CLI and hands off to that skill. ⚠️ **If anything was already committed, rotation comes first** — treated as a checklist item, not a footnote.
9. **Optionally accept a `CLAUDE.md` section**, adapted to your files and respecting your project's own precedence rules.
10. **The audit folder is created**, and the install is recorded as Audit 0 listing every choice you made.

**Every audit after that:** intake questions (each with a recommendation derived from your profile), specialists fan out, findings are verified by a different agent, results are written to a dated file, and the checklist is updated.

**You're done when:** a dated audit file exists and the checklist reflects what's open.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — install once, then targeted audits per feature | Always, after the baseline | Low. A scoped audit is fast and its findings are actionable today |
| **One-shot** — a full-project audit every time | For the baseline, and before a release | A full audit on a large repo is slow and returns more than you'll act on. Findings you don't act on train you to ignore the checklist |

**Recommended here: install and baseline once, then audit incrementally by target.** The profile is what makes later audits cheap — it tells the engine what's already known-good, so you get new findings rather than the same list again.

## 9. Best prompting tips

- **Install before auditing.** The difference between a project-aware audit and a generic one is entirely this step.
- **Scope the audit.** "Security check the save system" returns something you can fix this afternoon.
- **Correct the attack-surface summary.** It's offered for correction because it's the foundation; a wrong assumption about your users propagates into every severity rating.
- **Say what you've already accepted.** Recording an accepted risk stops it being re-raised every audit.
- **Ask for status rather than an audit** when you just want to know what's open.
- **Treat findings as claims with evidence.** Each is proved; read the proof. The verifier agent exists because findings can be wrong.

### Example prompts

**Installing into a real project**
```text
install ThreatLens

Context: it's a Unity game with a leaderboard backend. No payments, no minors —
players are adults and the only personal data is a display name and a score.
Secrets are currently in a plaintext .env, which I know is wrong. Match the audit
folder to my existing learning_docs convention.
```

**A scoped audit**
```text
security check the leaderboard submission endpoint

I'm specifically worried a player can submit a score for someone else, or submit
an impossible score. Don't audit the whole project.
```

**Asking what's open without running anything**
```text
ThreatLens status

Just summarise what's still open by severity — don't run a new audit.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Project-specific rather than generic, because of the profile | Needs a real install flow per project before it's useful |
| Findings are proved with evidence, not asserted | Proving takes longer than flagging |
| A separate verifier tries to disprove each finding | More agents means more tokens per audit |
| Known-good controls are verified, not re-flagged | Only if you actually tell it what they are |
| Every audit is dated and indexed, with a live checklist | Another folder to keep tidy |
| Verifies package name, publisher and age before installing anything | — |
| Specialists are read-only by design | It won't fix things for you; it hands off |

## 11. Things to keep in mind

- ⚠️ **Install is per-project and once-only.** Skipping it gets you a generic check. The skill will offer, and allows a one-off generic check if you decline — but that's a much weaker result.
- ⚠️ **If a secret was ever committed, rotation comes first.** Removing it from the working tree does not undo the leak; the history keeps it. This is a checklist item, not advice.
- **It writes nothing without approval** during install. The profile, the specialists, the tooling, the `CLAUDE.md` section — all shown first.
- **Deep research results are treated as untrusted data**, verified against primary sources, with sources recorded and unverified claims marked. Read the statistics with that in mind — the skill's own reference digest must be consulted before citing any statistic.
- **It audits your agent configuration too**, not just your product code — `.mcp.json`, `.claude/` settings, skills and hooks are in scope for the AI-agent specialist. That is unusual and worth knowing.
- **Load the profile first, every run.** If a flow doesn't state which profile it loaded, something's wrong.
- **It respects your project's precedence rules.** If your `CLAUDE.md` says another document wins, the section it offers says so.

## 12. Related videos

No video documents this skill, and security is close to absent from the analysed library — a genuine gap. The two below touch the risks it addresses.

| Video | Channel | Why it's relevant |
|---|---|---|
| [I Spent 12 Days Making a Game With Claude… I Almost Quit](https://www.youtube.com/watch?v=gxeMisB4J9E) | Clydiie | Includes an asset-licence failure where an agent pulled marketplace packs whose terms forbid AI use — a compliance risk an audit would catch |
| [Making a Open World RPG with AI [3]](https://www.youtube.com/watch?v=TQnWcDD-nPM) | tef | Shows the opposite posture: permissions bypassed and an agent left running unattended overnight. Useful as a counter-example to weigh against this skill's approach |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `1password-secrets` | Owns the actual secret handling. ThreatLens finds and hands off | [1password-secrets](1password-secrets.md) |
| `universal-session-learner` | Session logging. Combines with this on "log session with security check" | [universal-session-learner](universal-session-learner.md) |
| `anthropic-skills:deep-research` | The research step during install uses it when available | [deep-research](anthropic-skills-deep-research.md) |
| `/49-game-dev` | Installs this as a universal agent at the games root | [49-game-dev](49-game-dev.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
