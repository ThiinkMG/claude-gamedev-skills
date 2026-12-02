# The `legal-*` suite — nine legal workflow skills

> **In one sentence:** Nine related skills covering contract review, NDA triage, compliance checks, risk assessment and e-signature routing — grouped here because they share a purpose and you install them together.

| | |
|---|---|
| **Slash commands** | `/legal-brief`, `/legal-compliance-check`, `/legal-response`, `/legal-review-contract`, `/legal-risk-assessment`, `/legal-signature-request`, `/legal-triage-nda`, `/legal-vendor-check`, `/legal-meeting-briefing` |
| **Arguments** | Vary per skill |
| **Lives at** | One folder per skill, e.g. `~/.claude/skills/legal-triage-nda/SKILL.md` |
| **Scope** | Personal, and copied to the games root as universal agents |
| **Difficulty** | Intermediate |
| **Needs** | Several expect connected systems (document storage, CRM, e-signature). ⚠️ **Not legal advice** |

---

## ⚠️ Read this first

**These skills are workflow tooling, not a lawyer.** They help you triage, organise, draft and route legal work. They do not give you legal advice, and nothing they output should be treated as a substitute for a qualified professional. Several have **escalation checks built in** precisely because some situations must not be handled by a template — when one tells you to escalate, escalate.

For game development specifically, the things most likely to need a real lawyer are: publisher contracts, revenue-share agreements, engine and asset licence compliance, privacy obligations if your game collects any data, and anything involving a minor's data.

---

## 1. Overview and how it works

This is one page covering nine skills, because they are a set: installed together, used in the same situations, and individually too small to need a page each.

| Skill | What it does |
|---|---|
| `legal-triage-nda` | Rapidly triages an incoming NDA and classifies it **GREEN** (standard approval), **YELLOW** (counsel review) or **RED** (full legal review) |
| `legal-review-contract` | Reviews a contract against your organisation's negotiation playbook — flags deviations, generates redlines, gives business-impact analysis |
| `legal-risk-assessment` | Classifies legal risk on a severity-by-likelihood framework with escalation criteria |
| `legal-compliance-check` | Checks a proposed action, feature or initiative against applicable regulations and required approvals |
| `legal-response` | Generates a response to a common legal inquiry from configured templates, **with escalation checks** for situations that shouldn't use one |
| `legal-signature-request` | Runs a pre-signature checklist, configures signing order, and routes for e-signature |
| `legal-vendor-check` | Checks existing agreements with a vendor across connected systems, with gap analysis |
| `legal-brief` | Contextual briefings — daily summary, topic research, or incident response |
| `legal-meeting-briefing` | Prepares briefings for meetings with legal relevance and tracks resulting action items |

The pattern across all nine is **triage and route**, not decide. They sort what's routine from what needs a human, prepare the material, and tell you when to stop.

## 2. When to use (and when not to)

**Use them when**

- A publisher or platform sends you an NDA or a contract.
- You want to know whether a feature creates a compliance obligation.
- You need to classify a risk consistently rather than by gut feel.
- You're routing a document for signature and want a checklist first.
- You need to know what agreements you already have with a vendor.

**Don't use them when**

- **You need actual legal advice.** Get a lawyer. These prepare and triage; they don't advise.
- **The matter is already RED.** If triage says full legal review, that's the answer — don't work around it.
- **You want asset-licence checking inside a codebase** — [`threatlens`](threatlens.md) covers dependency and licence risk in code, which is a different problem from contract review.

## 3. Triggers and slash commands

| Skill | Slash command | Typical trigger |
|---|---|---|
| NDA triage | `/legal-triage-nda` | An incoming NDA |
| Contract review | `/legal-review-contract` | A contract to review against a playbook |
| Risk assessment | `/legal-risk-assessment` | Evaluating contract or business risk |
| Compliance check | `/legal-compliance-check` | A proposed feature or initiative |
| Response drafting | `/legal-response` | A common legal inquiry |
| Signature routing | `/legal-signature-request` | A document ready for execution |
| Vendor check | `/legal-vendor-check` | Checking a vendor's agreement status |
| Briefing | `/legal-brief` | Starting the day, topic research, or an incident |
| Meeting briefing | `/legal-meeting-briefing` | Preparing for a negotiation or legally relevant meeting |

