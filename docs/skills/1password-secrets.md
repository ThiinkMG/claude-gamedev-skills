# `1password-secrets` — keep credentials out of your repo

> **In one sentence:** It makes sure a secret's *value* never lands on disk, in a repo, in a log or in chat — what lands there is a reference, resolved the moment a process needs it.

| | |
|---|---|
| **Slash command** | `/1password-secrets` |
| **Arguments** | None — it asks which track and which vault first |
| **Lives at** | `~/.claude/skills/1password-secrets/SKILL.md`, plus `references/` |
| **Scope** | Personal, and copied to the games root as a universal agent |
| **Difficulty** | Intermediate |
| **Needs** | The `op` CLI, and the 1Password desktop app unlocked for CLI integration |

---

## 1. Overview and how it works

One rule, stated plainly in the skill: **a secret's value never lands on disk, in a repo, in a log, in a session note, or in chat.** What lands there is a reference — `op://vault/item/field` — resolved at the moment a process needs it and never written down.

In practice that means a committed `.env.op` file containing references rather than values, your run commands wrapped in `op run --env-file=.env.op -- <command>`, and the resolved output gitignored and untracked.

The skill covers **two tracks**, which is why it always asks which one you mean before its first write:

| Track | What it holds |
|---|---|
| **Development** | Project API keys, tokens, database URLs, webhook secrets, signing keys, `.env` files, CI secrets |
| **Personal** | Your own logins, Wi-Fi passwords, licence keys, recovery codes, secure notes in your `Personal` vault |

It remembers your choice per project in `.claude/1password/config.json`, so it only asks once.

**It never asks you to paste a credential into chat.** Either it generates the value, or you store it in 1Password yourself and it records only the reference.

## 2. When to use (and when not to)

**Use it when**

- You're starting a project that will hold any credential.
- You're about to create or edit a `.env`, a config file holding credentials, or a CI secret.
- You're replacing a hardcoded credential, or rotating a key.
- A key is already in your repo and you need to deal with it.
- You're signing in to a third-party CLI — GitHub, Vercel, npm, OpenAI, Stripe, Terraform, AWS.
- You want one of your own logins, or a generated password.

**Don't use it when**

- **Nothing in the project holds a credential.** A single-player prototype with no network needs nothing. Creating empty secrets ceremony is a waste — `/49-game-dev` deliberately skips this step for such projects.
- **You want to find exposed secrets across a codebase** — that is [`threatlens`](threatlens.md), which then hands off here for the fix.

## 3. Triggers and slash commands

| How it starts | Example |
|---|---|
| Slash command | `/1password-secrets` |
| Spoken phrase | "Run 1Password", "save passwords", "save this password/key/token", "add my API key", "store this secret", "set up 1Password", "where do I put this secret", "set up .env", "secrets management", "stop committing secrets", "my key is in the repo", "op run", "op://", "secret reference", "service account", "generate a password", "what's my login for \<site\>", "do I have an account for \<site\>" |

**It also activates automatically** when you start a new project, wire secrets into local dev, builds, tests or CI/CD, replace a hardcoded credential, rotate a key, template a config file, or sign in to a third-party CLI. It runs a secrets pass during "log session" — which you can mute.

**It should be consulted before** creating or editing any `.env`, any config file holding credentials, or any CI secret — and before asking you for a credential value at all.

**Five flows:** set up a project · save a credential · session log with secrets pass · status · personal lookup.

## 4. Setup steps

1. **Install the `op` CLI:**

   ```powershell
   winget install --id AgileBits.1Password.CLI --exact
   ```

2. **Enable CLI integration in the 1Password desktop app.** The CLI authenticates through the desktop app, which must be installed and unlocked. This is what gives you one biometric prompt instead of a password.

3. **Create the skill folder and copy the whole directory** — `SKILL.md` plus `references/`:

   ```powershell
   mkdir -p ~/.claude/skills/1password-secrets
   ```

4. **Verify the CLI can see your vaults:**

   ```powershell
   op vault list
   ```

5. **Set up a project** by saying "set up 1Password". ⚠️ **It asks which vault first** — a vault for this one project, or a shared development vault — and records the answer so it never asks again.

**Check it worked:** your project has a committed `.env.op` containing `op://` references and no values, your `.gitignore` covers the resolved file, and `op run --env-file=.env.op -- <your command>` runs.

## 5. Inputs the user should prepare beforehand

- [ ] **A 1Password account** with the desktop app installed and unlocked.
- [ ] **A decision on vault scope** — a dedicated vault per project, or one shared development vault. *It will ask, and recommend; having a view saves a round trip.*
- [ ] **A list of what the project actually needs** — which API keys, tokens or URLs. Names only; never values.
- [ ] **Honesty about what's already committed.** ⚠️ If a key is already in git history, say so. Rotation comes first and there is no way around it.
- [ ] **Your CI platform**, if you want CI secrets wired. A vault-scoped service-account token is the mechanism.

**Do not prepare:** the credential values themselves. You will not be asked for them in chat.

## 6. Use cases

### "Set up .env for this project"
Asks which vault, then writes a committed `.env.op` of references, the `.gitignore` block, and run commands wrapped in `op run`.

### "My key is in the repo"
The one with real urgency. Rotation first — the old value is compromised the moment it was committed, and deleting the line doesn't undo it because the history keeps it. Then references, then gitignore.

### "Store this API key"
Saves it to the chosen vault and records only the reference. If you'd have pasted the value into chat, it will tell you not to.

