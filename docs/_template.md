# `/<skill-name>` — <one-line plain-English purpose>

<!--
PAGE TEMPLATE — every skill/workflow page in this site uses these 13 sections, in this order,
with these exact headings. Do not add, remove, rename or reorder them.

HOW TO USE THIS FILE
1. Copy it to docs/skills/<skill-name>.md
2. Replace every <angle-bracket placeholder> and delete every HTML comment.
3. Source of truth is the skill's own SKILL.md and its supporting files. Read them. Never
   describe a feature, flag, file or trigger phrase you have not seen in the skill itself.
4. If you cannot confirm something, write "Not documented" or leave it out. Never invent.
5. Screenshots: embed them if captured, otherwise leave [SCREENSHOT: what it should show].
6. Videos: link the confirmed YouTube URL. If no URL is confirmed, cite the channel and title
   alone and never construct a link. See the citation policy in "Related videos" below.

HOUSE STYLE
- Write for someone who has never used Claude Code. Expand every acronym on first use.
- Second person ("you"), present tense, short sentences.
- Put anything a reader will type in `backticks`, exactly as they must type it.
- Prefer a table when comparing more than two things; prose otherwise.
- Never promise a result the skill cannot deliver. Say what it does, then what it does not.
-->

> **In one sentence:** <what a user gets out of this, with no jargon.>

| | |
|---|---|
| **Slash command** | `/<skill-name>` |
| **Arguments** | `<argument-hint from the frontmatter, or "None">` |
| **Lives at** | `<~/.claude/skills/<skill-name>/SKILL.md, or the project path>` |
| **Scope** | `<Personal (all your projects) | Project (this repo only) | Plugin>` |
| **Difficulty** | `<Beginner | Intermediate | Advanced>` |
| **Needs** | `<other skills, CLI tools, MCP servers, accounts — or "Nothing extra">` |

---

## 1. Overview and how it works

<!-- 2–4 short paragraphs. What problem it solves, then the mechanism in plain terms.
     If it runs a script, name the script and say what it does. If it only routes to other
     skills, say so explicitly here — readers must not expect work it never performs. -->

## 2. When to use (and when not to)

<!-- Two bulleted lists under the sub-headings below. Be concrete and symmetrical: for every
     "use it for X", the reader should be able to tell whether their case is X or not.
     The "when not to" list is the more useful of the two. Name the skill they should use
     instead, with its slash command. -->

**Use it when**

- <situation>

**Don't use it when**

- <situation> — use `</other-skill>` instead.

## 3. Triggers and slash commands

<!-- A table of every way this skill can start. Take the ambient phrases verbatim from the
     skill's `description` field — do not paraphrase them, because the exact wording is what
     the matcher sees. State clearly whether the skill also activates automatically. -->

| How it starts | Example | Notes |
|---|---|---|
| Slash command | `/<skill-name>` | Always works |
| Spoken phrase | "<verbatim phrase from the description>" | <activates automatically / routed from another skill> |

**Phrases that deliberately do *not* trigger it:** <list them, and say which skill owns them.>

## 4. Setup steps

<!-- Numbered, copy-pasteable, and verified against the official docs before you write it:
     https://code.claude.com/docs/en/skills
     Confirmed facts you may rely on:
       - Personal skills: ~/.claude/skills/<skill-name>/SKILL.md (loads in all your projects)
       - Project skills:  .claude/skills/<skill-name>/SKILL.md  (loads in that repo; commit to share)
       - Invoke with /<skill-name>, optionally with arguments
       - Claude also loads a skill automatically when its description matches
       - `/skills` lists the skills available in the session
       - `/reload-skills` refreshes after changes; no restart is normally needed, because
         Claude Code watches skill directories for file changes
     Do not state a setup fact you have not verified. Link the docs page rather than
     paraphrasing anything you are unsure of. -->

1. <step>

**Check it worked:** <the exact command to run and what the reader should see.>

## 5. Inputs the user should prepare beforehand

<!-- A checklist of what to have ready. Include decisions, not just files — a reader who has
     not decided their engine or budget will stall halfway through. Mark optional items. -->

- [ ] <input> — <why it's needed>

## 6. Use cases

<!-- 3–5 short, named scenarios. One or two sentences each. Make them recognisable
     situations ("You have a half-finished game from last month and can't remember where you
     left off"), not restatements of features. -->

### <Scenario name>
<the situation, then what this skill does about it.>

## 7. Step-by-step how-to

<!-- The main body. Numbered steps covering the most common path start to finish.
     Show what the reader types and what Claude does in response. If the skill asks
     questions, list the actual options it offers. End at a verifiable finish line. -->

1. **<Step name>** — <what to do.>

**You're done when:** <observable end state.>

## 8. Incremental build vs. one-shot — which to use

<!-- Give a recommendation, not a survey. State the trade-off in terms of cost and recovery:
     a one-shot that goes wrong is expensive and hard to unpick; an incremental run is slower
     per step but recoverable. Point at the evidence where the guide has it. -->

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** | <...> | <...> |
| **One-shot** | <...> | <...> |

**Recommended here:** <one of the two, and why in one sentence.>

## 9. Best prompting tips

<!-- 3–6 tips, then 2–3 complete example prompts in fenced code blocks. The examples must be
     copy-pasteable and realistic — full prompts, not fragments. Label what each is for. -->

- **<Tip>** — <why it helps.>

### Example prompts

**<What this one is for>**
```text
<the complete prompt>
```

## 10. Pros and cons

<!-- An honest table. If the cons column is thin, you have not used the skill enough.
     A reader who only reads this section should still get a fair picture. -->

| Pros | Cons |
|---|---|
| <...> | <...> |

## 11. Things to keep in mind

<!-- Gotchas, limits and failure modes, including anything that could cost money, lose work,
     or surprise the reader. Lead with anything destructive or billable. -->

- ⚠️ <the most important caution first>

## 12. Related videos

<!-- Only videos confirmed in VIDEO-INDEX.md. Never upload a video to GitHub; link it.
     CITATION POLICY (applies site-wide):
       - URL confirmed       → Title — Channel — URL
       - URL not confirmed   → Title — Channel *(link unconfirmed)*
       - Channel not confirmed either → Title only, marked *(source unconfirmed)*
     Never construct or guess a link. One line per video saying why it is relevant. -->

| Video | Channel | Why it's relevant |
|---|---|---|
| [<Title>](<URL>) | <Channel> | <what the reader will learn> |

## 13. Related skills

<!-- How this page's skill sits among the others. Link the sibling pages on this site.
     Say what each neighbour does differently, so a reader can self-route. -->

| Skill | What it does instead | Page |
|---|---|---|
| `</other-skill>` | <...> | [<name>](<other-page>.md) |

---

<!-- FOOTER — keep on every page, update the date.
     The ../index.md below is correct for a page in docs/skills/, which is where this
     template gets copied. It does NOT resolve from docs/_template.md itself, so ignore
     a link checker flagging it here. For a page at the docs/ root, use index.md. -->

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: <YYYY-MM-DD>.*