## 4. Setup steps

1. **Install all nine** as separate skill folders:

   ```powershell
   mkdir -p ~/.claude/skills/legal-triage-nda
   ```

   Repeat per skill. They originate from the Anthropic legal plugin, so installing that plugin is the simpler route where available.

2. **Confirm they're visible:**

   ```powershell
   /skills
   ```

   You should see nine entries prefixed `legal-`.

3. **Connect the systems the ones you'll use expect.** Several reference connected systems — document storage, CRM, email, e-signature. ⚠️ **A connector that needs authorising will not work until you authorise it**, and the skill will say so rather than inventing a result.

4. **Configure your playbook and templates.** `legal-review-contract` reviews against *your organisation's* negotiation playbook, and `legal-response` uses *your* configured templates. Without those, both are generic.

5. **Optional — install as universal agents** at the games root via `/49-game-dev check`, where they are copied as `legal-*`.

**Check it worked:** run `/legal-triage-nda` against a sample NDA. You should get a GREEN/YELLOW/RED classification with reasons.

## 5. Inputs the user should prepare beforehand

- [ ] **The document itself**, in a readable format.
- [ ] **Your negotiation playbook**, for contract review. Without it there's no baseline to flag deviations against.
- [ ] **Your response templates**, for `legal-response`.
- [ ] **Connected systems authorised**, for vendor checks and signature routing.
- [ ] **Your risk tolerance and escalation criteria** — who decides what, at what severity.
- [ ] **Jurisdiction**, which changes which regulations apply.

## 6. Use cases

### "A publisher sent me an NDA"
`legal-triage-nda` classifies it GREEN, YELLOW or RED. The useful outcome is usually discovering it's standard — or discovering quickly that it isn't.

### "Is this revenue-share contract reasonable?"
`legal-review-contract` flags deviations from your playbook and gives business-impact analysis. ⚠️ Then take it to a lawyer — for a publisher deal, this prepares the conversation, it doesn't replace it.

### "Does this feature create an obligation?"
`legal-compliance-check`. Relevant to game development more often than people expect: analytics, crash reporting, leaderboards, any user accounts, and anything touching a minor's data.

### "What agreements do we already have with this vendor?"
`legal-vendor-check` across connected systems, with gap analysis.

### "This needs signing by three people in order"
`legal-signature-request` runs a pre-signature checklist and configures the signing order.

### "I have a negotiation tomorrow"
`legal-meeting-briefing` prepares the briefing and tracks the resulting action items.

## 7. Step-by-step how-to

Using NDA triage as the representative example:

1. **Run the skill** with the document: `/legal-triage-nda`.
2. **It classifies** GREEN, YELLOW or RED with reasons.
3. **Follow the classification.** GREEN means standard approval. YELLOW means counsel review. RED means full legal review — and that is the answer, not a suggestion.
4. **For deeper review**, hand off to `/legal-review-contract` against your playbook.
5. **Assess the risk** with `/legal-risk-assessment` on a severity-by-likelihood basis, so it's recorded consistently rather than by feel.
6. **Route for signature** with `/legal-signature-request` once it's actually agreed.

**You're done when:** the document is classified, its risks are recorded, and either it's routed for signature or it's with a human who should see it.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — triage, then review, then assess, then route | Always | Low, and triage often means you can stop early |
| **One-shot** — full review of everything regardless | Never | You spend a full review on a document that triage would have cleared in a minute — or worse, you route something for signature that needed counsel |

**Recommended here: incremental, triage first.** The whole point of triage is to find out how much work is warranted. Running a full review on every document wastes the effort and, more seriously, blurs the line that the escalation checks exist to protect.

