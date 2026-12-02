# Your profile

**A folder of facts about you, so you stop re-explaining yourself on every project.**

It is optional, it is local, and the recommended default is not to have one. This page explains what it is for, what it is forbidden from holding, and how to delete it.

---

## The problem it solves

Every project in this system answers the same eight questions, and starts from scratch on purpose — so that an earlier project's choices never quietly constrain a new one.

That design is right, and it has one cost: some of those questions are not about the project at all. *Which AI subscriptions do you have? Have you ever used Blender? How many hours a week do you actually get?* Those answers are the same whatever you are building, and re-typing them is pure friction.

A profile holds exactly that kind of fact, and nothing else.

---

## The boundary

| It may hold | It may not hold |
|---|---|
| What you have actually done in 3D and in code | An engine choice |
| Prior shipped work | A locked tool stack |
| Other skills — writing, audio, 2D, UI | A core loop or pitch |
| How you like to be worked with | A scope or target |
| Learning or shipping | A per-project budget |
| Which AI subscriptions and tiers you own | A genre |
| Which asset accounts you pay for | Any answer to the eight intake questions |
| Your hardware and OS | Any path inside a project |
| Whether you need licence-clean output | Any project name, or a list of your projects |
| Total budget, hours per week, long-term aim | |

**The test, if something seems ambiguous:** would this still be true if you abandoned every project you have and started something unrelated tomorrow?

- *"I own a Tripo subscription"* — still true. **Profile.**
- *"This game uses Tripo for characters"* — not true any more. **Project.**

---

## It suggests; it never decides

This matters, because it is what keeps the original design intact.

Every project's intake **still asks you every question.** A profile only lets it arrive with a sensible default, shown to you tagged `from your profile`, which you can change without any argument. Nothing is silently carried forward, and no project's context is ever read by another project.

If you have ever used a tool that remembered a preference and then quietly applied it somewhere you did not want it, that is the failure mode this rule exists to prevent.

---

## What is in the folder

```
README.md               what this is, and how to delete it
profile.json            the machine-readable subset — enums only
identity.md             name, pronouns, timezone. All optional
experience.md           what you have done, as dated evidence
goals.md                aim, intent, hours, budget, rights posture
stack-and-accounts.md   subscriptions and accounts you own
working-style.md        effort, verbosity, how you want corrections
environment.md          OS, GPU, RAM, which CLI tools exist
decisions.md            append-only log of every change
.gitignore              `*` — so it cannot be committed by accident
```

**`experience.md` records evidence, not grades.** It says *"has retopologised a generated mesh and baked its normals (said 2026-12-02)"*, never *"intermediate"*. A grade goes stale invisibly and you never agreed to it; a dated fact can be re-read and judged.

**`working-style.md` is the one that earns the folder its place.** Its contents are currently hardcoded, identically, into every project context this system generates — the one-change-test-review rule, the effort ladder, the screenshot habit. If you disagree with one of them, this is the first place you have ever been able to say so once.

---

## How it gets updated

Only when you say something durable about **yourself**. "I just finished my first retopo" updates it. "This project is Godot" does not touch it at all.

Every change is shown to you as a diff first, with where the value came from. You approve or you don't. The old file is backed up with a timestamp, and the change is logged in `decisions.md` with its reason.

**It will not infer a preference from one session.** If an AI thinks it has noticed a pattern in how you work, it has to ask rather than write — because one rushed afternoon is not a working-style preference, and a profile that is wrong in ways nobody can see is worse than no profile.

If the profile has not been touched in 90 days, you get asked once whether it is still accurate. Nothing expires.

---

## 🔐 It will never hold a credential

`stack-and-accounts.md` is exactly the file into which someone helpfully pastes an API key. So:

- The template says, at the top, account names only.
- Setup **scans its own draft before writing** and refuses on anything key-shaped, naming the line without printing the value.
- The folder gitignores itself.

If you need to record a secret, put it in a secret manager and write only a reference — `op://vault/item/field`. The reference is safe precisely because the value is not in it.

**Why this file and not another:** a profile is plain Markdown that nothing scans. No linter reads it, no build step touches it, no secret scanner is pointed at it. It looks like notes, and it follows the folder into every copy, backup and sync. That is what makes a credential here worse than one in code.

---

## Privacy

- **It stays on your machine.** Local files, nowhere else.
- **No telemetry.** Nothing is counted or reported.
- **No network call** other than fetching the repo during setup.
- **The repo's owner receives nothing.**
- **Default is no profile at all.** You are asked, with "no" recommended.

There is one thing worth saying plainly rather than implying: whatever you type goes to whichever AI you are using, under that vendor's terms. That is true of this setup as of any other conversation — the profile does not change it, and the profile itself never leaves your disk.

---

## Deleting it

Say *"delete my profile"*, or delete the folder yourself.

The folder is **renamed** to `<path>.removed-<timestamp>` rather than deleted, because there is no backup of something that only ever existed here. Setup then records that you are back to re-deriving each run.

**What you lose:** the durable facts, so the next intake asks for them again. **What keeps working:** everything else. A deleted profile is not a declined install.

---

## If you would rather not have one

Pick **"re-derive from questions and this project's files each run"** at setup. It is the recommended default. Nothing persists about you, so nothing can go stale, and you answer a few extra questions per project.

That is a perfectly good way to use this suite, and most people should start there.

---

## For the curious

| File | What it is |
|---|---|
| [`spec/10-profile.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/spec/10-profile.md) | The full specification, including the reconciliation rule |
| [`spec/15-privacy.md`](https://github.com/ThiinkMG/claude-gamedev-skills/blob/main/bootstrap/spec/15-privacy.md) | The disclosure and the secrets guard |
| [`templates/profile/`](https://github.com/ThiinkMG/claude-gamedev-skills/tree/main/bootstrap/templates/profile) | Every file it writes, before substitution |
| [`templates/agents/`](https://github.com/ThiinkMG/claude-gamedev-skills/tree/main/bootstrap/templates/agents) | The keeper agent that maintains it |

---

## What to read next

- [Install with your AI](bootstrap.md) — where the profile is offered
- [`/ai-gamedev-workflow`](skills/ai-gamedev-workflow.md) — the intake the profile pre-fills
- [Quick Setup Guide](setup.md) — the manual route

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-02.*
