# MCP Servers for game development

**MCP (Model Context Protocol) is how Claude talks to software that isn't Claude** — a game engine, a 3D package, a text-to-speech service. An MCP server exposes that software's capabilities as tools Claude can call.

For game work, three matter. This page says what each one does, **what install state it is actually in**, and what it buys you.

---

## At a glance

| Server | What it drives | Install state here | Evidence it works |
|---|---|---|---|
| **`unreal-mcp`** | Unreal Engine — Blueprints, materials, editor, play-in-editor | ❌ **Not installed in this session** | ✅ Demonstrated working in two analysed videos |
| **`mixamo-mcp`** | Mixamo animation library | ✅ Present at `<games-root>/Tools/mixamo-mcp` | Referenced in the analysed videos as a rigging and animation route |
| **Fish Audio** | Text-to-speech with emotion direction | ❌ Not installed — one command to add | ✅ Demonstrated working end to end |

**Why install state is called out explicitly:** a server that exists in the world and a server your session can actually call are different things. Everything below says which.

---

## `unreal-mcp` — Unreal Engine as something an agent can author

### Status: not installed here, but no longer unproven

The `unreal-engine-skills-for-claude-code` plugin is present, carrying three skills (`unreal-mcp`, `create-toolset`, `unreal-skill`) and a context hook. **The MCP server it depends on is not running in this session**, so none of it is callable right now.

That used to be the whole story. It isn't anymore — two analysed videos show the server driving real Unreal projects, so the honest position is "proven, not installed" rather than "unverified".

### What was actually observed

In one project the agent began by asking the server to describe its own toolsets, then worked through them. Six were named:

| Toolset | What it exposes |
|---|---|
| `ProgrammaticToolset` | `execute_python` — batches many tool calls into a single script |
| `EditorAppToolset` | Editor state, console variables, asset imaging, viewport camera, play-in-editor sessions, `WorldPosToScreenCoords` |
| `BlueprintToolset` | **`write_graph_dsl`** — reads and writes Blueprint graphs as a text DSL |
| `SlateInspectorToolset` | Inspects the editor's own UI |
| `MaterialTools` | Material authoring |
| `SequencerControlRigTools` | Animation and rig control |

**`write_graph_dsl` is the one that matters.** Blueprints are Unreal's visual scripting system, and visual scripting is normally the thing an agent cannot touch. If Blueprint graphs are readable and writable as text, Unreal stops being a GUI an agent fumbles at and becomes a codebase it can edit. That single capability is the strongest argument for installing this.

A second project ran the same server on **port 8081** through a desktop connector GUI, with `describe-blueprint` and `call tool` invocations visible.

### What it bought, concretely

The first agent run with this server reported back: **23 assets created, 5 Blueprints compiled, an 85.2-second automated play-in-editor route test, 82.9 FPS average, 0 errors, 0 warnings.** A later run added 6,172 grass clumps and imported 46 free CC0 tree models the agent found and downloaded itself. A third compiled 20 Blueprints.

That telemetry is not the server's doing alone — it came back because the *prompt* demanded the agent test its own work. But the server is what made the testing possible from outside the editor.

### Known failure mode

⚠️ **The Python plugin dropped mid-project** in one case. The log read that the plugin "has failed from earlier attempts", and it was recovered by reconnecting with `/mcp`. Expect this and know the recovery.

### Should you install it?

**If you work in Unreal, yes** — `write_graph_dsl` has no equivalent. **If you don't, no.** And note the broader finding: Unreal was measured at roughly **twice** Unity's agent-driven hours for the same game. A good MCP server narrows that gap; it doesn't close it.

There is also a **native MCP** built into recent Unreal versions, at `localhost:8000/mcp`, plus several community alternatives with much larger command counts. Those are catalogued in the workflow guide rather than here.

---

## `mixamo-mcp` — animation library access

### Status: present at the games root

Located at `<games-root>/Tools/mixamo-mcp`, matching a `mixamo` server available in this session.

Mixamo is a free library of rigged humanoid animations. Its role in an AI pipeline is specific: generated characters arrive **rigged but motionless**. Image-to-3D services produce a mesh with a skeleton and no animation at all, and in one analysed project the boss character defaulted to the engine mannequin's unarmed punch animations until something was retargeted onto it.

Mixamo is the standard answer for humanoids, and the analysed evidence is consistent about where the line falls:

| Case | What works |
|---|---|
| **Standard humanoid** | Mixamo rigs retarget well |
| **Quadrupeds and animals** | Mixamo does not cover these. Use a generator's native auto-rig, or a custom rig |

