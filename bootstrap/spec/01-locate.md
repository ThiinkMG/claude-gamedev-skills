# Step 1 — Locate

**Resolve where you are before you read anything.** Everything downstream depends on this, and getting it wrong means writing a stranger's config into the wrong tree.

## Precedence is load-bearing

Check in this order and **stop at the first that matches**. Record which rung matched — you will report it in step 5.

| # | Rung | Why it wins where it does |
|---|---|---|
| 1 | `$GAMEDEV_SKILLS_CONFIG` | An explicit environment override is a deliberate act. It beats everything |
| 2 | `./.claude/gamedev/config.json` in the current directory | A cwd that already holds our state carries real information |
| 3 | `./.claude/` exists in the current directory | This is a Claude-aware project. Project scope is the sensible default here |
| 4 | `$CLAUDE_PROJECT_DIR` | The harness told you where the project is |
| 5 | `~/.claude/gamedev/config.json` | A previous universal install |
| 6 | `~/.claude/` exists | Claude Code is set up for this user. Universal scope is available |
| 7 | The current directory | Always works, needs no environment at all |

**This is not an upward search.** Do not walk parent directories looking for a `.claude/`. A nested project resolved to its parent's config is a silent, confusing failure — and on a machine with one Claude config at `$HOME`, an upward search finds it from anywhere and installs project files into the wrong tree.

## Two locations, not one

You are resolving **two** things, and they are independent:

| | Universal scope | Project scope |
|---|---|---|
| **Skills go to** | `~/.claude/skills/<name>/SKILL.md` | `<project>/.claude/skills/<name>/SKILL.md` |
| **State goes to** | `~/.claude/gamedev/config.json` | `<project>/.claude/gamedev/config.json` |

Which one is used is **the person's answer to the scope question in step 6** — not something you decide here. What you do here is establish *what is available*, so that question can be asked with real options and honest reasons.

On Windows, `~` is the user profile directory (`%USERPROFILE%`). Expand it; never write a literal `~` into a file.

## Report, do not decide

At the end of this step you know:

- Which rung matched, and the absolute path it resolved to.
- Whether `~/.claude/` exists (universal install possible).
- Whether a project directory was identified, and whether it holds `.claude/`.
- Whether either location already holds our state file.

Carry all four into step 2. Decide nothing.

## If you cannot write

Check writability of the resolved location **now**, not at step 8. A read-only home directory, a container without a mounted `$HOME`, or a web chat with no filesystem at all are all real situations.

If you cannot write anywhere, you are **tier 4** (see `spec/08-platforms.md`). Say so plainly at step 5 — *"I cannot write files here, so nothing will be installed"* — and run the interview anyway, because the person still gets the paste kit at the end. Do not pretend an install is possible and fail at step 8.

---

*Next: `spec/02-state.md`.*
