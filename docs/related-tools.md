# Related tools

Things found alongside this skill suite that aren't part of it, documented so you know what they are and whether they work.

**Every entry states its install state plainly.** A tool that exists and a tool your session can call are different things, and conflating them wastes time.

---

## The Unreal Engine plugin

**`unreal-engine-skills-for-claude-code`**

| | |
|---|---|
| **What it is** | A plugin carrying three skills plus a context hook |
| **Install state** | ✅ Plugin present · ❌ **its `unreal-mcp` server is not running in this session** |
| **Verdict** | Proven elsewhere, unusable here until the server is running |

### The three skills

| Skill | Purpose |
|---|---|
| `unreal-mcp` | Drives Unreal through the MCP server |
| `create-toolset` | Builds new toolsets for that server |
| `unreal-skill` | Authors Unreal-specific skills |

### What state it's actually in

All three are installed. **None can do anything without the MCP server**, which is not running here. If you invoke them in this session they will fail at the point they try to reach the editor.

That is not a judgement on the plugin. Two analysed videos show this server driving real Unreal projects — authoring Blueprints as text, running play-in-editor tests, reporting frame rates. The capability is real and well evidenced. It just isn't switched on here.

**The detail worth knowing:** its `BlueprintToolset` exposes `write_graph_dsl`, which reads and writes Blueprint graphs as a text DSL. Blueprints are Unreal's visual scripting system, and visual scripting is normally where an agent is useless. Making those graphs text is what turns Unreal into something an agent can genuinely author.

Full toolset list, observed telemetry and the known failure mode are on the [MCP Servers](mcp-servers.md) page.

### Should you do anything about it?

**Only if you work in Unreal.** If you do, getting the server running is worth it — there's no substitute for `write_graph_dsl`. If you don't, leave it; the plugin is inert and harmless.

And weigh it against the broader measurement: the same game built in three engines took **15 hours in Unity and 33 in Unreal**. A good MCP server narrows that; it doesn't erase it.

---

## `mixamo-mcp`

| | |
|---|---|
| **What it is** | An MCP server for the Mixamo animation library |
| **Install state** | ✅ Present at `<games-root>/Tools/mixamo-mcp`, matching a `mixamo` server available in this session |
| **Verdict** | Works. Useful for humanoids, not for animals |

Mixamo is a free library of rigged humanoid animations. Its job in an AI pipeline is narrow and important: **generated characters arrive rigged but motionless.** Image-to-3D services give you a mesh with a skeleton and no animation. In one analysed project the boss defaulted to the engine mannequin's unarmed punches until something was retargeted onto it.

| Case | What works |
|---|---|
| Standard humanoid | Mixamo retargets well |
| Quadrupeds, animals, creatures | Not covered. Use a generator's native auto-rig or a custom rig |

⚠️ **Put the FBX root bone at the feet, not the hips**, for any rig destined for engine retargeting. Stated explicitly in the evidence, and easy to get wrong.

See [MCP Servers](mcp-servers.md) for more.

---

## Fish Audio

| | |
|---|---|
| **What it is** | A text-to-speech service with an MCP server |
| **Install state** | ❌ Not installed — one command adds it |
| **Verdict** | The cheapest capability gain on this page |

One line:

```powershell
claude mcp add --transport http fish-audio https://api.fish.audio/mcp
```

No local install. Its `Drama 3` model is open-weight, takes emotional direction rather than plain text, and in one observed project produced **21 voiced lines plus a captions CSV wired into an Unreal String Table in 30 minutes**.

Full workflow on the [MCP Servers](mcp-servers.md) page. The voice pipeline it enables is documented under [`ffmpeg-skill`](skills/ffmpeg-skill.md)'s neighbours and in the workflow guide's audio section.

---

## The games-root workspace

**`<games-root>` — the Claude Code Game Studios root**

| | |
|---|---|
| **What it is** | The folder [`/49-game-dev`](skills/49-game-dev.md) manages |
| **Install state** | ✅ Present and in use |

What's in it:

| Item | Purpose |
|---|---|
| `Claude-Code-Game-Studios/` | The template, cloned per game. ⚠️ **Never build here** — see [ccgs-template](skills/ccgs-template.md) |
| `Games/` | Your games, grouped by status and genre |
| `.studio/` | Config and the game registry |
| `.claude/universal/` | The universal agents, installed once so every game inherits them |
| `Tools/mixamo-mcp/` | As above |
| `References/` | Reference material, including storytelling |
| `learning_docs/` | Session logs and learnings |
| A master context document and a tools document | Workspace-level notes |

**Why one install at the root covers every game:** Claude Code loads parent-folder `CLAUDE.md` files, so an agent listed in the root `CLAUDE.md` is visible to every game beneath it. The copies under `.claude/universal/` are fallbacks for when a plugin isn't available — and they sit there rather than in `.claude/skills/` specifically so nothing is registered twice.

---

## A known inconsistency

⚠️ **`the-narrator` is installed at the games root but is not in `/49-game-dev`'s declared universal set.**

So `/49-game-dev check` may not report on it, even though it's there and working. Verify with `/skills` rather than relying on `check`. Documented on its [own page](skills/the-narrator.md); not fixed here, because this documentation doesn't change the skills.

---

## Things to keep in mind

- ⚠️ **Configured is not working.** The Unreal plugin has been installed here the whole time with no server behind it. Verify by calling a tool.
- ⚠️ **Claude cannot authorise a connector for you.** If an MCP server needs OAuth, you do it, and the capability stays unavailable until you have. Claude will say so rather than inventing a result.
- **These are third-party tools.** This page orients you; their own documentation is authoritative.
- **MCP servers are capability grants**, and [`threatlens`](skills/threatlens.md) audits `.mcp.json` and `.claude/` settings for exactly that reason.
- **Don't install something you have no use for.** The Unreal plugin matters only if you use Unreal.

---

## Related pages

- [MCP Servers](mcp-servers.md) — the three that matter, in depth
- [`/49-game-dev`](skills/49-game-dev.md) — manages the games root described above
- [CCGS template](skills/ccgs-template.md) — what lands inside each game
- [`/ai-gamedev-workflow`](skills/ai-gamedev-workflow.md) — ask which tools suit your project

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-01.*
