# Step 8 — write

**You are here only because the person said `Save them`.** Write exactly what the card promised, nothing more.

## The rules

1. **Never overwrite.** If a path exists, rename it to `<name>.bak-<YYYYMMDD-HHMMSS>` first, then write. Record both paths in `install_log`.
2. **Never delete.** Not the original, not a stale backup, not anything.
3. **Skip on clash where a backup makes no sense** — a directory where you expected a file, a symlink, something open by another process. **Name the clash and carry on.** Do not force it.
4. **An unstamped file is theirs.** Merge, show the merge, keep their filename and any frontmatter `name`. Never replace.
5. **Substitute tokens at write time.** The repo's source stays tokenised forever; only the installed copy gets real paths.
6. **Read back every file you wrote** and confirm the content is what you intended. A write that reports success and produced nothing is the failure this catches.
7. **On partial failure, name exactly which step did not write**, record it in `install_log`, and stop. Do not continue past a failed write and do not roll back the successful ones — a resumable partial state is better than a silent half-undo.

## Token substitution

From `spec/09-paths.md`. Substitute in the installed copies only:

| Token | From |
|---|---|
| `{{GAMES_ROOT}}` | Round 1 / round 4 answer, or the default under the state file's directory |
| `{{KNOWLEDGE_ROOT}}` | Where the guide and index were installed, or omit if they declined |
| `{{PROFILE_PATH}}` | Round 1.4, or absent when `profile_mode` is not `save` |
| `{{SKILLS_DIR}}` | Resolved from the scope answer |

**If a token has no value, do not write an empty string.** Write the skill so the dependent feature announces itself as unavailable — `ai-gamedev-workflow` already does this for `{{KNOWLEDGE_ROOT}}`. An empty path produces confusing failures later; an honest "unavailable" does not.

## Order

Write in this order, so a failure leaves the most useful partial state:

1. **The state file first**, with `install_log: []`. If everything after fails, the next run knows where to resume.
2. The skill folders — `start-game-dev`, then `49-game-dev` (including `scripts/studio.py`), then `ai-gamedev-workflow`.
3. The knowledge files, if wanted.
4. The profile folder, if wanted (`spec/10-profile.md`).
5. Platform artifacts for the tier (`spec/08-platforms.md`).
6. **Update the state file last** with the full `install_log`, `installed_skills`, `pointed_at_only`, and today's date in `updated`.

## Version stamping

Every file you generate gets, as a comment appropriate to its format:

```
<!-- claude-gamedev-skills bootstrap v1.0.0 · 2026-12-02 · spec 1 -->
```

For `studio.py`, a `#` comment under the module docstring. For JSON, a `"_generated"` key — JSON has no comments, and inventing one breaks parsers.

This stamp is what lets a later run tell **ours, current** from **ours, outdated** from **theirs, hand-modified**. Without it, every re-run is guesswork.

## Permissions

Nothing here needs unusual permissions. If a write fails with a permission error, say which path and stop — do not escalate, do not retry with elevation, do not suggest `sudo`.

## What to say when you are done

A short, factual list: every file written, every backup made, every step skipped and why. Then go to `spec/07-handoff.md`.

Do not claim success for a step whose read-back you did not do.

---

*Next: `spec/07-handoff.md`.*
