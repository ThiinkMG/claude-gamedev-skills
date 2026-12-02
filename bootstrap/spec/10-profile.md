# The user profile

**A profile holds facts about the person. A project context holds decisions about a project.** Keeping those apart is the whole design, and the rest of this file exists to make the boundary impossible to misread.

Written only when round 1.3 chose `save`. Otherwise this step does not run.

---

## 🛑 The reconciliation rule

This system states four times, in four files, that projects never share state:

> *"Projects do not share state."* · *"`PROJECT-CONTEXT.md` is authoritative for its own project only. An agent working on project A must never read project B's context."* · *"Re-run the intake from scratch for every new project. Do not copy a previous answer set forward — that is exactly the 'feeling cornered' this is designed to avoid."* · *"Never inherit answers from another project."*

It also enumerates the permitted shared tier exactly once, as three things: the general guide, the video index, and the analysis cache. **A profile is a fourth tier, so the rule is amended here rather than bent.**

> ### The no-shared-state rule is about project decisions, not about the person.
>
> **The profile MAY carry:** skill and literacy evidence · prior shipped work · non-3D competencies · working-style and verbosity preferences · learning-vs-shipping intent · which LLM subscriptions and tiers they own · which asset accounts they pay for · hardware, GPU and OS · commercial-rights posture · total budget across all projects · hours available per week · long-term goal · risk tolerance.
>
> **The profile MUST NOT carry:** an engine choice · a locked tool stack · a muting map · a core loop or pitch · a scope or target · a per-project budget · a genre · any answer to the 8-question intake · any file path inside a project · any project name or list of projects.
>
> **Flow is one-way.** The intake MAY read the profile to **pre-fill and justify a recommendation**. It MUST still ask the question, show the value tagged `from your profile`, and accept a different answer without complaint. `PROJECT-CONTEXT.md` stays authoritative for its own project only, and the profile never reads it back.
>
> **"Never inherit answers from another project" is unchanged.** The profile is not another project. If a value could have come from a project, it is not profile material — it is an intake answer, and it gets asked again.

**The test, when you are unsure:** would this fact still be true if the person abandoned every project they have and started something unrelated tomorrow? If yes, it is profile material. If no, it belongs in a project context.

That test resolves the cases that look ambiguous. *"I own a Tripo subscription"* survives the hypothetical — profile. *"This game uses Tripo for characters"* does not — project.

---

## The folder

```
<profile path>/
├── README.md               what this is, how to delete it, what it must never contain
├── profile.json            the machine-readable subset: enums only
├── identity.md             who they are, timezone if offered
├── experience.md           the behavioural probe answers, as evidence given
├── goals.md                long-term aim, intent, risk tolerance, hours, total budget
├── stack-and-accounts.md   subscriptions and accounts — existence only
├── working-style.md        effort level, verbosity, how they want to be corrected
├── environment.md          OS, GPU, RAM, CLI tools found
├── decisions.md            append-only, dated, with the propagation list
└── .gitignore              `*` — the folder ignores itself if it lands in a repo
```

Write `README.md` first. Someone will find this folder in six months with no memory of agreeing to it, and the first file they open should explain itself.

### Two files worth explaining

**`experience.md` records evidence, not grades.** Write *"has retopologised a generated mesh and baked its normals (said 2026-12-02)"*, never *"intermediate"*. A grade is an inference that goes stale invisibly and that the person never actually agreed to. Evidence with a date can be re-read and judged later.

**`working-style.md` is the one that earns its keep.** Its content is currently hardcoded, identically, into every project context this system generates — the one-change-test-review rule, the effort ladder, the screenshot habit. If the person disagrees with one of those, there has never been anywhere to say so once. Now there is.

**`profile.json` holds enums only.** No prose, no secrets, no paths into any project. It exists so a tool can read the profile without parsing Markdown; anything that needs a sentence belongs in the `.md` files.

---

## The update protocol

1. **Only an explicit statement about the *person* updates the profile.** *"I just finished my first retopo"* → `experience.md`. *"This project is Godot"* → **touches nothing here.** That is a project fact, and the test above says so.
2. **Propose, card, write** — the same contract as the install. Show old → new with provenance, one save question, `.bak-<timestamp>` rename, read back and verify.
3. **Append to `decisions.md` on every accepted change**, with the date, what changed, who asked, and which files it propagated to.
4. **Propagation is outward-only and named.** When a profile value changes, list which project files *would* change and ask once. **Never silently edit a `PROJECT-CONTEXT.md`** — and never read one to decide what to change.
5. **Staleness asks, it does not expire.** If `updated` is more than 90 days old, ask one question: *"Still accurate?"* with `Yes` / `Let's review it`. Nothing expires, nothing is re-interviewed unasked.
6. **Never infer a durable fact from a single session's behaviour.** One rushed decision is not a working-style preference. If you think you have noticed a pattern, say so and ask — do not write it.

---

## The keeper agent

Written from `templates/agents/gamedev-profile-keeper.md.tmpl`, only if the person wants it.

Per the only precedent for an agent a skill writes, its frontmatter declares **`name` and `description` only** — it inherits tool access rather than narrowing it — and records provenance in the body's first heading:

```
# Profile Keeper (generated by claude-gamedev-skills bootstrap v<version> on <date>)
```

⚠️ **Agents use a different frontmatter key set from skills.** An agent uses `tools:`, never `allowed-tools:`. Getting this wrong produces an agent that loads and then cannot do anything, and it is the single easiest mistake here — which is why CI fails the build on it.

On regeneration, **keep the existing filename and frontmatter `name`** and merge into the body. Other files, scheduled tasks and the person's own habits refer to that name.

---

## What the profile is not

- **Not a memory of the conversation.** It holds durable facts, not what was discussed.
- **Not a place for credentials.** See `spec/15-privacy.md`; the pre-write scan refuses them.
- **Not a substitute for the intake.** Every project still answers all eight questions.
- **Not shared with anyone.** It stays on the person's disk. This install sends nothing anywhere.
- **Not required.** `rederive` is the recommended default, and a person who picks it loses nothing except having to re-state who they are.

---

*Next: `spec/15-privacy.md`. Back to `INSTALL.md`.*
