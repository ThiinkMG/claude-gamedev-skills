# Claude Game Dev Skills

Beginner-friendly reference documentation for a suite of [Claude Code](https://code.claude.com/docs) skills for building games with AI.

**📖 Read the docs: [docs/index.md](docs/index.md)** — or browse the published site once GitHub Pages is enabled.

---

## What this is

A set of Claude Code skills built around one idea: **you shouldn't have to remember which tool does what.** You type one command, answer one question, and the right skill takes over.

| Layer | Skill | Does |
|---|---|---|
| **Front door** | [`/start-game-dev`](docs/skills/start-game-dev.md) | Asks one question, routes to the right skill. No work of its own |
| **Workspace** | [`/49-game-dev`](docs/skills/49-game-dev.md) | Creates, lists, resumes, renames and moves game projects |
| **Decisions** | [`/ai-gamedev-workflow`](docs/skills/ai-gamedev-workflow.md) | Eight-question intake, per-project context, and answers from 27 analysed tutorial videos |

Plus seven universal agents — session logging, security auditing, secrets, video editing, storytelling, legal workflows and deep research — and an overview of the 78-skill project template that lands inside every new game.

## Start here

| Page | For |
|---|---|
| [Quick Setup Guide](docs/setup.md) | Install to first workflow, in about ten minutes |
| [Slash Command Glossary](docs/slash-commands.md) | Every command on one page |
| [Glossary](docs/glossary.md) | The jargon, in plain language |
| [Augment & Tailor](docs/augment-and-tailor.md) | Copy-paste prompts to adapt the skills to your project |
| [MCP Servers](docs/mcp-servers.md) | The three that matter for game work |
| [Related Tools](docs/related-tools.md) | Adjacent tooling, with honest install-state notes |

## Repository layout

```
docs/
├── index.md                 Home
├── setup.md                 Quick Setup Guide
├── _template.md             The 13-section page template
├── glossary.md
├── slash-commands.md
├── augment-and-tailor.md
├── mcp-servers.md
├── related-tools.md
└── skills/                  One page per skill
```

Every skill page uses the same 13 sections in the same order, so you can jump straight to what you need. If you only read two, read **"When to use (and when not to)"** and **"Things to keep in mind"**.

## Enabling GitHub Pages

This has to happen **after** the first pull request is merged — a pull request alone cannot publish a site.

1. Merge the documentation pull request into `main`.
2. Go to **Settings → Pages**.
3. Under **Source**, choose **Deploy from a branch**.
4. Set the branch to `main` and the folder to `/docs`.
5. Save, and wait for the first build.

See [GitHub's own documentation](https://docs.github.com/en/pages) for the current steps.

## A note on sources

Guidance referenced here comes from **27 analysed tutorial videos**, catalogued with their topics, costs and contradictions. Where creators disagree — and they often do — the documentation states both sides rather than picking one.

**Citation policy:** videos are always credited to their channel, with a URL where one is confirmed. If a URL cannot be confirmed, the channel and title are cited alone. Links are never constructed or guessed.

**No video files are hosted in this repository.** They are third-party content and are only ever linked.

## Related

- [JrLordMoose/Advanced-Claude-Sub-Agent-Directory](https://github.com/JrLordMoose/Advanced-Claude-Sub-Agent-Directory) — a broader directory of Claude sub-agents and skills

## Status

Documentation for a personal skill suite, published as a reference. The skills themselves are not distributed here — the pages tell you what each one does and how to set up your own.

The CCGS project template is upstream third-party work: [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios).