## 9. Best prompting tips

- **Give the actual document**, not a summary. Terms turn on exact wording.
- **State your jurisdiction.** It changes which regulations apply.
- **Point at your playbook** for contract review, or you'll get generic output.
- **Say who the counterparty is and what the relationship is.** A publisher NDA and a contractor NDA are triaged differently.
- **Take escalation seriously.** When it says counsel review, that's the output working correctly.
- **Never ask it to overrule its own escalation check.** That is the one guardrail in this suite you should not route around.

### Example prompts

**Triaging an incoming NDA**
```text
/legal-triage-nda

A mobile publisher sent this mutual NDA ahead of a pitch meeting. I'm a solo
developer, UK-based. Classify it and tell me specifically whether anything in it
would restrict me from pitching the same game elsewhere.
```

**Preparing for a publisher conversation**
```text
/legal-review-contract

This is a revenue-share offer from a publisher for a game that isn't finished.
I have no playbook — treat standard indie publishing terms as the baseline and
tell me which clauses deviate from that. Flag anything about IP ownership,
sequel rights or termination, and be clear about what I should ask a lawyer.
```

**Checking a feature before building it**
```text
/legal-compliance-check

I want to add an online leaderboard showing player display names and scores.
Some players will be under 13. UK and EU players. What obligations does this
create, and what would I need in place before shipping it?
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Triage tells you how much work is actually warranted | Nine skills to install and keep track of |
| Escalation checks built in, so templates don't get misused | Several need connected systems to be useful |
| Consistent risk classification rather than gut feel | Only as good as your configured playbook and templates |
| Prepares a lawyer conversation efficiently | ⚠️ **Not legal advice** — the limit is real, not a disclaimer |
| Compliance checks catch obligations before you build | Jurisdiction-sensitive; verify currency |

## 11. Things to keep in mind

- ⚠️ **Not legal advice.** Workflow tooling. For anything consequential — a publisher deal, a revenue share, a privacy obligation — get a qualified professional.
- ⚠️ **When a skill escalates, escalate.** The escalation checks exist because some situations must not be handled from a template.
- ⚠️ **Never paste credentials or personal data into a prompt** to give context. Legal documents often contain both.
- **Connected systems need authorising.** If a connector isn't authorised, the skill cannot reach it — and it will tell you rather than inventing an answer.
- **Regulations change and vary by jurisdiction.** Treat compliance output as a starting point.
- **Asset licences are a real game-dev risk** and a different problem from contract review. One documented case had an agent pull marketplace asset packs whose terms forbid AI use — [`threatlens`](threatlens.md) covers that side.
- **Your playbook is the baseline.** No playbook, no meaningful deviation flagging.

## 12. Related videos

No video in the library covers legal workflow. One documents the adjacent risk.

| Video | Channel | Why it's relevant |
|---|---|---|
| [I Spent 12 Days Making a Game With Claude… I Almost Quit](https://www.youtube.com/watch?v=gxeMisB4J9E) | Clydiie | Documents an asset-licence failure — an agent pulled marketplace packs whose terms forbid AI use. The clearest real example of licence compliance mattering in an AI game-dev pipeline |
| [How to Make a Game With Claude Code and Publish It on Steam (Full Workflow)](https://www.youtube.com/watch?v=r2z01arn2aE) | Mr omi | Covers the commercial side of shipping — platform fees, revenue cuts, and the AI-disclosure requirement. Context for where compliance questions actually arise |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `threatlens` | Licence and dependency risk *inside code*, plus privacy-obligation review of what your endpoints expose | [threatlens](threatlens.md) |
| `anthropic-skills:deep-research` | Researching a regulation or a market properly, rather than triaging a document | [deep-research](anthropic-skills-deep-research.md) |
| `/49-game-dev` | Installs these as universal agents at the games root | [49-game-dev](49-game-dev.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
