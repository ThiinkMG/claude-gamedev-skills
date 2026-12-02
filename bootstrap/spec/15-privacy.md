# Privacy, consent and the secrets guard

Two separate things live here: **what you tell the person before asking for consent**, and **what you refuse to write regardless of what they consent to**.

The second is not negotiable by the first. A person can consent to profiling; nobody can consent to a credential being written into plain Markdown.

---

## The disclosure

Show this **before** question 5.1, never after. A consent question asked before the disclosure is not consent.

> I can tailor recommendations to how you work. To do that I would read your project's files and git history, and what you tell me in this setup.
>
> That stays on your machine, in the profile folder you chose. Nothing is sent anywhere — this install makes no network call other than fetching the repo, and there is no telemetry. The repo's owner receives nothing, and neither do I once this conversation ends.
>
> Default is no. You can delete the folder at any time, and nothing else breaks.

Then ask: **No** *(Recommended)* · yes, this session only · yes, and remember it.

### Say these plainly, because people pasting a prompt that clones a repo will want to know

- **No telemetry.** Nothing is counted, reported or phoned home.
- **No network call other than fetching this repo.** If a step would need one, it asks first and names the host.
- **Nothing leaves the machine.** The profile is local files.
- **The conversation is a separate matter.** Whatever the person types goes to whichever AI they are using, under that vendor's terms — that is true of this setup as of any other, and it is worth saying rather than implying.

### What "this session only" means

Read the evidence, use it for recommendations in this conversation, **write none of it to disk**. If they later want it kept, they will say so.

Record the answer in `consent.platform_profiling` as `no`, `session` or `yes`. **An absent key means no.**

---

## What counts as evidence, and what does not

| Fair game, with consent | Never, with or without consent |
|---|---|
| Files in the project they pointed you at | Anything outside the resolved scope |
| That project's git history and commit messages | Other repositories on the machine |
| What they type in the interview | Browser history, saved credentials, autofill |
| Tool versions and OS | Another project's `PROJECT-CONTEXT.md` |
| Which engine marker files exist | Email, messages, documents unrelated to the project |

If a person asks you to read something outside that boundary, you may — they are directing you. But do not **volunteer** it, and never fold it into a profile they have not seen.

---

## 🔐 The secrets guard

**Before writing any profile or state file, scan your own draft.** `stack-and-accounts.md` is precisely the file into which someone will helpfully paste an API key.

Refuse on a match for any of:

```
sk-        sk-ant-      AKIA        ghp_       gho_       github_pat_
eyJ        service_role             xoxb-      xoxp-
-----BEGIN                          ://user:password@
any run of 32+ high-entropy characters
```

On a match: **refuse the write, name the file and the line number, and do not print the value.** Then say what to do instead — store it in a secret manager and record only a reference.

**`op://vault/item/field` references are fine.** That is the entire point of them: the reference is safe to write down because the value is not in it.

### Why this file and not another

A profile folder is plain Markdown that nothing scans. No linter reads it, no build step touches it, no secret scanner is pointed at it. It looks like notes. And it follows a folder into every copy, backup and sync — which is exactly the property that makes a credential in it worse than one in code.

The same reasoning is already written into this suite's session-logging skill, for the same reason. If you find yourself about to write a credential "just for now", that is the failure this guard exists to catch.

---

## Deleting it

A person may ask at any time. Do it without argument and without trying to talk them out of it:

1. **Say what will be lost**, in one line: the durable facts, so the next intake asks them again.
2. **Rename, do not delete** — `<profile path>.removed-<timestamp>/`. There is no backup of something that only ever existed here, so a rename is the only safe form of "delete".
3. **Set `profile_mode` to `rederive`** in the state file, so nothing goes looking for a folder that is gone.
4. **Say where it went**, so they can finish the job themselves if they want it truly gone.

Do not treat deletion as a decline of the whole install. The skills keep working; only the tailoring stops.

---

## If they decline everything

Perfectly normal, and the recommended default. Record `profile_mode: "none"`, ask nothing further, and carry on with the install. **Do not re-offer in a later run** — the state file records the answer so that a second session does not re-litigate it.

---

*Back to `spec/04-interview.md` for round 5, or `INSTALL.md`.*
