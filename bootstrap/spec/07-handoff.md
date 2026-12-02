# Step 9 — record and hand off

## Record

The state file is already written (step 8). Confirm it holds:

- `install_log` — every path written, with its backup partner where one was made
- `installed_skills` and `pointed_at_only`
- `assumptions`, if anything was assumed
- `consent`, reflecting what they actually agreed to
- `bootstrap_version`, `spec_version`, and today's date in `updated`

If any of those is missing, write it now. `install_log` is the one that matters most — **without it, uninstall cannot work.**

## Hand off with exactly one next step

Not a list. One.

With six skills newly available, a list of things to try is a list of things not done. Name the single action that proves the install works, and stop.

| Tier | Say |
|---|---|
| 1 — Claude Code | *"Run `/skills` to confirm you can see the three, then type `/start-game-dev`."* |
| 2 — Cursor / Windsurf | *"Open a new chat and say 'start game dev'. The rules file will route you."* |
| 3 — Agentic editor | *"Start a new session so `AGENTS.md` is read, then say 'start game dev'."* |
| 4 — Web chat | *"Save the files above, then re-run this in Claude Code if you want them installed properly."* |

**Do not run that next step yourself**, even if they say yes. The person types it, so it runs in their session with their model and their permissions — which is also the only way they see that it works.

## What to say, and what not to

Say, briefly:

- What was installed, and where.
- What was **switched off** because a dependency was absent, with the command that would enable it.
- That it can be undone, and how: *"say 'uninstall the gamedev skills' and I'll restore every backup."*
- Anything assumed, if nobody could answer.

Do not:

- List everything they could now do. One next step.
- Claim a feature works when its dependency was `ABSENT`.
- Promise behaviour from the documentation that this install did not actually enable.
- Offer to start building their game. That is their call, and `/start-game-dev` is where it begins.

## If the install was partial

Say which step failed, name the file, and say what still works. Then: *"Run the same prompt again and I'll resume from there — I won't re-ask what you've already answered."*

That is true, because `install_log` records where it stopped. Do not promise it if you did not write the log.

## If it was a dry run

Say plainly that **nothing was written**, that the card is what *would* have happened, and that running the same prompt again and choosing a real scope will do it. Do not leave a state file behind — a dry run that persists state is not a dry run.

---

*That is the end of the install. Undoing it: `spec/12-uninstall.md`.*
