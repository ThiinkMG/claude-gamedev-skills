# Glossary

Plain-language definitions for the jargon used across this site. Alphabetical.

If a term here is one you'd type, it appears in `code font` exactly as you'd type it.

---

## Claude Code and skills

**Agent** — a Claude instance given a specific job. A skill can dispatch several at once; [`threatlens`](skills/threatlens.md) uses seven read-only specialists plus a verifier. More agents means more capability and more token spend.

**Ambient trigger** — a phrase that activates a skill without you naming it. Claude matches what you say against each skill's `description`. The phrase "new game" is an ambient trigger for [`/start-game-dev`](skills/start-game-dev.md).

**`allowed-tools`** — a frontmatter field listing which tools a skill may use. The CCGS template skills set this; the three personal skills don't, so they can use anything available.

**`argument-hint`** — a frontmatter field showing what arguments a command accepts. It's documentation, not validation.

**Compaction** — when a conversation gets too long, older parts are summarised to free space. One observed compaction reclaimed **754,400 tokens**. Detail is lost, which is why writing a handoff *before* it happens beats reconstructing afterwards.

**Context** — everything Claude can currently see. Finite, which is why long projects use separate sessions per subsystem rather than one endless conversation.

**Effort level** — how much reasoning Claude puts into a task. Match it to the work: maximum effort on simple tasks inflates time and cost with no reliable gain.

**Frontmatter** — the block between `---` lines at the top of a `SKILL.md`, holding `name`, `description` and similar. Everything after it is the instructions.

**MCP (Model Context Protocol)** — how Claude talks to software that isn't Claude: a game engine, a 3D package, a speech service. An **MCP server** exposes that software's abilities as tools Claude can call. See [MCP Servers](mcp-servers.md).

**Personal vs. project scope** — personal skills live at `~/.claude/skills/` and load everywhere on your machine. Project skills live at `.claude/skills/` and load only in that repository. The CCGS template's 78 skills are project scope, which is why they vanish outside a game folder.

**Router** — a skill whose only job is to start the right other skill. [`/start-game-dev`](skills/start-game-dev.md) is one, and does no work itself.

**`SKILL.md`** — the file that defines a skill. First line is `---`.

**Slash command** — typing `/skill-name` to invoke a skill directly. Always beats ambient triggering.

**Subagent** — an agent spawned by another agent. Multiplies cost, which is why a vague research brief is expensive in a way a vague prompt isn't.

**Token** — the unit of text Claude processes, and of billing. A long project's token count runs to billions: one two-week game consumed **34.1 billion**.

---

## Game engines and 3D

**Blueprint** — Unreal's visual scripting system. Normally invisible to an agent, except that `write_graph_dsl` makes Blueprint graphs readable and writable as text.

**Chaos Cloth** — Unreal's cloth simulation. The modern Dataflow-based version makes garments reusable across characters; the legacy skeletal-mesh version doesn't.

**Dataflow** — Unreal's node-graph system for building assets procedurally, used by the modern cloth pipeline.

**DSL (domain-specific language)** — a small text format for one purpose. `write_graph_dsl` writes Blueprint graphs as a DSL, which is what makes them agent-editable.

**FBX** — the standard interchange format for 3D models, rigs and animation. ⚠️ Put the **root bone at the feet, not the hips**, for anything destined for engine retargeting.

**Headless** — running an engine with no visible window, driven by commands. Recommended for agent work: GUI-driven agentic work caused nine GPU crashes in one day in one observed project.

**Lumen / Nanite** — Unreal's dynamic global illumination and virtual geometry systems. Both Unreal-only, and both reasons to choose it deliberately.

**LOD (level of detail)** — swapping in simpler models at distance, so a scene renders fast.

**MetaHuman** — Unreal's photorealistic human creator. Unreal-only.

**PCG (procedural content generation)** — generating content by rule rather than by hand. ⚠️ Procedural grass grows through stone floors unless you add exclusion volumes — one arena needed 40.

**PIE (play-in-editor)** — running the game inside the editor. An agent that can start a PIE session can test its own work. ⚠️ Changing PIE settings modifies your editor settings, not a standalone client.

**Polycount** — how many polygons a model has. Generate several at different counts and pick the one whose topology is actually clean.

**Quad topology** — a mesh made of four-sided faces, which deforms and animates predictably. The reason "quad" is worth paying for in a generator.

**Retargeting** — reusing an animation built for one skeleton on another. How a generated character gets motion, since image-to-3D output arrives rigged but motionless. ⚠️ Loose cloth twists sleeves and hands when retargeted.