### "Generate a password"
Generates it, stores it, and hands back the reference — not the value.

### "What's my login for \<site\>?"
The personal track. Looks up your own `Personal` vault.

### "Set up CI secrets"
A vault-scoped `OP_SERVICE_ACCOUNT_TOKEN` so CI resolves references without a human unlocking anything.

## 7. Step-by-step how-to

1. **Say what you want** — "set up 1Password", "save this key", "my key is in the repo".

2. **Answer the two questions.** ⚠️ Before its first write it asks **which track** (development or personal) and **which vault**. It never invents a vault. The answers go in `.claude/1password/config.json` so it doesn't ask again.

3. **If something was already committed, rotate first.** Not negotiable, and not a footnote.

4. **For a project setup, it writes:**
   - a committed `.env.op` of `op://vault/item/field` references
   - a `.gitignore` block covering resolved files
   - run commands wrapped as `op run --env-file=.env.op -- <cmd>`

5. **Use the reference.** There are three ways: `op run` wrapping a command, `op inject` templating a config file, or `op read` for a single value.

6. **Check it:**

   ```powershell
   op run --env-file=.env.op -- <your command>
   ```

**You're done when:** your repo contains references and no values, the resolved file is untracked, and your run command works through `op run`.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — add each reference as the project needs it | Always | Low. Each addition is one line in `.env.op` |
| **One-shot** — set up every credential the project might eventually need | Never | You create vault entries for things you never build, and a `.env.op` that fails to resolve because half its references point at items that don't exist |

**Recommended here: incremental, and only when a credential is genuinely needed.** The failure mode of over-preparing is a project that can't start because its environment file references items nobody created. `/49-game-dev` follows the same principle: it only scaffolds secrets when the game will actually hold one.

## 9. Best prompting tips

- **Never paste a credential into chat**, even if it seems quicker. Ask it to generate the value, or store it in 1Password yourself and give it the item name.
- **Say immediately if something is already committed.** It changes the whole order of operations.
- **Name the vault if you already know it.** Otherwise it asks — correctly, since inventing a vault would be worse.
- **Be explicit about which track.** "This is a project key, not one of my logins" removes the first question.
- **Ask for the run command back.** You'll need `op run --env-file=.env.op -- <cmd>` later, and it belongs in your README and your session log.
- **Let it mute the log-session reminder** if you don't want it. Muting silences the offer, never the scan-and-redact.

### Example prompts

**Setting up a project that needs keys**
```text
set up 1Password for this project

It needs an analytics key and a leaderboard backend URL. Put them in a vault
for this game rather than the shared Development vault. Nothing is committed
yet, so there's nothing to rotate. Give me the run command when you're done.
```

**The urgent one**
```text
my key is in the repo

An OpenAI key got committed in a config file about three commits back and it's
already pushed. Tell me what to do about it, in order.
```

**Storing a credential without exposing it**
```text
save this password

I need a new password for a service account — generate it, store it in my
Personal vault, and give me back the reference. Don't print the value.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Values never reach disk, repo, logs or chat | Every machine needs `op` plus the desktop app unlocked |
| `.env.op` is safe to commit, so environment setup is shareable | A resumed session that doesn't know about `op run` will try to rebuild a plaintext `.env` |
| Covers project and personal credentials in one place | Which means it must ask which track before its first write |
| Asks which vault and records it, instead of inventing one | One extra question on first use |
| Handles CI via a vault-scoped service account | Service-account scope is another thing to get right |
| Runs a secrets pass during session logging | — |

## 11. Things to keep in mind

- ⚠️ **A committed secret is a leaked secret.** Rotation comes first, always. Deleting the line does not undo it because the history keeps it.
- ⚠️ **Never create a plaintext `.env` in a project that deliberately replaced one.** A later session that doesn't know the project uses `op run` will try to "helpfully" rebuild it. That is why the run command belongs in your session log and README.
- ⚠️ **Never put a credential value in a session log, a learning file or a project brief.** Those are committed markdown and nothing scans them. See [`universal-session-learner`](universal-session-learner.md) for why that's the most-missed leak path.
- **It needs the desktop app unlocked.** On a fresh machine or after a reboot, `op run` fails until you unlock. This is the most common day-to-day friction.
- **Don't create secrets ceremony you don't need.** An offline single-player prototype needs none.
- **Three ways to use a reference** — `op run` for commands, `op inject` for config templates, `op read` for one value. Picking the wrong one usually means a resolved file on disk that shouldn't be there.
- **It will not ask you for a credential value**, and if you offer one it will tell you not to.

## 12. Related videos

Secrets handling is close to absent from the analysed library — a real gap. One video shows the relevant moment.

| Video | Channel | Why it's relevant |
|---|---|---|
| [Making a Open World RPG with AI [3]](https://www.youtube.com/watch?v=TQnWcDD-nPM) | tef | Shows the right instinct at small scale: rather than pasting an API key into the chat, the agent writes an empty `.env.fish` file, the developer fills in the key themselves, and generation resumes. The key never passes through the conversation — which is exactly this skill's principle, done by hand |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `threatlens` | Finds exposed secrets across a codebase, then hands off here for the fix | [threatlens](threatlens.md) |
| `universal-session-learner` | Its secrets pass calls this skill, and it records references only | [universal-session-learner](universal-session-learner.md) |
| `/49-game-dev` | Hands off here when a new game will actually hold a credential | [49-game-dev](49-game-dev.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