One more detail worth knowing before you export anything: **put the FBX root bone at the feet, not the hips.** Stated explicitly for rigs destined for engine retargeting.

---

## Fish Audio — voiced dialogue, in one command

### Status: not installed, trivially addable

This is the newest of the three and the easiest to adopt. Adding it is one line:

```powershell
claude mcp add --transport http fish-audio https://api.fish.audio/mcp
```

That writes into the Claude desktop config and the project's `.claude.json`. No local install, no package.

### The complete loop, as observed

1. **Add the server** with the command above.
2. **The agent writes a key file; you fill it in.** It created a `.env.fish` containing `FISH_API_KEY=` with no value. The developer pasted the key in and replied "it's in there now", and generation resumed. ⚠️ **The key never passed through the chat** — which is the correct pattern, and the same principle [`1password-secrets`](skills/1password-secrets.md) formalises.
3. **Prompt with emotional direction, not just text.** The working prompt named the model and the direction together: *"Drama 3 API and emotion directions to generate tutorial guide sound effects and boss dialogue."* The model used, **Drama 3**, is open-weight.
4. **Ask for captions as data.** The agent produced **21 voice lines**, exported a captions CSV, imported the text into an Unreal **String Table**, and wired the sound cues into Blueprints with matching subtitle UI.
5. **Trigger on distance.** Boss dialogue and music both fired at a 23-metre proximity radius.

**Elapsed agent time: 30 minutes.**

The reusable idea is step 4. Asking for audio *and* its text as structured data in one pass means subtitles and a localisation path come almost free — rather than being a separate job you do later with worse information.

---

## Setting up any MCP server

The pattern is the same regardless:

1. **Add the server.** An HTTP server needs one `claude mcp add` command. A local server needs installing first.
2. **Authorise it** if it needs credentials. ⚠️ Claude cannot start an OAuth flow itself — if a server needs authorising, you do it, and the capability stays unavailable until you have.
3. **Confirm it responds.** A server that's configured but unreachable looks identical to one that's working until you call it.
4. **Keep keys out of the conversation.** Let the agent write an empty key file and fill it in yourself, or use a secret reference.

Check what this session can actually see with `/mcp`.

---

## Things to keep in mind

- ⚠️ **Configured is not the same as working.** The Unreal plugin has been installed here the whole time while its server has not been running. Verify by calling a tool, not by reading a config file.
- ⚠️ **Never enable automatic retries on a paid generation API.** At least one vendor warns that a timeout resend can **bill you twice**. One agent's integration explicitly disabled resends for this reason and retried *downloads* only, relying on the vendor's seven-day server-side cache.
- **MCP servers are in scope for a security audit.** `.mcp.json` and `.claude/` settings are reviewed by [`threatlens`](skills/threatlens.md), because a server is a capability grant.
- **Batch tool calls where the server allows it.** `ProgrammaticToolset`'s `execute_python` exists precisely so many operations become one script instead of many round trips.
- **A server does not make an engine cheap.** Unreal with a good MCP server is still Unreal.

---

## Related videos

| Video | Channel | Why it's relevant |
|---|---|---|
| [Making a Open World RPG with AI [3]](https://www.youtube.com/watch?v=TQnWcDD-nPM) | tef | `unreal-mcp` on port 8081 through a connector GUI, the Python-plugin drop and `/mcp` recovery, and the complete Fish Audio voice pipeline |
| [ChatGPT 6 Astra + Unreal Engine = Insanity.](https://www.youtube.com/watch?v=GuO_Eo34C8E) | tef | The full `unreal-mcp` toolset list including `write_graph_dsl`, the agent discovering its own toolsets, and the self-reported QA telemetry |
| [Making a Open World RPG with AI [2]](https://www.youtube.com/watch?v=ArLImWcY3P4) | tef | The double-billing safeguard built into a generation API integration |

⚠️ **A note on these three:** the analysis engine used on them had a knowledge cutoff earlier than their recording dates, and mis-read some on-screen version strings. Toolset names, ports, workflows and prices above are reliable; treat any specific product version number from these videos as unconfirmed.

---

## Related pages

- [Related Tools](related-tools.md) — the Unreal plugin's three skills and `mixamo-mcp` in context
- [`/ai-gamedev-workflow`](skills/ai-gamedev-workflow.md) — ask it which MCP server suits your engine
- [`threatlens`](skills/threatlens.md) — audits your MCP and agent configuration
- [Glossary](glossary.md) — MCP, DSL, PIE and the rest

---

*Part of the [Claude Game Dev Skills](index.md) reference. Last updated: 2026-12-01.*