**Rigging / skinning** — building a skeleton, then binding the mesh to it so it deforms. The hardest part of the character pipeline to automate.

**Root motion** — animation that moves the character through the world rather than in place. ⚠️ Conflicting root motion made a dodge roll sink a character through the floor in one observed case.

**Smart UV** — automated UV unwrapping in a generation service. Observed packing efficiency was 67.5–72.5%.

**UV / UV map** — the flattened 2D layout of a 3D surface, so a texture can be painted onto it. Lock the UVs once and every texture variant aligns; change them and nothing lines up.

**WPO (World Position Offset)** — a material technique that moves geometry in the shader rather than in the mesh. How interactive grass bends around a walking player.

---

## Assets, textures and AI generation

**Albedo** — the plain colour of a surface, with no lighting baked in. ⚠️ Always enable **"Remove Lighting"** (also called **delighting**) when baking a generated texture, or the generator's own shadows fight your engine's dynamic lighting in every scene.

**CC0** — a licence placing work in the public domain: no attribution, no restrictions. The safest asset source for agent-driven work, since an agent can download and use it without creating a licence problem. One agent found and imported 46 CC0 trees by itself.

**Credits** — the currency of most generation services. Observed per-operation prices: **100** for a model, **20** for Smart UV (including two free retries), **15** for a 2K texture.

**Image-to-3D** — generating a 3D model from a picture. The core of most AI character pipelines, and still failing 10–20% of the time even on the newest models.

**Normal map** — a texture that fakes surface detail without geometry. The reason you can ask for feathers that "lie flat like a texture" instead of modelling them.

**PBR (physically based rendering)** — the standard set of texture maps (colour, roughness, metallic, normal) that makes a material respond correctly to light.

**Retopology** — rebuilding a messy high-poly mesh with clean, efficient geometry. AI retopology needs up to three retries per part.

**Rigged but motionless** — the state generated characters arrive in: skeleton present, animation absent. Why Mixamo or a retargeting step is always needed.

---

## Security and secrets

**`.env` / `.env.op`** — a `.env` holds environment values, often credentials. A **`.env.op`** holds `op://` *references* instead, so it's safe to commit. ⚠️ Never recreate a plaintext `.env` in a project that deliberately replaced one.

**IDOR / BOLA** — changing an identifier in a request to reach someone else's data. One of the things [`threatlens`](skills/threatlens.md)'s access-control specialist hunts.

**`op` / `op run`** — the 1Password CLI, and the command that resolves references and runs your program with them: `op run --env-file=.env.op -- <cmd>`.

**`op://` reference** — a pointer of the form `op://vault/item/field`. The value is resolved when a process needs it and never written down.

**Prompt injection** — hidden instructions in content an agent reads, aimed at making it act against your interests. Why tool output is data, not commands.

**Rotation** — replacing a credential because the old one is compromised. ⚠️ **A committed secret is a leaked secret.** Deleting the line doesn't undo it; the history keeps it. Rotation comes first.

**Slopsquatting** — publishing a package under a name an AI is likely to hallucinate, so a trusting agent installs it. Why package name, publisher and age get verified before any install.

---

## Project practice

**Cross-auditing** — asking a second provider to review the first one's blockers, explicitly told not to assume the first's framing. Most spirals are a confidently held wrong assumption, not a missing fact.

**Fun gate** — if the core loop isn't fun to you within two or three days, pivot or scrap it. You will not discover the fun on day 90.

**Handoff** — having an agent write its progress, decisions and next tasks to a file, then starting a clean session from it. Do it before compaction, not after.

**"The Lab"** — an in-game debug panel with runtime sliders for every tunable, plus preset, compare, randomize and reset buttons. Tune while playing instead of prompting, rebuilding and testing. The highest-leverage technique in the evidence.

**LUFS** — the loudness unit platforms actually measure. What [`ffmpeg-skill`](skills/ffmpeg-skill.md) normalises to.

**One-shot** — one large prompt, one long unattended run. Fast when it works; expensive and hard to unpick when it doesn't. The successful observed cases all paired it with a self-validating prompt contract.

**Prompt contract** — writing a prompt as four things the agent must satisfy: a multi-disciplinary role including QA, a duty to test its own work before reporting done, explicit bans on scope creep, and a stop condition you can check.

**Vertical slice** — one complete piece of the game, start to finish, at final quality. Proves the whole pipeline works before you scale it.

---

## Related pages

- [Slash Command Glossary](slash-commands.md) — every command, if you know the concept but not the command
- [Quick Setup Guide](setup.md) — if several terms here were new
- [MCP Servers](mcp-servers.md) — for the MCP terms in depth

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-01.*
