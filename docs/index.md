# Claude Game Dev Skills

**Beginner-friendly reference documentation for a suite of Claude Code skills that help you build games with AI.**

*Reading this on GitHub? There is a published version at <https://thiinkmg.github.io/claude-gamedev-skills/>.*

New here? Start with the [Quick Setup Guide](setup.md), then read [`/start-game-dev`](skills/start-game-dev.md) — it's the only command you need to remember.

> 🎓 **Prefer to be taught rather than to look things up?** The [**Game Dev Learning Center**](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd) is the companion wiki: a start-here page, a six-stage learning path from beginner to shipped, a searchable skills directory and six topic guides. This site is the reference; that one is the course.

---

## Overview

This site documents a working set of [Claude Code](https://code.claude.com/docs) skills built around one idea: **you should not have to remember which tool does what.** You type one command, answer one question, and the right skill takes over.

The suite has three layers.

### 1. The front door

| Skill | What it does |
|---|---|
| [`/start-game-dev`](skills/start-game-dev.md) | Asks one question, then starts the right skill for you. It does no work itself — it routes. **Start here.** |

### 2. The two skills behind it

| Skill | Owns | Use it for |
|---|---|---|
| [`/49-game-dev`](skills/49-game-dev.md) | Files and folders | Creating a game project, finding an old one, listing, renaming, moving, archiving |
| [`/ai-gamedev-workflow`](skills/ai-gamedev-workflow.md) | Decisions and knowledge | Which engine to use, what a character costs, what 27 analysed tutorial videos say about a given problem |

### 3. The universal agents

These are not game-specific. They are installed once at the games root and every project inherits them.

| Agent | Skill | Page |
|---|---|---|
| Log Session | `universal-session-learner` | [universal-session-learner](skills/universal-session-learner.md) |
| Security Analyzer | `threatlens` | [threatlens](skills/threatlens.md) |
| Secrets | `1password-secrets` | [1password-secrets](skills/1password-secrets.md) |
| Video / Audio Editing | `ffmpeg-skill` | [ffmpeg-skill](skills/ffmpeg-skill.md) |
| Storytelling | `the-narrator` | [the-narrator](skills/the-narrator.md) |
| Legal | nine `legal-*` skills | [legal-suite](skills/legal-suite.md) |
| Deep Research | `anthropic-skills:deep-research` | [deep-research](skills/anthropic-skills-deep-research.md) |

### 4. The project template

| Thing | What it is | Page |
|---|---|---|
| Claude Code Game Studios (CCGS) | A project template cloned into every new game, carrying **78 project-level skills** and **49 role agents** | [ccgs-template](skills/ccgs-template.md) |

---

## Relevant links

### Start here

- **[Install these skills with your own AI](bootstrap.md)** — paste one prompt and it sets itself up, tailored to you
- **[Game Dev Learning Center (Notion)](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd)** — the guided course: start here, learning path, topic guides
- **[Quick Setup Guide](setup.md)** — install the skills and run your first workflow
- **[Slash Command Glossary](slash-commands.md)** — every command and its arguments, on one page
- **[Glossary](glossary.md)** — plain-language definitions of the jargon

### Go further

- **[Augment & Tailor](augment-and-tailor.md)** — copy-paste prompts to adapt these skills to your own project
- **[Your profile](user-profile.md)** — the optional folder of facts about you, so you stop re-explaining yourself
- **[MCP Servers](mcp-servers.md)** — the three that matter for game work, and what each one actually buys you
- **[Related Tools](related-tools.md)** — the Unreal plugin and `mixamo-mcp`, with honest notes on install state

### Official documentation

- [Claude Code docs](https://code.claude.com/docs) — the product
- [Agent Skills in Claude Code](https://code.claude.com/docs/en/skills) — how skills work, where they live, how to invoke them
- [GitHub Pages docs](https://docs.github.com/en/pages) — how this site is published

---

## Two places, two jobs

| | This site (GitHub) | [Learning Center (Notion)](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd) |
|---|---|---|
| **For** | Looking something up | Being taught in order |
| **Depth** | Complete reference, 13 sections per skill | Summaries that link back here |
| **Use when** | You know what you need | You don't yet know what you need |

Nothing is duplicated between them. The Notion pages summarise and link to these pages for the full detail, so neither goes stale while the other is updated.

## How to read a skill page

Every skill page on this site uses the same 13 sections, in the same order, so you can jump straight to what you need:

1. Overview and how it works
2. When to use (and when not to)
3. Triggers and slash commands
4. Setup steps
5. Inputs the user should prepare beforehand
6. Use cases
7. Step-by-step how-to
8. Incremental build vs. one-shot
9. Best prompting tips
10. Pros and cons
11. Things to keep in mind
12. Related videos
13. Related skills

If you only read two sections, read **2** (so you don't use the wrong tool) and **11** (so nothing surprises you).

---

## A note on sources

The game-development guidance referenced across this site comes from **27 analysed tutorial videos**, catalogued with their topics, costs and contradictions. Where creators disagree — and they often do — the documentation states both sides rather than picking one.

**Citation policy:** videos are always credited to their channel, with a URL where one is confirmed. If a URL cannot be confirmed, the channel and title are cited alone. Links are never constructed or guessed. **No video files are hosted here** — they are third-party content and are only ever linked.

---

## More from ThiinkMG and JrLordMoose

| Repository | What it is |
|---|---|
| [ThiinkMG/claude-gamedev-skills](https://github.com/ThiinkMG/claude-gamedev-skills) | This site — the game-dev skills reference |
| [JrLordMoose/Advanced-Claude-Sub-Agent-Directory](https://github.com/JrLordMoose/Advanced-Claude-Sub-Agent-Directory) | A broader directory of Claude sub-agents and skills |

---

*Documentation for a personal Claude Code skill suite. Last updated: 2026-12-01.*
