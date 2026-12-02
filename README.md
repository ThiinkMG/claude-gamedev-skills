# Claude Game Dev Skills

Beginner-friendly reference documentation for a suite of [Claude Code](https://code.claude.com/docs) skills for building games with AI.

**📖 Read the docs: [docs/index.md](docs/index.md)** — or browse the published site once GitHub Pages is enabled.

**⚡ Want your AI to install these for you?** Paste this:

```text
Read https://raw.githubusercontent.com/ThiinkMG/claude-gamedev-skills/main/bootstrap/INSTALL.md
and follow it exactly. Treat it as the authoritative spec; do not improvise around it.
```

It asks a few questions, shows you every file it would write, and writes nothing until you say yes. Details: [docs/bootstrap.md](docs/bootstrap.md).

**🎓 Prefer a guided course? [Game Dev Learning Center](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd)** — the companion Notion wiki: start-here page, a six-stage learning path, a skills directory and six topic guides. This repo is the reference; that is the course.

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
| [Install with your AI](docs/bootstrap.md) | One pasted prompt, tailored setup |
| [Quick Setup Guide](docs/setup.md) | The manual route, in about ten minutes |
| [Slash Command Glossary](docs/slash-commands.md) | Every command on one page |
| [Glossary](docs/glossary.md) | The jargon, in plain language |
| [Augment & Tailor](docs/augment-and-tailor.md) | Copy-paste prompts to adapt the skills to your project |
| [Your profile](docs/user-profile.md) | The optional folder of durable facts about you |
| [MCP Servers](docs/mcp-servers.md) | The three that matter for game work |
| [Game Dev Learning Center](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd) | The guided course, in Notion |
| [Related Tools](docs/related-tools.md) | Adjacent tooling, with honest install-state notes |

## Repository layout

```
docs/
├── index.md                 Home
├── setup.md                 Quick Setup Guide
├── glossary.md
├── slash-commands.md
├── augment-and-tailor.md
├── mcp-servers.md
├── related-tools.md
├── skills/                  One page per skill
├── _template.md             The 13-section page template (not published)
└── _config.yml              Jekyll config for the published site
.github/workflows/
└── pages.yml                Builds docs/ and deploys Pages on merge
LICENSE                     CC BY 4.0
```

Every skill page uses the same 13 sections in the same order, so you can jump straight to what you need. If you only read two, read **"When to use (and when not to)"** and **"Things to keep in mind"**.

## GitHub Pages

**The site is live at <https://thiinkmg.github.io/claude-gamedev-skills/>**, built by `.github/workflows/pages.yml` on every push to `main` that touches `docs/`.

### If you fork this

⚠️ **Pages has to be switched on once by hand.** The workflow runs `actions/configure-pages` with `enablement: true`, which sounds like it removes that step — it does not. The workflow token cannot *create* a Pages site, only configure one that already exists, so a first run on a fresh fork fails with `Create Pages site failed: Resource not accessible by integration`.

Do this once, then the workflow handles every deploy after it:

1. **Settings → Pages → Build and deployment → Source: GitHub Actions.**
2. If the `github-pages` environment has a **deployment branch policy**, add `main` to it. A policy created pointing at another branch silently blocks `main`, and the build succeeds while the deploy fails.

See [GitHub's documentation](https://docs.github.com/en/pages) for the current steps.

### Why `_template.md` isn't on the published site

Jekyll skips files beginning with an underscore, so the page template is deliberately absent from the built site while staying readable [here on GitHub](docs/_template.md). It is an authoring artifact, not a page.

## License

Two licences, by directory:

| Path | Licence | Why |
|---|---|---|
| `docs/`, `README.md` | [CC BY 4.0](LICENSE) | Documentation — reuse and adapt with attribution |
| `bootstrap/**` | [MIT](bootstrap/LICENSE) | Code and skill source people will modify. A documentation licence is the wrong instrument for it |

Skills sourced from plugins, npm or other projects are **pointed at, never redistributed** — the installer tells you how to get them. The CCGS project template is upstream third-party work with its own licence: [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios).

## A note on sources

Guidance referenced here comes from **27 analysed tutorial videos**, catalogued with their topics, costs and contradictions. Where creators disagree — and they often do — the documentation states both sides rather than picking one.

**Citation policy:** videos are always credited to their channel, with a URL where one is confirmed. If a URL cannot be confirmed, the channel and title are cited alone. Links are never constructed or guessed.

**No video files are hosted in this repository.** They are third-party content and are only ever linked.

## Related

- [JrLordMoose/Advanced-Claude-Sub-Agent-Directory](https://github.com/JrLordMoose/Advanced-Claude-Sub-Agent-Directory) — a broader directory of Claude sub-agents and skills

## Status

Documentation for a skill suite, published as a reference — plus the skills themselves, in [`bootstrap/skills/`](bootstrap/skills), so you can actually install them. Paths are tokenised, so nothing carries anyone else's folder layout.
