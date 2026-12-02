# AI Game Development: Workflows, Tools & Costs (2026)

**Built from deep analysis of 20 tutorial videos in this folder, cross-checked against live vendor pricing.**

> 📑 **See [`VIDEO-INDEX.md`](VIDEO-INDEX.md)** for which videos have been analysed, a topic-to-video coverage map, the cached per-video analyses in `_analysis/`, and a reference prompt for future sessions. **Read it before analysing any video — none of these need re-watching.**

Generated 2026-11-25. Every workflow claim below is traceable to a timestamp in one of the source videos. Every price is either (a) visible on screen in a video, or (b) from web research — labelled as such, because third-party pricing pages contradict each other constantly.

---

## How to read this document

| Section | What it answers |
|---|---|
| [**0. Phased roadmap**](#0-the-phased-roadmap--and-how-to-read-this-document) ⚠️ | **Start here** — the four phases, the fun gate, and how to tailor this guide to one project |
| [1. The 2026 reality check](#1-the-2026-reality-check) | What AI actually does well, and the documented dead ends |
| [2. Seventeen universal rules](#2-seventeen-universal-rules) | The principles the videos independently converged on, incl. the "Lab" technique |
| [**3.0 Choose your engine**](#30-before-anything-else-choose-your-engine-️) ⚠️ | **Start here** — the engine decision gates everything else, with recommendations per situation |
| [3. Workflows by discipline](#3-workflows-by-discipline) | 18 sections: concept art, characters, creatures, environments, textures, rigging, animation, VFX, HUD/UI, audio, game logic, QA, publishing, modular equipment, physics/hair, clothing, skins, **scripted pipeline** |
| [4. Master tool catalogue](#4-master-tool-catalogue) | Price · API · MCP · GitHub for every tool named |
| [5. What it actually costs](#5-what-it-actually-costs) | Real per-asset and per-project numbers from the videos |
| [6. The optimal stack per discipline](#6-the-optimal-stack-per-discipline) | The recommendation you asked for |
| [7. Caveats on this document](#7-caveats-on-this-document) | Where the sources are uncertain or conflict |
| [8. Gotchas checklist](#8-appendix-the-pipeline-gotchas-checklist) | Every mechanical trap documented, in pipeline order |
| [9. Source videos](#9-source-videos) | What each of the 13 videos contributed |

---

## 0. The phased roadmap — and how to read this document

### Tailor it to your project first

This document is the **general default**. It is deliberately engine-agnostic and covers every discipline, which means most of it won't apply to any one project.

> **Run [`PROJECT-INTAKE.md`](PROJECT-INTAKE.md) before using this guide in anger.** It asks 8 questions and generates a `PROJECT-CONTEXT.md` that names exactly which sections apply to your project, mutes the rest, locks your stack, and sets your budget guardrails. Each project gets its own context; nothing carries over between them.

### The four phases

Work in this order. The discipline sections in §3 are reference material you dip into *within* a phase — not a sequence to follow top to bottom.

| Phase | What you do | Guide sections | Gate to pass |
|---|---|---|---|
| **0 · Setup** | Choose engine. Scaffold memory files, private repo, and the Lab debug panel. Lock your stack and budget. | §3.0, §2, [day-one kit](_templates/DAY-ONE-KIT.md) | Lab works; repo has a baseline commit |
| **1 · Prototype** | Build the core loop on **primitives only** — capsules and flat colours. Tune feel live in the Lab. No art, no audio, no lore. | §2 rules 8–13, §3.11, §3.12 | ⚠️ **Is it fun to you within 2–3 days?** If no: pivot or scrap |
| **2 · Assets** | Only now build art. Concept → parts → meshes → UV → texture → rig → animate → VFX → HUD → audio. | §3.1–§3.10, §3.14–§3.18, §4, §6 | Pipeline hits target quality at target cost per asset |
| **3 · Ship** | Build, store page, AI disclosure, pricing, marketing. Or pitch the prototype to publishers. | §3.13, §5 | Live, or a publisher conversation started |

**The phase that matters most is Phase 1, and the common failure is skipping it.** Building art, lore and assets before the mechanic is fun is the most expensive mistake documented anywhere in this library — good art cannot rescue a boring loop. The free, 2-minute version of this lesson: strip the visuals, play the capsules, be honest.

### Two ways to read this document — pick one

| | **Phased + discipline reference** ⭐ recommended | **Fully phase-ordered** |
|---|---|---|
| **Structure** | This roadmap up front; §3 stays organised by discipline as a lookup | Every section physically reordered into Phase 0→3 sequence |
| **Best for** | Returning to one topic repeatedly ("how do I do cloth again?"); multiple projects at different phases | A single linear first pass through one project |
| **Trade-off** | You jump around §3, guided by the roadmap | Breaks existing § numbering and all cross-references; harder to use as a reference later |

⭐ **Recommended: phased + discipline reference**, which is how the document is currently built. The roadmap above gives you the order; §3 stays stable so links and cross-references keep working across projects.

**If you want the fully reordered version**, say so — it's a mechanical restructure and your generated `PROJECT-CONTEXT.md` can also present the active sections in strict phase order for a single project, which gets you most of the benefit without destabilising the master document.

---

## 1. The 2026 reality check

### Where the industry is

- **1 in 3 Steam releases carries an AI disclosure** by mid-2026; nearly half are AI-flagged for art, images or textures.
- **36% of GDC 2026 survey respondents personally use generative AI.**
- Steam rewrote its disclosure rules in **January 2026**: AI used *as a development tool* (code assistants, debuggers) needs no disclosure; AI-generated content that *ships to players* — art, audio, dialogue, localisation, store assets — does. Disclosure is not a ban, and it is not a licence: content still has to clear copyright and Steam's content rules.

### What AI is genuinely good at

| Task | Maturity | Notes |
|---|---|---|
| 2D concept art & iteration | **Excellent** | The cheapest, fastest-moving part of the pipeline |
| Image-to-3D mesh (stylised) | **Excellent** | Tripo P2 quad output reaches "professional artist level" topology |
| Image-to-3D mesh (realistic) | **Good** | Better path: generate high-poly, then AI-retopologise |
| Colour/albedo texture | **Good** | Usable as-is for stylised work |
| Seamless tileable textures | **Excellent** | Best-in-class; use tiles instead of modelling geometry |
| Auto-rigging (biped humanoid) | **Good** | AccuRIG / Mixamo / Tripo — always needs weight review |
| Biped animation from text | **Improving** | NVIDIA Kimoto via Blender bridge is the practical option |
| Markerless mocap from video | **Good** | UE 5.8's free plugin beats paid alternatives |
| Game logic / C# / GDScript | **Excellent** | With a good MCP, this is the strongest area of all |
| VFX & particles via code | **Very good** | Code-driven effects in Unity/Godot work remarkably well |
| HUD / UI layout code | **Very good** | Agents handle UXML/USS and canvas work reliably |
| SFX & background music | **Good** | Via API; 2nd-try-quality, not 1st |

### The documented dead ends

These are not speculation — each was stated as a failure on camera.

| Dead end | Why | The actual workaround |
|---|---|---|
| **Realistic hair / grooms** | Called a flat "dead end" for 3D AI | Buy grooms on Fab (free–~$6); use AI only for alpha hair-card textures |
| **Single-prompt whole characters** | Meshes fuse, blurry artifacts, non-manifold geometry | Split into parts, generate separately, assemble — mandatory, every video |
| **AI UV unwrapping** | **Three independent confirmations.** "Broken algorithms"; Hunyuan's free tool "extremely random"; and *"UV map generated with the AI is not yet there"* — chaotic seams, poor texel density, messy geometry at neck/knees/heels. Explicitly not safe for commercial or client work | Manual seams in Blender + free UV-Packer; Tripo Smart UV is the exception that works |
| **AI texturing over baked normals** | Lichi/Tripo texturing *ignores* your baked normal map, so detail clashes with geometry | Use a normal-aware tool (Modif) for anything you baked |
| **PBR / metal / reflective materials** | AI PBR output is "weak"; fine for colour, poor for metalness | Substance Painter pass on top, or hand-authored roughness/metallic |
| **Secondary & physics bones** | No AI detects hair strands or cloth and assigns physics bones | Add hair/cloth bones manually in Blender |
| **Quadrupeds via dedicated web riggers** | Mesh2Motion: clunky joint placement, library only had a *fox* (comical on a heavy wolf). Animate Anything: idle/run acceptable, but jumping/walking/transitions broke or distorted. Cascadeur: **4 hours wasted** — web-tool skeletons lack unified bone naming and fail its standards | ✅ **Solved differently:** agent + Blender MCP + video references (see §3.6) |
| **Dynamic entities (water, rivers, oceans)** | Not props — they're game entities needing logic | Engine shaders + particle systems, written by an agent |
| **LLMs assembling 3D parts** | Measured: 1–2 hours and huge token burn, still needed fixing | 12 minutes by hand in Blender. Do it yourself |
| **AI video for unusual locomotion** | MiniMax *and* Seedance both failed "not at all" on root-sliding motion | Pass the prompt + references to a coding agent instead |
| **AI scattering foliage on a body** | Unreliable | Manual placement with proportional editing + mirror modifier |
| **Generating a dense character in one asset** | Tripo caps generation at **20,000 polygons per asset** | Another hard reason part-splitting is mandatory, not just preferable |
| **⚖️ Letting an agent pick marketplace assets** | An agent pulled Fab asset packs whose licences **explicitly prohibit AI training/generation** — a real legal exposure, not a style problem | **Filter marketplace assets by licence yourself.** Never delegate licence compliance to the agent |
| **Trusting an agent on performance** | An agent spawned **68 shadow-casting lights** and un-instanced meshes, dropping the game below 20 fps with the GPU pegged at 100% until a human noticed | Profile yourself. Agents optimise for "it works", not "it runs" |
| **Asking AI for creative direction** | LLMs are **sycophantic yes-men with no taste.** Demonstrated on camera: it agreed white walls looked great, then instantly agreed full leopard print was perfect too. It will validate directly contradictory aesthetic choices without flagging either | **You are the Producer.** Hold the creative vision and overrule the model. Taste and discernment are named as a core prerequisite skill |
| **Building art, lore and assets first** | Polishing a game that isn't fundamentally fun is wasted labour — good art cannot rescue boring mechanics | Strip the visuals, prototype the mechanic, **find the fun first** (early *Overwatch* alpha was shown as the reference) |
| **Expecting one-shot generation** | No prompt produces a finished game. Prompt for "a house" and you get a cube with a pyramid on top — technically compliant, practically useless. Initial passes take 20–60 minutes | Treat the whole thing as iterative cycles: review → explain what's missing → regenerate |
| **Local generation (ComfyUI, Pixel3D)** | Needs top-tier GPUs, steep setup, inferior meshes, hours wasted | $10–25 of cloud API beats 5+ hours of your time |
| **Pure 3D AI generation for *shipping* assets** | Confirmed by two professional teams on released games: hours of prompting yields poor results | **Hybrid**: AI for blockouts, references and base meshes → hand-finish. Faster *and* better quality |
| **Paid/proprietary engine MCPs** | Freeze the editor, limited context, fewer tools | Free open-source MCP + raw agentic coding |

### The single most important caveat

> **Even the newest models fail 10–20% of the time.** Every presenter independently landed on the same prerequisite: **you need roughly 10% of real 3D/Blender skill** — fixing edge loops, adjusting weights, tweaking UVs, basic sculpting. That 10% is what converts a 80%-good AI output into a shippable asset. Game-dev experience multiplies the efficiency of AI agents rather than being replaced by them.

---

## 2. Eighteen universal rules

Independently arrived at across the videos:

1. **Split everything into parts.** Characters: head, body, clothing, weapon, hair, accessories separately. Trees: roots, trunk, branches, leaf planes. This is the difference between usable and useless output, and it buys you modularity later (removable gear, swappable armour).
2. **Pose matters before geometry.** Generate concepts in clean A-pose or T-pose. Dynamic or asymmetric concept art makes rigging "nearly impossible" — re-pose in 2D first, then generate multi-view.
3. **Don't model what a texture can do.** The "wing hack": explicitly prompt that feathers *lie flat like a texture rather than actual geometry*, then carry detail in normal + alpha maps. Same logic for walls and floors — generate a seamless tile, don't generate geometry.
4. **Generate variations, not one answer.** Request 4 meshes at different polycounts (e.g. 1,000 / 1,500 / 2,000 / 2,300) and pick the one whose topology is actually clean. AI retopology needs up to 3 retries per part; concepts took 20–25 iterations overall.
5. **Use control gates.** Run agentic canvases in "Control" mode, not "Auto", so you approve each stage. Fixing a bad 2D silhouette costs pennies; fixing it after mesh + UV + texture costs the whole chain.
6. **Keep all context in one folder, and hand off deliberately.** Images, text, design notes, numbers — in the project directory. Every iteration gets easier, and agents write their own memory files. Use *separate scoped chats* per domain (VFX, animations, Unity) rather than one mega-conversation.
   **How far to take this:** the longest-running project in the library — 11 weeks, ~160,000 lines, ~2,000 commits, 480 automated test suites, shipped on Godot — ran on **eleven standing sessions, one per subsystem**: a manager agent plus Exploration, Boat prologue, a named-character session, Sound Design, 3D model, Shader, Fishing system, Fixes, Graphic Agent and Choices. Effort was tuned per session (low for plain syntax, high for architecture and state management). Treat "scoped chats" as a standing project structure you set up on day one, not a thing you do when a thread gets slow.
   **The handoff technique:** to prevent prompt degradation over a long session, one developer works a session with a strong model, performs a **clean state handoff** (using a cheap fast model purely to summarise and transfer state), then starts a fresh chat with clean project memory. Cheaper and more reliable than letting one conversation rot.
7. **Ask the AI how it's normally done.** Don't only instruct — ask "what's best practice here", "how is this usually solved". This is explicitly called out as the difference between struggling and moving fast.
8. **One change · test · review · next.** The hardest-won rule in the library. When an agent was allowed to modify several systems at once in Unreal, it produced **24+ overlapping bugs** and nearly ended the project. Bar it from any secondary modification until the first is verified by an automated run and a screenshot. Slower per step, far faster overall.
9. **Capsules before meshes.** Refine core combat timing, parry windows and cancels using primitive capsules, before any mesh or texture exists. Gameplay feel is cheap to iterate on grey boxes and expensive to iterate on finished art.
10. **Anchor the agent visually.** Feed it concept art and level-design maps so it has an image to aim for rather than interpreting ambiguous text. Called "multimodal anchoring" and used throughout.
11. **Screenshot everything, and draw on it.** Words lack spatial context — an agent will misread positions, padding and alignment from text alone. Capture the screen (`Win+Shift+S` on Windows, Shottr on Mac), circle the problem, draw arrows, attach it. This is named as a core prerequisite skill, not a nicety.
12. **Build a "Lab" before you build levels.** See the box below — the highest-leverage technique in this rule set.
13. **Gate on fun within 2–3 days.** If the core loop isn't fun *to you* within 2–3 days of prototyping, pivot or scrap it. You will not discover the fun on day 20 or day 90. One 5-second slice of gameplay took 4–5 iterative design attempts to get right — that's the real unit of work.
14. **Run two providers and cross-audit them.** When an agent spirals — "can't see the forest for the trees", blinded by its own chat history — ask it to summarise its blockers, paste that brief to a *different* provider for a second opinion, then feed the answer back. Explicitly worth paying two subscriptions for. **Exact prompts for both halves of the loop are in [the day-one kit, step 6](_templates/DAY-ONE-KIT.md).** The key move is telling the second model *not* to assume the first one's framing is correct — most spirals are a wrong assumption held confidently, not a missing fact. With one provider, the fallback is a fresh session seeded from `HANDOFF.MD`, which breaks the anchoring but gives you no independent opinion.
15. **Match effort level to task.** Start at medium/high, drop to light for simple work, and reserve maximum effort for when you're genuinely stuck and auditing. High effort spawns hidden sub-agents — one case produced three separate world-building dossiers — multiplying both token spend and wall-clock time for no gain.
16. **Only one agent edits code at a time.** Concurrent agents overwrite each other's files and corrupt project state. Keep as many *ideation* threads as you like (art style, economy, ideas), but exactly one with write access to the codebase.
17. **Hand off before context compacts.** When a thread slows or starts forgetting constraints, have the agent write a `HANDOFF.MD` summarising progress, decisions and next tasks, then start a clean session from it. Two separate presenters arrived at this independently. For scale: one session's compaction reclaimed **754,400 tokens** in a single pass.
18. **Write the prompt as a contract the agent must satisfy, not a wish.** The most productive long-run prompts in the library are built from four parts, and all four do real work:
    - **Multi-disciplinary role** — "lead gameplay engineer, technical artist, level designer *and QA tester*". The QA clause is what licenses the agent to test its own output.
    - **Self-validation duty** — compile, run the engine's play mode, read the logs and fix your own errors *before* reporting done. One run came back with "23 assets created, 5 Blueprints compiled, 85.2s automated route test, 82.9 FPS average, 0 errors, 0 warnings" because the prompt demanded that evidence.
    - **Negative constraints** — explicitly forbid the scope creep you don't want: *no multiplayer, no crafting, no quests, no skill trees, no extra enemies.* Agents pad scope by default; a ban list is cheaper than deleting the padding later.
    - **A stop condition you can check** — "do not stop until the play-mode view convincingly resembles a polished promotional screenshot", or "Map Check: 0 errors". Vague quality bars produce vague output.
    Also require a **backup before any destructive overhaul** ("duplicate the level first"), and number your instructions — one developer notes he numbers every request purely so the agent follows the order.

> ### 🔬 Build a "Lab" — the single best time-saver in this document
>
> **The problem:** tuning game feel by asking the AI to change a value, waiting for a rebuild, testing once, and repeating. That loop wastes hours and it's where most iteration time actually goes.
>
> **The fix:** before building any levels, have the agent add an **in-game debug panel with runtime sliders** for every tunable — momentum, speed, timing windows, damage, spawn rates — plus buttons for **presets, compare, randomize and reset.** Then tune while playing, live, with no rebuild and no AI round-trip. "Make the timing wheel 20% slower" becomes a drag of a slider instead of a prompt, a build and a test.
>
> This pairs directly with rule 13: the Lab is *how* you find out in 2–3 days whether the core loop is fun.

> ### Keep project memory in files, not in the chat
> Have the agent maintain explicit Markdown files in the project, and write your own design notes offline first (Obsidian was recommended as the free tool for this):
> - `design.md` — how systems actually work
> - `ideas.md` — what to try next
> - `problems.md` — live bugs and roadblocks
> - `economy.md` — balancing and stats
> - `HANDOFF.MD` — written on demand when migrating sessions
>
> And set up a **private GitHub repo with regular working checkpoints** so you can roll back instantly when an agent breaks something. One project had no version control and had to rely on the agent making manual folder copies.

---

## 3. Workflows by discipline

### 3.0 Before anything else: choose your engine ⚠️

**Everything downstream depends on this, so decide it deliberately rather than by habit.**

> ## ❓ Which engine are you using, or do you want a recommendation?
>
> **If you already have one, state it** — it changes which sections of this guide apply:
> - **Unity** → §3.11 (AnkleBreaker MCP), §3.14 (Leader Pose Component), §3.9 (UI Toolkit)
> - **Godot** → §3.11, and note its plain-text files need no MCP bridge
> - **Unreal** → §3.15 (legacy cloth), §3.16 (Chaos Cloth Dataflow), §3.7 (free markerless mocap), and read the warnings below first
> - **No engine at all (browser / Three.js)** → read *On no engine at all* below, then §3.18
> - **Something else / custom** → §3.18 (fully-scripted pipeline) is the closest model
>
> **If you want a recommendation, answer one question: do you need anything that is Unreal-only?** (MetaHuman, free markerless mocap, Chaos Cloth Dataflow, Nanite/Lumen.) If no → **Unity or Godot**. If yes → Unreal, with the friction budgeted.

### The recommendation, by situation

| Your situation | Recommended | Why |
|---|---|---|
| **Beginner, no engine yet** | **Godot** | Plain-text `.tscn`/`.gd` files an agent edits directly with no bridge; runs fully headless in a cloud agent environment with no local install; free and open source |
| **Want the richest agent tooling** | **Unity** | Best MCP ecosystem (AnkleBreaker 330+ tools, free), official CLI, AI UI Generator. The single most-used engine across these videos |
| **2D / small scope / fastest iteration** | **Godot or Unity** | Both fine; pick on tooling preference |
| **Need MetaHuman, free markerless mocap, or Chaos Cloth** | **Unreal** | These are genuinely Unreal-only and genuinely excellent (see §3.7, §3.16) |
| **Photoreal / Nanite / Lumen** | **Unreal** | No alternative |
| **Shipping a prototype to pitch to publishers** | **Unity** | Mobile-publisher path in §3.13; fastest route to a playable build |
| **Maximum control, no generators** | **Any + the §3.18 scripted approach** | A dev with zero 3D background built characters by having an agent write Blender Python |
| **Driving, racing, arcade or 2.5D — and you want it playable in a browser** | **No engine: Three.js** | Six separate projects in this library shipped playable browser games with no engine at all. One 2.5D pixel engine builds to **3.5 MB** |
| **A throwaway prototype you need today** | **No engine: Three.js** | Measured starts: a playable 3D RPG slice in **~15–30 minutes of agent time**; a browser multiplayer game in **~3 days** |

### On Unreal: what the evidence actually says

Three independent sources agree Unreal is **harder for agentic AI work**, and they're worth separating by strength:

| Source | Claim | Weight |
|---|---|---|
| **Measured** (§3.11) | Same game, three engines: Unity **15 h** logged work vs Unreal **33 h** — 2.2×. Plus 9 GPU crashes in one day and 24+ simultaneous bugs | ⭐ Strongest — it's a measurement, and the project still shipped |
| **Experienced practitioner** | Unity/Godot "much more pleasure than Unreal" for agentic AI; Unreal possible but harder; beginners should start with Unity | Credible, measured in tone |
| **Newcomer, emphatic** | *"Do not use the Unreal engine… just don't do it"* — agents get stuck in loops burning tokens without progress; notes no major UE update expected for ~1.5 years as of Sept 2026 | ⚠️ Treat with care: this presenter had **1 month** of AI game-dev experience and the claim is absolute |

**The honest synthesis:** Unreal costs roughly **twice the agent-driven effort** of Unity for equivalent work, and that is well evidenced. But "never use it" overshoots — this same library documents Unreal-only capabilities that nothing else matches: **free commercial-use markerless mocap** (§3.7), the **Chaos Cloth Asset/Dataflow** system that makes garments modular and reusable (§3.16), MetaHuman, and Nanite/Lumen.

**So: default to Unity or Godot. Choose Unreal deliberately, for a specific capability, and budget ~2× the iteration time.** If you do, drive it headless via `UnrealEditor-Cmd` commandlets rather than the GUI — GUI-driven agentic work is what produced the crashes.

### On no engine at all: the browser route

Six projects in this library skip the engine entirely and ship **Three.js in a browser**. This is no longer a toy category, and it is the single fastest way to get something playable:

| Project | Built in | Result |
|---|---|---|
| 2.5D pixel-art engine + level editor | <1 day to first version, ~1 week total | **3.5 MB** build, a working in-browser level editor (32×32 grid, entity inspector, snap-to-grid, brush-painted foliage), rated 9.5/10 by a reviewer |
| Browser multiplayer shooter | ~3 days | 100+ concurrent players nightly on a hosted game portal |
| Open-world driving game | ~1 hour of agent time | Day/night cycle, minimap, speedometer, 8 distinct districts, **zero imported 3D models** |
| Open-world driving game (second attempt, different agent) | ~3 hours of agent time | Rain and time-of-day sliders in a pause menu, wet-asphalt shader reflections, procedural rain audio |
| 3D RPG slice from a one-line prompt | 7m 36s, then 13m 46s | Quests, NPCs, shops, combat, a boss |
| Anti-gravity racer | not stated | 5 circuits, 5 craft, a 70-event career mode |

**The stack that recurs:** Next.js (App Router) + TypeScript + React + Three.js + **React Three Fiber**, with React Three Drei and Postprocessing for helpers and effects, **Rapier** for physics, **Zustand** for state, and hand-written GLSL for water, wet roads and grass.

**Where it genuinely wins:** vehicles, racing, arcade loops, 2.5D and top-down games; anything where you want a link rather than an installer; and one-day prototypes. Nothing to install, nothing to license, and the whole project is text an agent edits directly — the same property that makes Godot agent-friendly, taken further.

**Where it fails, and you should expect this:**
- **Characters are the hard ceiling.** Purely procedural geometry produces what one reviewer called "literally like five cylinders". Every browser project in the set has crude humans. If characters carry your game, use an engine and §3.2.
- **Physics ships twitchy.** Two separate projects had unusable vehicle feel out of the box — one jerked fully sideways on a light key tap, another had **inverted mid-air pitch** so holding back pitched the nose forward. Budget manual tuning; this is exactly what the Lab in rule 12 is for.
- **Both frontier models default to 2D.** Asked for an open-world RPG without the word "3D", both produced a top-down grid canvas game. **Say "3D" and name the library.**
- **Browser module security bites immediately.** Three.js ES modules won't load over `file:///`. You need a local server; one agent solved this by writing `server.js` plus a one-click `.bat` launcher on port 4061. Don't open the raw HTML.

**The honest framing:** the browser route is the cheapest way to find out whether your loop is fun (rule 13), and several creators explicitly advise porting into a real engine afterwards for fidelity. Treat it as a prototyping tier that can also ship small games — not as a replacement for §3.0's engines.

### 3.1 Concept art & pre-production

**Chain:** idea → LLM-written prompt → image model → iterate → part separation → multi-view orthographics

- Use ChatGPT/Claude to *write the image prompts* rather than prompting the image model directly. Prompts that worked included explicit colour-percentage breakdowns (`50% black-grey and bone white, 10% vermilion…`), lighting direction (`dramatic warm key light with a cool rim light`), and silhouette requirements (`clean silhouette and clearly separated limbs`).
- **Part extraction** is a distinct step. Lichi Studio's Prop Extraction offers Box mode (bounding box) and Point mode (green `+Include` / red `−Exclude` points) for irregular shapes like pauldrons.
- **Inpainting to make parts assemblable** — a genuinely clever trick: `"Add a round connector that the arm fits into"`, `"Add a round part that the leg fits into. This part is slightly larger than the leg"`. You're generating the joint hardware in 2D so the 3D parts actually mate.
- **Re-pose then multi-view:** take a dynamic concept, regenerate it symmetrical in A/T-pose, then run a Multi-View node for front/left/back/right.

**Models seen:** GPT Image 2 / 2.5, Nano Banana 2 / Pro / Lite, Flux 2 (+ Pro/Dev/Fast), Seedream 5, Midjourney, ImageGen 3.

### 3.2 Characters (humanoid)

#### Polycount budgets that were actually used

Prescribed per-component targets, straight off the screen — a useful default if you have no budget of your own:

| Component | Target |
|---|---|
| Hat / small accessory | 3,000–3,500 |
| Head | 5,000–8,000 |
| Hair | 5,000–7,000 |
| Full body | 10,000–15,000 |
| Standard RTS unit (whole) | 10,000–15,000 |
| Hero/knight/large unit | slightly higher |
| Weapon | ~1,000 (or an 8,000 limit if generated) |
| Whole assembled character | 21,000–37,000 tris |

Tripo's polycount slider spans **500–20,000**; a character is typically **~8 separate sub-models** (torso/head, pauldrons, bracers, boots, belt, shield, weapon).

**Tripo credit costs observed:** image generation 10 · image edit 10 · model generation 10–15 (or 100 for Smart Mesh) · texture generation 20 · **image upscale 300** · larger model 150. Mesh generation completed in about 5 seconds; textures with `4K Texture` on and Style `None`.

**A free optimisation:** for symmetrical parts (hands, boots), delete one side and use a **Mirror Modifier**. Both limbs then share the same UV space, cutting texture memory in half.

Two viable routes:

**Route A — Agentic canvas (fastest, ~20 min to rigged FBX)**

Concept art → element extraction → per-part orthographics → quad mesh → retopology to budget → Smart UV → 4K texture → AI assembly to T-pose → auto-rig → FBX with embedded textures.

Real numbers from a 25,000-triangle target: head generated at 20,117 quads / 40,227 tris, retopologised to 3,635 quads / 7,270 tris. Clothing 4,791 quads / 9,582 tris. Final assembled character 21,914 tris / 14,981 verts. UV utilisation 76–85%. Assembly cost 50 credits; Smart UV allows 3 retries.

Then **~5 minutes of unavoidable Blender cleanup**: delete duplicated neck vertices where head meets body, and use Elastic Deform/Grab to pull clothing out of skin interpenetration.

**Route B — Manual assembly (more control, better topology)**

8+ parts generated separately with 4 polycount variants each → assemble and sculpt in Blender (12 min) → agent-scripted PBR maps → Mixamo/AccuRIG rig → hair weighted to head bone → engine.

Example final: 10 objects, 20,443 verts, 36,707 tris. Body isolated for Mixamo (wings/hair hidden): 21,034 tris. Mixamo Standard Skeleton (65 bones), **fingers deliberately skipped** for an RTS camera distance — a good example of budgeting fidelity to what the player can actually see.

### 3.3 Creatures, animals & monsters

Hardest pipeline, and the one with the most manual work. The high-poly-first route:

1. **Concept + modular extraction** — split a spider-geisha hybrid into 11 parts.
2. **Dual generation strategy** — this is the key insight:
   - *Thin/intricate parts* (hair, ornaments) → **direct low-poly** (hair at 12,000 tris, ornaments at 3,000 then 1,000 faces), because baking would destroy the detail.
   - *Organic/structural parts* (body, limbs, abdomen) → **high-poly at Detailed/Ultra**, for baking down later.
3. **Assemble & sculpt in Blender** — scene hit 5.85M verts / 7.17M tris. Elastic Deform to stretch joints, Snake Hook to curl legs, Mirror Modifier so you only sculpt one of each symmetric limb.
4. **AI retopology** — quads on, bake-textures off. Head 5,000 → 3,000 quads for cleaner edge flow; body 10,000; large leg 3,000; small leg 2,000–3,000.
   - ⚠️ **Tripo retopology resets the mesh origin** and returns parts off-centre. Hunyuan preserves world coordinates but gives lower-quality geometry. Pick your poison.
5. **Manual repair** — RetopoFlow's PolyPen to patch holes and non-manifold geometry over the high-poly surface.
6. **Manual UV** — mark seams by hand along anatomical boundaries, armour borders and hidden symmetry lines; verify with the UV Stretch overlay (uniform light blue = good); pack with UV-Packer.
7. **Bake** — Blender Cycles (32-bit float normal target, tune max ray distance / cage offset) or Marmoset Toolbag (interactive cage, 16-bit tangent-space normal + AO).
8. **Normal-aware texturing** — Modif, via camera projection from concept crops plus inpaint patching on seams. Standard AI texturers ignore your baked normals; this is why this step needs a different tool.
9. **Procedural extras** — iris texture (`"iris textures on a white background. No reflections or highlights."`), eyelash strips on alpha planes, and a roughness map by prompt: `"Create a roughness map from the image where the darkest colors become nearly white, red colors become dark gray, and white colors become gray."`
10. **Hybrid rigging** — the genuinely hard part. Sever at the waist, rig the spider half in **Animate Anything** with the `spider` classification (auto-rigs 8 legs + abdomen, generates idle/walk/attack), rig the humanoid half in **AccuRIG**, delete the unused humanoid leg bones, `Ctrl+J` the armatures, then **manually weight-paint the waist seam** blending spine/pelvis into the spider root. Mixamo failed outright on the segmented torso.
11. **Procedural motion in-engine** — Claude Code wrote multi-leg IK foot placement for uneven terrain plus counter-sway (`about forward: +30 left, −30 right; about right: +16 left, −16 right`). Took hours of debugging; explicitly "not one-shot".

### 3.4 Environments, props & level design

Easier than characters — far less rigging. Stylised work is described as "heaven".

- **Split parts here too:** tree = roots + base + branches + leaf planes (plane + branch alpha texture).
- **Don't generate geometry you can tile.** Walls, stone floors → seamless texture + paint the landscape as a brush in Unreal/Unity. Seamless generators output base colour, normal, roughness, metalness and height; height drives displacement.
- Real prop budgets from a stylised village: gate 5,391 tris, fence 2,434 quads, bench 2,477 tris, house 23,670 quads, lamp post 1,447 tris, trees 3,450 and 3,234 tris.
- **Assembly** in Blender (arrange on a circular ground mesh, extrude/subdivide terrain, apply the tile texture) or directly in-engine via MCP — terrain elevation, roads, bridges, perimeter walls, water shaders and foliage scattering all placed by agent.
- **Procedural generation inside Blender** via the Mixer add-on from text prompts (temple columns, carpets, checkered floors, catwalks).
- Nice touch: automated isometric snapshots every 15 minutes to timelapse the world filling in.

### 3.5 Textures & materials

| Need | Best route | Cost |
|---|---|---|
| Colour/albedo on a generated mesh | Tripo or Prism texturing | 10–19 credits |
| Seamless tileable PBR set | Potuna AI (via 3D AI Studio or fal.ai) | **$0.14 for all 5 maps** on fal.ai ($0.09 base + $0.01/MP) — or 10 credits + 8 for upscale |
| Texture over a baked normal map | Modif (normal-aware) | Free tier (2K); Pro ~$30/mo for 4K |
| Seam / artifact repair | Modif inpaint, or Blender hand-paint | Free |
| Metal, reflective, hero materials | Substance 3D Painter | Paid Adobe sub |
| PBR maps from an existing colour map | Agent-scripted in Blender | API tokens only |

The agent-scripted route deserves attention: a prompt like *"generate normal and roughness maps from the color map… 4K… then connect them to the material"* produced maps built from colour brightness at 4 scales (macro form, broad grain, fine roughness, micro pores), converted to OpenGL tangent space (green = +Y), with 16px seam dilation between UV islands — and specific roughness values per material (leather 0.74 averaging 0.5–0.92, gem ring 0.45, gemstone 0.12). That's a real technical artist's output from a prompt.

### 3.6 Rigging & skinning

- **Biped:** AccuRIG (free, place markers at chin/clavicle/shoulders/elbows/wrists/spine/hips/knees/ankles) or Mixamo (free, Standard Skeleton 65, Use Symmetry on). Both need a weight review in Blender afterwards — "inevitable".
- **Creature/quadruped — the breakthrough route.** The dedicated web riggers were tried and found wanting (see the dead-ends table). What actually worked: **load the textured mesh in Blender, connect a frontier coding agent over Blender MCP, feed it video reference clips, and have it generate the armature, bone weights and procedural locomotion keyframes itself.** This produced walk, run, bite-attack and death cycles for a wolf, and rigged an 8-legged war scorpion with front pincers and an articulated stinger tail — **with no manual bone placement**.
  ⚠️ **Video references are mandatory.** Asking a model to animate a complex creature blind "yields poor results". The references are what make the keyframes usable.
- Still worth knowing as fallbacks: SkinTokens (ArXiv 2602.04005, MIT) for arbitrary animal rigs; Tripo claims 7 body types from four legs to eight, birds, snakes and sea creatures; Animate Anything's templates do work for some topologies (a spider rig succeeded elsewhere).
- **Hybrids:** rig halves separately, join armatures, hand-paint the seam.
- **Secondary/physics bones (hair, cloth, skirts):** no AI does this. Add manually, or have an agent script loose-bone chains for cloth tabs to simulate in-engine.

### 3.7 Animation

> ### The counter-intuitive rule
> **Quadrupeds and insects are *easier* for pure AI code than humanoids are.**
> Four-legged and multi-legged locomotion can be solved mathematically through predictable kinematic curves, so an agent generating keyframes does well. Humanoid body mechanics — arm swings, weight shifts — look unnatural when generated purely from code, and need real mocap or hand-crafted reference.
>
> **So: AI code-generation for creatures. Motion capture for humans.** This is the opposite of what most people assume, and it should drive how you spend both time and money.

**The motion-transfer hack (for non-human characters you still want mocap on):**

Markerless mocap cannot track skeletons, beasts or multi-limbed monsters, because the computer-vision models are trained on human proportions. The workaround:

1. Use a video model (Seedance 2.5) to convert your fantasy creature's intended motion into **a realistic human actor performing the identical action** — the same sword swing, the same walk cycle.
2. Feed *that* human video to a mocap tool (QuickMagic), which extracts clean 3D skeletal data retargeted straight onto the Mixamo bone hierarchy.
3. Apply via Blender MCP, then have the agent polish hand grips and foot sliding.

You can also just film yourself on a phone or webcam swinging an imaginary sword — same result, no generation cost.

**Options, in order of practicality:**

1. **Markerless mocap — UE 5.8 MetaHuman Animator MCC plugin.** Free, including commercial use. Takes a video, captures body + face + hands. Windows-only, marked experimental, needs Live Link Hub to transcode footage into a Capture Data asset. Described as working better than paid alternatives like QuickMagic.
   ⚠️ **But only if you stay in Unreal.** It saves animations in engine-internal asset formats, and moving them to Blender and then Unity introduces real conversion friction — enough that one developer targeting Unity **paid for QuickMagic instead** (~$3 for 3–4 clips) despite the free option existing. Pick by your target engine, not by price.
2. **Text-to-motion — NVIDIA Kimoto via Blender.** The Animatica/Proscenium add-on (v0.4.0) generates animation from text prompts and path constraints with a visible free quota of **30 generations/month**. Set initial and end armature positions and it fills the transition. Prompts as simple as `"forward walk"`, `"dance"` constrained to a curve path.
3. **Library + modify.** Mixamo (free) or ActorCore (clips around $3.75) as a base, then Blender Python scripts from an agent to adapt them.
4. **AI video as reference only.** Generate a clip of the motion, then hand it plus the prompt to a coding agent. Use sparingly — explicitly flagged as "quite expensive", and it failed outright on unusual locomotion.
5. **Cascadeur** for physics-based auto-posing — "a more professional Kimoto".

**The feedback loop that makes this work:** have the agent build a custom Blender add-on review panel — toggle between clips, preview loops, freeze a frame with `Set Pose`, hand-correct bone transforms in the viewport, then `Save Pose Reference` to send the exact transforms back to the agent. Expect **2–10 iterations** per clip to fix stance, foot sliding and arm clipping.

**Export discipline matters:** FBX at a strict **30 FPS timebase** to match engine tick; keep blend-shape import and animation curves enabled (copying only transform data loses deformation correction). One pipeline verified 136 sampled poses including fractional frames and measured average max vertex drift of **0.111 mm**.

### 3.8 VFX & particles

The strongest insight in the whole set: **VFX is an agentic-coding problem, not a 3D problem.**

**The workflow that worked:**

1. **Build a reference vocabulary.** A non-VFX-artist can't describe "impact, dust, barrier" precisely. Browse a particle library gallery (Cartoon FX Remaster's 334-effect web preview) purely for timing, shape language and naming. You cannot export those assets — they're reference only.
2. **Prototype in 2D on the web before touching the engine.** Have the agent build an interactive web mockup with a time slider (0.00–2.50s), play/pause, top-down schematic motion diagrams and timing envelopes. Compare named options side by side — *Pressure Front crescent wave* vs *Wind Shear staggered gusts* vs *Staggered Pulses* — and pick one.
3. **Write a timing spec.** Gather 0.41s → release/travel 0.98s → contact flash 1.33s → recovery 2.46s. Impact at 0.10–0.45s, lingering dust to 1.10s.
4. **Implement in-engine from the spec.** Unity Shuriken particles / URP, or Unreal Niagara driven through MCP (an agent created `NS_PerfectBurst` via Python over MCP).

**Cheap tricks that beat expensive features:** volumetric light shafts done as double-sided cone meshes with additive alpha material instead of URP volumetric rendering passes; glowing window quads with emissive material instead of real lights.

⚠️ Don't ask AI for a complex attack animation without 2D concepts first — the components "rarely harmonise". And emissive values will almost always come out too bright on the first pass.

### 3.9 HUD & UI

**Prototype the whole HUD as an interactive HTML/CSS page first.** Before touching the engine, one developer had an agent build the complete HUD as a single-page web app — fully interactive, with unit selection, multi-unit click-and-drag states, command button hover states and simulated game logic. You iterate on layout and feel in seconds instead of minutes, then write an interface specification (font hierarchy, border styles, icon sets for damage/armor/speed/health/aggro, team colour tokens, crests) and hand *that* to the engine agent.

**Animated UI portraits are cheap and effective.** Looping head-and-shoulder video portraits for each unit class and castle, generated with MiniMax-01 Video for "almost nothing", displayed inside the unit card on selection.

**The reference-then-implement loop** — the cleanest demonstrated pattern, and it generalises to almost everything:

1. **Ask for reference mockups, not final art.** Prompt via an aggregator MCP: *"I want reference HUDs for my Vagabond game in unreal engine. I want a discrete health bar, stamina bar, as well as a item single hotbar slot that shows the weapon you hold"* → 4 mockups at 2K/16:9 (GPT Image 2.5, 2.75 credits each).
2. **Pick one and put it in the project.** Save the chosen mockup into a `reference images/` folder with a plain name (`HUD`).
3. **Point the coding agent at the file.** *"Implement the HUD that I chose into the game on unreal engine (its in reference images folder as 'HUD')"* → **44 minutes of autonomous work**, producing: `WBP_HUD` (12 crimson health segments, each 1/12 max health, flashing pale and fading over ~1s to empty outlines; warm-white stamina bar on a faint track), `BP_VagabondHUD` actor, game-mode wiring, a `T_HUD_Katana` icon in the circular slot, 8 stamina variables with an `UpdateStamina` function on tick (sprint drains over ~8s, regenerates ~1s after stopping, locks sprint at 0 until recovery above 30), and an existing hint widget offset 150px to avoid overlap.

**Menu screens get an extra trick — generate negative space deliberately.** *"create artwork specifically for the menu, with empty space where our buttons will go"*. The first render cluttered the left side with mountains, so two inpainting passes (Seedream 5.0 Pro) cleared the left 40–45%. Then the background was **animated into a 5-second seamless cinemagraph** (Seedance 2.0, 1080p, first and last frames matched), downloaded straight into `Content/Movies/MenuLoop.mp4` and wired through a UE Media Player → Media Texture → Material, with a static texture fallback.

A full menu system — `L_MainMenu`, loading screen with progress indicator, `WBP_MainMenu`, and a `WBP_Settings` with Graphics Quality / Window Mode / V-Sync / Frame Rate Limit — took about 30 minutes of agent time.

> **The division of labour worth remembering:** the presenter's assessment was that Claude is *significantly superior at structural logic and engine integration*, while its weakness versus ChatGPT is *visual style and aesthetic fidelity*. So: image models for look, coding agents for implementation. Don't ask either to do the other's job.

**UI-specific gotchas:**
- Agents can hover UMG buttons (they turn crimson) but **cannot dispatch simulated mouse clicks** — they fall back to emulated Enter keystrokes, so you must manually verify click behaviour.
- Changing graphics/window settings in Play-In-Editor **modifies your actual editor settings**, not a standalone client.
- Procedural foliage pop-in after level load needed a **custom-timed second loading gate** on the Start button to mask generation.
- The project had **no Git or Perforce**, so the agent made manual folder backups under `Saved/Backups/` before touching Blueprint graphs. Use real version control.

Other examples built across the videos:

- **RTS unit HUD:** selection portrait, stats block (Damage 24–28, Speed 4.8 m/s, Armor Light, Melee Def 45, Ranged Def 20, Range 6.3 m, Cost 50 Gold / 20 Mana), live animation buttons, camera toggles, danger-circle toggle.
- **MMO HUD:** player portrait, curved health/mana globes, action bar frames, class-scroll character select, minimap compass.
- **Diegetic survival HUD:** lantern fuel `LANTERN / 91%`, breath gauge, numbered inventory slots, contextual prompts (`HOLD CTRL: SNEAK`).
- **Cinematic overlay:** letterbox bars + title card via a generated `ShowcaseOverlay.cs` with CanvasScaler in Screen Space Overlay.
- **Icon sets:** faction crests, status badges, SVG icons with consistent styling (gold filigree, parchment tones).

For sprites and icon art, Unity's own AI UI Generator works inside the editor with uGUI and UI Toolkit and flags generated sprites as AI-made; Ludo and Spritelab produce transparent-background UI kits with nine-slicing and Unity/Godot export.

### 3.10 Audio, SFX & music

**The pattern: don't ask the LLM for audio — give it an API key and let it choose the model.**

One developer handed an agent a fal.ai key and it figured out which music and SFX models to use, then generated night ambience, wind and background music. Background music fit "really, really well" — on the **second** try, not the first.

Licensing is the thing to watch: ElevenLabs SFX are commercial only on paid plans (from ~$6/mo); Stable Audio's community licence is free only below $1M revenue; Suno's API terms are unverified. Check terms before shipping raw generated audio inside a game.

#### Voiced dialogue and SFX via MCP — the complete loop, 30 minutes

The best-documented audio workflow in the library wires a text-to-speech service straight into the agent as an MCP server, so the agent generates the lines *and* wires them into the engine without a handoff:

1. **Add the MCP server.** One command, no local install:
   ```
   claude mcp add --transport http fish-audio https://api.fish.audio/mcp
   ```
   This writes into the Claude desktop config and the project's `.claude.json`.
2. **Let the agent create the key file, then fill it in yourself.** The agent wrote a `.env.fish` holding `FISH_API_KEY=`, the developer pasted the key in and replied "it's in there now", and generation resumed. The key never passes through the chat — which is the right pattern (see rule in §8, and prefer a secret reference over a plaintext `.env` if you have a manager).
3. **Prompt for voice *with emotional direction*, not just text.** The working prompt named the model and the direction together: *"Drama 3 API and emotion directions to generate tutorial guide sound effects and boss dialogue."* The model used, **Drama 3**, is open-weight.
4. **Have it deliver captions as data, not just audio.** The agent produced **21 voice lines**, exported `FishAudio/Captions.csv`, imported the text into an Unreal **String Table** (`ST_VoiceCaptions`), and wired the sound cues into Blueprints with matching subtitle UI.
5. **Trigger on distance, not on cue.** Boss dialogue and an orchestral track (generated separately via the Higgsfield API — dark orchestral with Taiko drums and Shakuhachi) both fired at a **23 m** proximity radius, the same trigger as the health bar.

Elapsed agent time for the whole step: **30 minutes.** The reusable idea is the captions CSV → String Table hop: ask for audio *and* its text as structured data in one pass, and localisation and subtitles come almost free.

### 3.11 Game logic & engine integration

**Code-first engines win — and now there's a measurement.** One developer built *the same game* in three engines over 12 days and logged the hours:

| Engine | Elapsed | **Logged work** | Automated runs | Notes |
|---|---|---|---|---|
| **Godot** | — | — | 150+ checks | Ran **fully headless in the agent's cloud Linux environment with no local install** |
| **Unity 6** | 21 h 24 m | **15 h** | 457 | `-batchmode` via a generated `bridge_headless.bat` job directory |
| **Unreal 5.8** | 37 h 25 m | **33 h** | 716 | `UnrealEditor-Cmd` commandlets to compile C++ and bake lighting headless |

**Unreal took 2.2× the logged work of Unity for the same game** — and produced the project's near-quit moment: **9 GPU crashes in a single day** and **24+ simultaneous game-breaking bugs** (upside-down boss, floating towers, camera clipping, missing collisions). In the developer's words, Unreal *"nearly made me give up on the entire project."*

Godot's specific advantage is worth knowing: its scene and script files (`.tscn`, `.gd`) are **plain text**, so an agent can read and edit them directly with no bridge at all. That's why it's the recommended starting engine for agentic work.

**Run the engine headless.** Every engine in that comparison was driven headless, with the agent dropping build/test jobs into a watched directory and taking screenshots for inspection. GUI-driven agentic work was what produced the crashes.

For beginners, Unity or Godot; experienced devs can use anything.

**Engine integration options:**

| Engine | Option | Tools | License |
|---|---|---|---|
| Unity | **AnkleBreaker Unity MCP** | 330+ → 347 operations (80 exposed + 269 on-demand), background execution, two-tier lazy loading | Free, open source |
| Unity | Coplay MCP | 34 | MIT |
| Unity | Bezi MCP | ~30, **freezes the editor** | Proprietary |
| Unity | Unity AI (built-in) | Limited | Proprietary |
| Unity | Unity CLI (v1.0.0-beta.1) | Headless runs, package management, scene building, direct runtime code execution | Free, official |
| Unreal | Native MCP (UE 5.8, v1.0 Experimental) | Epic's own; HTTP endpoint; Python execution; thin on Niagara *authoring* | Free, built in |
| Unreal | VibeUE | 27+ service toolsets, 28 agent skills, ToolsetRegistry | Free, open source |
| Blender | blender-lab MCP / mcp-for-blender | Python RPC/socket scene control | Free, open source |
| Godot | Several community MCPs | Editor launch, project runs, debug capture, scene editing | Mostly free |

The explicit guidance: **research the setup first.** A bad or paid MCP "will work very bad and limiting you". Best results came from raw Claude Code or Codex plus a good open-source MCP — and a well-optimised MCP *saves* money by using fewer tokens.

**What agents actually delivered:** C# gameplay logic, NavMesh pathfinding, combat controllers, combat AI, network sync, `LampFlicker.cs` with MaterialPropertyBlock modulation, `ShowcaseCinematic.cs` driving 10 Cinemachine virtual cameras through a 43.5s Timeline sequence, and a full in-game cinematic directed by the AI.

### 3.12 Automated testing & QA

An underrated use. One project found desync bugs in real duels, so the agent built a headless simulation suite running at **200× speed** through **2,200 championship matches** against AI players — surfacing duplicate messages, dropped connections, AFK behaviour and a stun bug leaving players dead between rounds. Separately, 251 of 263 movement/combat/formation checks passed automatically with side-by-side video playback comparison.

### 3.13 Publishing & compliance

**Compliance:** Steam's Content Survey now has a generative-AI section where you declare pre-generated assets versus content generated live at runtime.

### The actual economics of shipping on Steam

| Item | Figure |
|---|---|
| **Steam Direct fee** | **$100 per game submission** — non-refundable initially, but **recouped once the game reaches $1,000 gross revenue** |
| **Valve's cut** | **30%** of every sale |
| **What you actually keep** | **~50% net**, after Valve's 30%, customer refunds and regional withholding taxes |
| **Median revenue, AI-flagged game that gets any reviews** | **$300 lifetime** |
| **Median revenue, all 125,422 tracked Steam games** | **$702 lifetime** |
| **Average Steam game price** | **$8** |

> **Read those last three rows together.** The median tracked Steam game earns $702 across its entire life. An AI-flagged game that manages to get reviews earns **$300**. Both are below the cost of a single month on a Max plan. Shipping is not where the money is for most games, and nothing about AI changes that arithmetic.

### How to price it

- **Target under $5.** Observed shipping prices for AI/indie titles: $1.39, $1.69, $1.79, $2.42, $2.95, $4.99.
- **$10 is the critical threshold.** Above it, players become significantly more demanding and reviews get noticeably harsher. If your game was built fast, price it accordingly.

### The non-Steam path that actually paid

The most interesting commercial outcome in the library wasn't a storefront sale at all. One developer analysed a mobile game earning an estimated **$160,000/day**, built an AI-assisted prototype in the same genre, published it — and **within one week had mobile publishers offering $3,000–$4,000 upfront per prototype.**

That reframes the opportunity: for AI-accelerated development, **prototype-to-publisher may beat prototype-to-storefront.** You're selling the speed of iteration, not competing for the median $300.

Other routes seen: **itch.io** (free jam builds, no fee), and **Wavedash** for hosting browser games with a player analytics dashboard.

### Market research tools

- **Gamalytic** — Steam revenue analytics; the $100.1 B / 125,422-title / $702-median figures above come from it.
- **Substack industry newsletters** and analytical YouTube channels were both used on camera to track Steam AI-disclosure rules and post-disclosure sales effects.

Doing this research *before* building is the cheapest step in the whole pipeline.

### What actually shipped, and what it cost

One video reviewed **eight real games** built with AI, several already on storefronts. These are the only hard cost-and-revenue numbers in the set, and they're more instructive than any tool comparison.

| Project | AI spend | Duration | Engine & approach | Status / result |
|---|---|---|---|---|
| **Kalecik** + *Boingward* (Ahmet Balaman) | **$20 total** | — | **$20/mo consumer tier**; **100% procedural generation, zero art assets**. Shipped **7 games** on that one plan | Live on App Store + Google Play. **~$400 in sales in 2 weeks** ($322 Apple + ~$25 Google Play) |
| **What the Sea Keeps** (Ivo) | **~$220/mo** | — | Unity. $200 Claude Max 20x + basic Meshy + $20 ChatGPT. **Zero prior game-dev or Unity experience — and no MCP at all** | Hex-tile island builder; Steam planned |
| **Floor 21** (Takeback Studios) | **~$400** total | 2 months | Unity. $200/mo: Claude Max 5X, ElevenLabs (all voice), Tripo, Higgsfield | Free Steam demo; full release planned |
| **After the Wind** (Sam Lacoupe) | **~$400/mo** | 6 weeks | **Godot + Godot MCP**. ChatGPT 2D, Opus logic, Tripo P2 for all 3D, Cascadeur animation | 4-player co-op, Steam target |
| **Beyond the Cradle** (Koby) | **$600** total | 2 months | Unity. $200 GPT-6 Astra + $100 Opus for procedural planets, shaders, factory logistics | Steam demo → **Steam Next Fest** |
| **Iron Curtain Call** (Ekin Arca) | **~$1,500** total | **<1 month** | **Godot**. ⚠️ **Six simultaneous Claude Max 20x accounts** — burned one full weekly limit *per day* and cycled accounts. Higgsfield for concept art + motion refs, then Opus replicated the motion in code/Blender | Steam demo live; 12 chapters targeted March 2027 |
| **Piñata Smash** (PunkFunc, 3 devs) | **~$6,000** | ~5 months | Unity. **$1,200/mo** across three Claude X20 Max seats. **100% of code written by Claude** via a custom in-house Unity MCP — not one human-written line | Free Steam demo |
| **Feraloft** (I_GRIN_I, 10+ yrs exp) | — | 1 month for the engine | Custom destructible-physics **C++ engine from scratch**. Opus for core code, Codex for optimisation, GPT Image textures, Suno music, Tripo only for hair and small accessories | In development |

### Three lessons from the shipped games

**1. The cheapest game was the one with no art.** The $20 project shipped seven games because it was **100% procedural generation with zero assets**. Asset generation is where the money goes — so the single biggest cost lever available isn't a cheaper 3D tool, it's choosing a game design that doesn't need generated assets. Procedural, geometric, minimal-art genres are extraordinarily cheap to build this way.

**2. Professionals use AI for blockouts, not for shipping assets.** Both teams with real artists used Tripo to generate **rough meshes as blockouts and visual references**, then hand-crafted every final asset. The reviewer's warning was blunt: running prompts for hours chasing a shippable 3D asset produces poor results, and the **hybrid approach is both faster and better quality**. This is consistent with the 10–20% failure rate elsewhere in this document.

**3. Team costs multiply viciously — and so does impatience.** One solo dev: $20. Three devs on max plans: **$1,200/month, $6,000 total**. More striking, one *solo* developer ran **six Claude Max 20x accounts simultaneously** because he exhausted a full weekly limit every single day — roughly $1,200/month for one person. Usage limits, not capability, were his binding constraint.

**4. You don't need prior experience, or even an MCP.** The developer of *What the Sea Keeps* — 37, two kids, a full-time job, **zero prior game development or Unity experience** — shipped a working hex-tile island builder by doing nothing more than pressing Unity's Play button, testing, and pasting error logs and feedback back into Claude. No MCP, no bridge, no automation. That is the genuine floor of entry in 2026.

### Marketing, as actually practised

- **Organic Reddit** — posting development screenshots to r/gamedevscreens with a genuine question ("What do you think of the planet's surface?") drove the most visible traction of any project here.
- **Steam Next Fest** — the free-demo-into-festival route; two projects were on it.
- **Devlogs** on X/Instagram/YouTube per studio.
- **Submitting playable builds to creator Discord communities** for coverage.

### The sobering conversion numbers

From the App Store Connect dashboard of the game that made ~$400:

| Metric | Value |
|---|---|
| Impressions | **1,340,000** |
| Product page views | 27,700 |
| First-time downloads | **88** |
| Paying users (daily average) | **1** |

> 1.34 million impressions converted to 88 downloads. **Building the game was never the hard part, and AI doesn't change that.** Budget your effort accordingly — and note the storefront disparity: the same game earned $322 on Apple and ~$25 on Google Play.

⚠️ **Not covered by any video:** the $100 Steam Direct submission fee, Apple's $99/yr developer fee (only implied by a visible dashboard), itch.io entirely, and — notably — nobody was shown filling in Steam's AI disclosure survey despite all of them qualifying for it.

### 3.14 Modular characters & swappable equipment

The most completely documented pipeline in the set, and worth following closely because the failure modes are all mechanical and fixable.

**Decomposition (AssetHub).** Upload an A-pose turnaround sheet (JPG/PNG/TIFF, max 50 MB). The platform runs pose detection — `A-pose detected (99%)` — then auto-extracts parts. One run produced 13: trousers, tail, conical hat, fox head, cowl scarf, L/R bracers, metal belt, L/R leg wraps, L/R sandals, body.

Review each part and Accept or Reject. The fox head came back without ears → Reject, then regenerate with `"stylized fox warrior mask/head with upright fox ears, standalone 3D asset"`. The katana failed to extract at all and had to be generated fresh. Supporting nodes: **Multiview Generation** (2 or 4 views) and **Split Images** (N outputs) to separate, say, a belt buckle from its straps.

**Generate what's missing** with an image node. The template that worked:
> `"Extract only the sheathed katana from this image and generate it as a standalone 3D PBR weapon asset on a clean studio-style asset presentation, white background, centered and fully visible, preserving the katana design, colors, character, no body parts, no extra objects, no environment"`

Batch 4, pick the cleanest. Expect failures — *"one image actually failed, but that happens all the time."*

**Batch 3D with the right model per part:**
- *High-detail clothing and accessories* → **Tripo 3.1**, low-poly mode off
- *Base body and head* → **Tripo P1.0**, low-poly mode **on** (game-ready immediately)

⚠️ **Force a polygon limit.** Tripo 3.1's adaptive polycount explodes: baggy pants came out at 96,346 tris, a sickle at 99,746. Setting Polygon Limit to 8,000 produced 7,998 tris instead. Fox head at P1.0: 4,749 tris. Backpack at limit 10,000: 4,744 tris.

**Blender cleanup — five mechanical fixes, every time:**
1. **`M` → By Distance** — GLB export from any of these tools splits boundary vertices; weld them or shading and rigging break.
2. **Weighted Normal modifier** (or Shade Auto Smooth) — imported meshes come in faceted.
3. **Unplug the roughness map** and set base roughness to 0.9–1.0 — generated roughness maps are unusably glossy.
4. **Set all origins to world `[0,0,0]`** — keeps alignment consistent across Blender, AccuRIG and Unreal.
5. **Delete occluded geometry** under clothing (thighs under trousers, shoulders under a scarf) to cut overdraw and stop knees clipping through cloth. ⚠️ Only if the character will *never* appear without that clothing.

**The rule that saves you a broken rig:** separate **rigid** items (weapons, hats) from **deformable** ones (body, clothing, capes) *before* rigging. Auto-riggers apply deforming skin weights across bones, which will bend a katana. Rig only the deformable set; parent rigid items to a single bone at 100% weight afterwards.

**AccuRIG** then: import FBX (export with `Add Leaf Bones` **unchecked**), place joint guides, calculate weights, use Calibrate to nudge shoulder/torso offsets, export as FBX → Target **Unreal (UE4 Skeleton)**, character only, embed textures.

**Back in Blender:** add bone chains for tails or extras and parent to the pelvis/root. Then for each rigid item: select item → shift-select armature → `Ctrl+P` → **With Empty Groups** → Weight Paint → pick the target vertex group → Gradient Paint at weight 1.0. Weapons to `pelvis`, hat to `neck_01`. Export each modular piece as its own FBX with the armature selected.

**Unreal modular assembly — the key node is `Set Leader Pose Component`.** Add each accessory as a child `SkeletalMeshComponent` under the main mesh, then in the **Construction Script** feed the main mesh into `New Leader Bone Component` and every accessory into `Target`. All pieces now follow the base skeleton's animation automatically — no per-item animation needed.

**Swapping** was done with `Set Visibility` (+ Propagate to Children) on mutually exclusive pairs, triggered by podium collision volumes via `OnComponentBeginOverlap`. The presenter is candid that this is a hack: *"Maybe there is definitely a better way to do that."* For production, drive it from inventory state, not collision.

**Retargeting:** use the UE5 Mannequin IK Retargeter (`RTG_Mannequin`) → Retarget Animations → target your skeleton → exported 73 clips at once. ⚠️ Some retargeted clips come out collapsed; fix by opening the sequence, setting **Compression Error Threshold to 0.0 then back to 1.0** to force recompression.

### 3.15 Physics: cloth, jiggle bones, hair & secondary motion

No AI tool does this. But one video documented the complete manual pipeline with exact values, so this is the most reproducible section in the document.

**It starts at concept stage.** Dynamic cloth and jiggle bones require the character to be **split into separate components** from the very beginning — head, hair, body, dress, hat, gloves, boots. You cannot retrofit this onto a single fused mesh.

#### Step 1 — Blender: strip competing bone influence

> **The crucial rule: simulated cloth must not have skeletal bone deformation competing with cloth physics.**

In Weight Paint mode, select the leg/thigh bones (`thigh_twist_01_l` etc.), activate the **Gradient Tool** with **Weight 0.0** and Linear falloff, and drag from the skirt hem upwards so the lower hem has **zero** influence from every leg bone.

#### Step 2 — Blender: extrude jiggle bone chains

In Armature Edit Mode, select the `head` bone (it often renders tiny/invisible), press `E` to extrude a parent bone (`main_hat`), then extrude a descending chain along each tail: `1L`, `2L`, `3L` and mirrored `1R`, `2R`, `3R`.

Weight-paint each segment with the Gradient Tool for smooth transitions (red = 100%, blue = 0%).

⚠️ **Then fix the auto-rigger's overlap.** AccuRIG assigns the *entire* hat 100% to the `head` bone, which causes severe distortion in pose mode. Go to the hat mesh's **Vertex Groups**, select `head`, set Weight to **0.0**, and gradient-strip its influence off the tails.

**Export:** FBX, Path Mode **Copy**, Embed Textures on, and **uncheck "Add Leaf Bones"**.

#### Step 3 — Unreal Physics Asset: jiggle bones

1. **Add colliders.** In the Skeleton Tree, View Settings → **Show All Bones**, select the chain bones, right-click → **Add Shape** → **Add Capsule**, then position/rotate/scale each to encase the tails.
2. **Create constraints** child→parent down the chain (`1L`→`main_hat`, `2L`→`1L`, `3L`→`2L`). Align the gizmos over the joints; point the **green swing arc downwards** for symmetrical rotation. *Green = Swing, Red = Twist.*
3. **Set Physics Type:** every body bone → **Kinematic** (animation-driven); the jiggle chain → **Simulated**.
4. **Tune — these values worked on screen:**

| Property | Root (`1L`/`1R`) | Mid (`2L`/`2R`) | Tip (`3L`/`3R`) |
|---|---|---|---|
| Mass (kg) | 3.0 | 2.0 | 1.0 |
| Linear Damping | 50.0 | 20.0 | 20.0 |
| Angular Damping | 50.0 | 100.0 | 100.0 |
| Drive Strength | 2,500 | 2,000 | 1,500 |

Angular Drive Mode: **Twist and Swing**. SLERP disabled; Twist and Swing both enabled.

> ⚠️ **Do not copy these numbers blindly.** The presenter was explicit that these values were tuned for *this specific jester hat* and will not transfer unchanged to tails, hair or other loose chains. Use them as a starting ratio — heavier at the root, lighter at the tip, drive strength descending — then tune.

5. **Activate it.** In the character's Animation Blueprint **AnimGraph**, insert a **`RigidBody`** node immediately after the locomotion state machine, feeding into Output Pose. Compile.
   ⚠️ **Without this node, nothing moves.** You can have a perfectly configured Physics Asset and hit Play to completely static bones. This is the single easiest thing to miss.

#### Step 4 — Unreal Chaos Cloth (legacy skeletal-mesh route): the dress

> ⚠️ **There is a newer, better way to do this.** The steps below are the *legacy* skeletal-mesh cloth system. It works, and it's fine for a single bespoke garment on a single character. But it cannot be reused across characters, and you can't preview complex locomotion while tuning. **For anything modular, use the Chaos Cloth Asset / Dataflow route in §3.16 instead.**

1. **Create the cloth asset.** Skeletal Mesh editor → Clothing tab → find the dress section in the Element tree (e.g. `LOD0 - Section 3`) → right-click → **Create Clothing Data from Section**.
2. **Paint cloth distances** (Brush, Radius 7.0, Strength 0.5) in bands:
   - **15.0** on the lowest skirt rim (most movement)
   - **7.0** as a gradient band above it
   - **3.0** as a faint band nearer the waist
   - **Leave the waistline unpainted (0)** so it stays pinned to the torso
3. **Deactivate Cloth Paint** → right-click the section → **Apply Clothing Data**.
4. **Set up leg collision.** Back in the Physics Asset, make thigh and calf colliders proper capsules, large enough that the dress can't clip through the legs mid-stride.
   > ⚠️ **Cloth does not collide with your skeletal mesh.** It collides *only* with the primitive colliders in the Physics Asset. Leave the legs as small default spheres and the skirt will pass straight through them.
5. **Tune Chaos Cloth:**

| Config | Setting | Value |
|---|---|---|
| ChaosClothSharedConfig | Iteration Count | 4 |
| | Max Iteration Count | 10 |
| | Subdivision Count | 2 |
| ChaosClothConfig | Density | **0.4** (tested 0.35–0.8) |
| | Use Self Collision | ✅ |
| | Collision Thickness | 1.0 |
| | Damping Coefficient | 0.1 |
| | Local Damping Coefficient | 0.1 |
| | Gravity Scale | 0.8 |
| Mesh Skinning | Use Multiple Influences | ✅ |
| | Kernel Radius | 100.0 |
| | Smooth Transition from Skel | ✅ |

**Benchmark against Epic's own presets** — download **Content Examples** from the Epic Launcher and open the `Physics_Cloth` map, which exposes tuned stands for Burlap, Silk, Rubber and Heavy Leather. Burlap, for reference: Density 0.25, Bend Stiffness 0.85, Damping 0.03, Drag 0.15, Gravity Scale 1.05. Copy the preset nearest your fabric rather than guessing from zero.

#### Tails and other custom appendages

Same pattern: add the chain in Blender (`tail_01_1`…`tail_03_4`), parent to pelvis/root, then configure bodies with angular swing/twist limits, damping, stiffness and gravity scale.

⚠️ **The trap:** custom bones you add to a humanoid armature **will not move with retargeted animations**. They stay completely static until you author physics for them. One presenter forgot the tail entirely on his first pass.

#### Unity

An agent can script secondary/loose bone chains onto hanging cloth tabs and skirt pieces for in-engine simulation. Same principle: the bones exist, the engine simulates.

#### Hair

Weight it rigidly to the head bone (100% to `head`) unless you want secondary motion, in which case add a chain and simulate. For *realistic* hair, don't generate it — buy a groom on Fab and use AI only for the alpha card textures.

#### Cloth and leaf cards

Keep them as separate objects with separate materials, never merged into the body. That's what allows them to be wind-animated, recoloured, or exported as particle props independently.

> **If you're stuck on values, ask the LLM.** One presenter used GPT specifically to suggest Unreal physics parameter values — a good use of an agent that doesn't involve it touching your scene.

### 3.16 Clothing & garments (the modern UE5 Chaos Cloth Asset route)

This is the best-engineered pipeline in the entire set, and it makes garments **modular and reusable across characters** — which the legacy cloth system in §3.15 cannot do. Notably, **Marvelous Designer was deliberately not used**; none of this needs a garment simulator.

> ### ⚡ The cheap escape hatch: don't have cloth at all
>
> Before committing to this pipeline, consider the trick one developer used to kill the problem outright. His generated samurai had a loose kimono; retargeting onto the engine mannequin produced twisted sleeves and warped hands — classic skinning dismorphia on loose geometry.
>
> He did **not** weight-paint, add corrective blendshapes or set up cloth. He **re-generated the character bare** — *"make him bare muscular without armor, just black skin"* — so there was no loose geometry to deform, archived the old robe to a dated backup folder, transferred the hat and scabbard as attachments, and made all armour **modular equipment pickups** instead (§3.14).
>
> **When this is the better call:** your character will wear swappable gear anyway; the garment doesn't need to simulate; or you're still prototyping and cloth isn't the point yet. It converts a hard rigging problem into the modular-equipment problem you were going to solve regardless.
>
> **When it isn't:** flowing capes, robes and dresses that *are* the silhouette. Then read on — this section is how you do it properly.

#### The trick that makes everything else fit: generate onto your actual base mesh

Instead of designing a character and hoping the clothes fit a skeleton later, work backwards:

1. In Unreal, find your target mannequin (`SKM_Quinn_Simple`), `Asset Actions → Export` it as FBX, and take a clean orthographic front screenshot.
2. Feed that screenshot into an **Image-to-Image** node with a prompt that locks the silhouette:
   > *"…Do not add weapons, bags, armor, mechanical parts, extra accessories, or objects in the hands. Preserve the original pose and silhouette proportions while replacing the entire mannequin surface with finished character design."*

   Settings used: model v3.1, 1:1, 2K, temperature 1.00.

The generated character now matches the mannequin's exact pose and proportions, so every garment you derive from it will fit the skeleton you're actually targeting.

#### Extract parts — and split the dress at the waist

A **Props Extraction** node (mode `Props + body`, level `Standard`, `Merge symmetrical parts` on) segmented the design into head, body, mask, dress, cape, belt, leg wraps and boot.

⚠️ **Split top-wear from the skirt.** A dress generated as one full-body piece *cannot be set up for physics properly*. Two sequential Image-to-Image passes handled it:

> **Top:** *"Do not generate the skirt or lower dress section. Show the isolated upper garment centered on a plain light background, with no body, no head, no mannequin, no legs, and no extra objects."*
>
> **Skirt:** *"Isolate and generate only the lower part of the dress, separated cleanly at the waistline. Keep only the skirt section, including the tattered hem, patchwork fabric panels, stitched seams, and layered construction. Do not include any part of the upper torso, bodice, sleeves, belt, body, head, legs, boots, background props, or extra decorative objects."*

Generate 3D in **Smart Mesh** mode (not HD Model) for clean low-poly edge loops that deform well. Garment polycounts used: boot 2,000 · cape 2,200 · top 2,500–3,000 · head 5,000. Full dressed character: 12,953 verts / 21,478 tris.

#### Fitting in Blender — and what was *not* used

**No Shrinkwrap. No Surface Deform.** Fitting was done entirely by hand:

- Import the mannequin FBX, `Alt+P` → **Clear and Keep Transformation**, delete its armature. It's a **shape and scale template only** — no weights are transferred in Blender.
- In Edit Mode, select boundary loops (cape neckline, dress waist, sleeve hems, boot cuffs) and use **Proportional Editing** (`O`) with G/S/R on specific axes.
- Where fabric clips into the body, pull vertices outward past the mannequin surface with proportional scaling.
- **Elastic Grab** in Sculpt Mode for everything else — described as the fastest approach for low-poly AI meshes.

Export the dressed character as one FBX (**excluding** the skirts), and each skirt separately as an **unrigged static mesh with no skeleton**. That last detail is what makes the next step work.

#### Unreal setup

**Plugins first:** enable `Chaos Cloth Asset`, `Chaos Cloth Asset Dataflow Nodes`, `Chaos Cloth Asset Editor Core`. ⚠️ **Leave the deprecated ones unchecked** (`Chaos Cloth Asset Editor (Deprecated)`, `Chaos Cloth Editor (Deprecated)`) and skip the USD one — they conflict with the modern Dataflow system. Restart.

⚠️ **The retargeting tag trap:** in the Game Animation Sample, the character blueprint mesh's **`Tags → Component Tags` Index 0 must exactly match the retargeter name** (e.g. `RTG_Baggy`). Mismatch and no retargeted locomotion plays at all — with no obvious error.

#### The Dataflow graph

Right-click → `Physics > Cloth Asset`, and ⚠️ **choose the `Static Mesh Cloth` template — never `Empty Dataflow`**, which would make you build dozens of core nodes by hand.

| Node | What to set | Why |
|---|---|---|
| **`StaticMesh`** | Your skirt mesh for both Simulation Mesh and Render Mesh | The source geometry |
| *Preview Scene* | Skeletal Mesh = your character | Lets you simulate while editing |
| **`TransferSkinWeights`** | Skeletal Mesh = your character | ⭐ **Projects the character's bone weights onto the unrigged static garment automatically.** This is why the skirt needed no skeleton |
| **`WeightMap_MaxDistance`** | Paint simulation influence | See below |
| **`SetPhysicsAsset`** | `PA_Mannequin` (or your character's physics asset) | Without it the cloth **falls straight through the legs** |
| **`SimulationSolverConfig`** | Num Iterations 1 → **2–3**; Num Substeps ≈ **16.67** | Prevents tunneling |
| **`TransformPositions`** | Insert last, before `ClothAssetTerminal` | See below |

**Painting the weight map efficiently** — this is a nice two-stage trick:
1. Click `Paint Weight Maps`, switch Value Editing Mode from `Brush` to **`Mesh`**, box-select all vertices on the lower half of the skirt, set Value `1.0`, click **Add**. The simulated region turns yellow.
2. Switch back to **`Brush`**, pick the **`Relax`** brush, enable **Mirroring** on X, and brush along the boundary to create a smooth falloff from 1.0 (simulated) to 0.0 (fixed waistband). **Accept**.

**Fixing penetration without returning to Blender:** add a **`TransformPositions`** node at the end of the chain and nudge the Render Translation (e.g. 0.33 on Y/Z) to push vertices off the body surface. Clipping gone, no re-sculpting.

**Preview while you tune:** assign an animation sequence in the Preview Scene panel and play it in the simulation viewport — you tune cloth against real locomotion, live.

#### Attaching and reusing

Add a **`Cloth Component`** to the character blueprint, set its Cloth Asset, and **drag it onto `SkeletalMesh` to parent it**.

⭐ **Reusing one garment on a different character is the payoff:** duplicate the cloth asset, change `TransferSkinWeights` → the new skeletal mesh and `SetPhysicsAsset` → the new physics asset. **All weight maps, solver iterations, substeps and materials carry over without rebuilding.** That's a real outfit system.

Static (non-simulated) garments use the same route — create a Cloth Asset, transfer weights, skip the physics tuning. For those, check the **`Transfer Method`** dropdown: **`Inpaint Weights`** is the default but can pinch or stretch around complex folds; **`Closest Point on Surface`** is the alternative. Test both per garment.

#### Legacy vs modern — which to use

§3.15's method (`Create Clothing Data from Section` + Cloth Paint on the skeletal mesh) still works and is fine for a one-off like a dress on a single character. But the presenter named two concrete drawbacks:

- Legacy cloth **cannot be modularly duplicated and reused across characters**.
- You **cannot play complex traversal locomotion in the preview viewport** while painting and tuning — you have to save and launch the game to see results.

**Use the Dataflow Cloth Asset route for anything modular or reused; legacy only for a single bespoke garment.**

> **On tuning:** cloth behaviour depends on many interrelated values (solver iterations, substeps, collision thickness, drag, aerodynamic lift). The advice given was to prompt ChatGPT/Claude for starting values, or copy them straight from Epic's official Chaos Cloth sample demos — the same benchmark-don't-guess principle as §3.15.

### 3.17 Character skins & texture variants

A "skin" here means an aesthetic variant — Default Iridescent Obsidian, Crimson Garnet, Champagne Gold — that **reuses one single mesh**. No variant gets its own geometry. This is the cleanest-documented workflow in the set and it's worth following exactly.

#### The core principle: lock the UVs once, then texture many times

1. **Generate ONE mesh.** Low-poly node at 7,800 polygons (~8,000 tris) for the bodysuit.
2. **Fix it permanently in Blender** — `Merge by Distance`, delete one half and apply a **Mirror Modifier with clipping** for true bilateral symmetry, clean up fingers/neck rim, then mark seams along natural boundaries (inner leg, armpits, torso sides, heel sole).
3. **Unwrap and pack into a single 0–1 tile.** UVPackmaster 3 with rotation at 90° steps, pixel margin and heuristic search.
4. **Re-upload that UV-mapped FBX** to the generation platform.
5. **Run a retexture node per colourway against that identical UV map.** Because every variant was projected onto the same UVs, island positions never move — every seam, gradient and contour aligns across all skins with no stretching.

> ### The cheaper variant route: edit the texture as a 2D image
>
> Step 5 above runs a 3D retexture node per colourway. There's a cheaper path that needs no 3D generation at all, used to produce faction colours for an RTS:
>
> 1. Generate the mesh and unwrap it once (quad topology + Smart UV).
> 2. Bake a texture with **Remove Lighting turned ON** — see the warning below.
> 3. **Export the flat 2K UV texture map as an image.**
> 4. Open it in a 2D image model — **Nano Banana Pro** or **GPT Image 2.5** were both used — and prompt for the recolour, insignia or tribal markings you want.
> 5. Re-apply the edited map to the **identical untouched mesh**.
>
> Result: Ally (blue), Enemy (red) and Neutral units from one mesh and one unwrap, at 2D-image prices rather than 3D-generation prices, with zero risk of topology drift between variants. Observed UV packing efficiency on the generated unwraps was **67.5–72.5%**.
>
> ⚠️ **Always enable "Remove Lighting" when baking the texture.** Otherwise the generator bakes its own directional shadows and ambient occlusion into the albedo, and those fixed highlights fight your engine's dynamic lighting in every scene. This is stated as a rule, not a preference.

Maps produced: **Albedo, Normal, CRM** (combined roughness/metallic) and BCM. Export **textures only** once geometry is final.

#### The recolour prompt discipline

The thing that makes 2D recolouring usable is explicitly forbidding the model from redesigning anything:

> *"Recolor only the existing bodysuit. Keep the exact same design, seams, silhouette, pose, and background. Use a rich crimson-garnet palette with deep burgundy, wine-red, and vibrant crimson tones. Make the finish semi-glossy, with slightly brighter pearlescent reflections on the upper torso and thigh/hip details to add contrast."*

Without "keep the exact same design, seams, silhouette", the model invents new seam locations and shifts anatomy — and your shared UV layout stops matching.

#### Swap via Material Instances, not just albedo

Swapping only the Base Color map is enough for simple recolours, but it breaks down fast: **gold needs high metallic and low roughness, while satin obsidian needs low metallic**. So build a **master material** with parameterised samplers — `DiffuseColorMap`, `NormalMap`, `CRM` — plus scalar parameters for metallic multiplier, roughness multiplier and emissive intensity. Then create one **Material Instance per skin** (`man_red_inst`, `man_gold_inst`, `wing_gold_inst`…) and swap instances in the Blueprint.

Material slots were kept separate per piece: bodysuit, wings, weapon, armour plates, helmet.

#### Two tricks worth stealing

**1. Noise breakup — the fix for "painted plastic".** Raw AI textures look flat and plastic. Generate a seamless grayscale organic noise map and multiply it into the **Roughness and Metallic** inputs of *every* material. This breaks specular highlights consistently across all parts and all skins. The prompt that worked:

> *"Seamless grayscale PBR roughness noise texture, flat 2D tileable material map, soft blurred organic black-and-white cloud-like cellular noise, irregular rounded blotches, medium contrast, dense evenly distributed pattern, subtle Perlin/Voronoi-wise mix, smooth fuzzy edges, no directional lighting, no shadows, no depth, edge-to-edge texture, high resolution, designed for armor material roughness variation, subtle highlight breakup and surface reflection variation."*

Nano Banana Pro was chosen over GPT Image 2 here, which added too much high-frequency noise.

**2. Emission masks that re-tint themselves per skin.** Paint the visor glow as a pure black-and-white mask in Blender's Texture Paint mode (white brush over the visor slits on a black 1024/2048 canvas), plug it into Emission, then in Unreal **multiply the mask by a Vector (Color) Parameter**. Default skin glows violet, crimson skin tints red, gold skin tints warm yellow — one mask, automatically harmonised to whichever skin is active.

#### Modular armour, batched

Multi-select all finalised parts with `Shift` and add Low Poly nodes to all of them at once. Set **small accent pieces to 2,200–3,500 polygons** rather than the 15,000 default. Review in wireframe and hit **Regenerate** on any malformed piece — one thigh plate needed it.

Assembly then follows the usual path: Elastic Grab in Sculpt Mode to wrap plates flush to the bodysuit, Mirror Modifier for symmetric pieces, delete occluded inner polygons. Final assembled character: **45,725 triangles**.

Secondary wing bones are extruded from the spine/scapula (`wing_0`…`wing_3`), gradient weight-painted, and simulated in the UE Physics Asset; the weapon is parented as a rigid back-socket object.

#### Caveats specific to this pipeline

- **Skip multi-view generation.** The platform offers it, but the presenter called 4-way multi-views "an unnecessary waste of time and credits" — modern generators reconstruct low-poly meshes accurately from a single clean front-facing reference. (Earlier videos did use multi-view; treat it as optional, not default.)
- **Retexture engine choice matters:** **Meshy 6 bakes lighting into the texture**, which helps transfer vibrant colour in some cases, but **Tripo generally gives cleaner, less artifact-prone PBR maps.**
- **Asset extractors can't isolate the base garment.** The extractor kept grabbing accessories; the bodysuit had to be isolated with an image-edit model and explicit negative prompts instead, then the neck needed a second inpaint pass.
- **Extractors fuse adjacent parts.** The chest piece came out with shoulder horns attached. Inspect every extracted piece; the in-canvas annotate-then-"remove selected parts" loop is the fix.
- **Expect outright generation failures.** One armour piece came back completely deformed and had to be re-run at full credit cost; another had floating debris vertices, which was cheaper to delete by hand than to re-roll.
- **Don't judge glow in Blender.** Emission masks and bloom can't be previewed accurately without extensive render setup — reserve final glow tuning for Unreal's post-processing/Lumen.
- **AccuRIG handles standard humanoids only.** Wings, tails, cloth and weapons cannot be auto-rigged; they need manual bone extrusion, weight painting, and physics setup.
- **Concepting is not one-shot.** Merging two visual universes without plagiarising existing IP took dozens of prompt iterations.

### 3.18 The fully-scripted pipeline (no 3D generators at all)

A completely different approach, and proof the generator-based route isn't the only one. A developer with **8 years of web development and zero 3D background** — who didn't know what topology was — built characters by having **Claude write Python scripts that construct the mesh, skeleton, weights and keyframes directly inside Blender.** He never models by hand; Blender is purely an execution environment.

**How it's organised:**
- **Claude holds the project context** (GDD, palette, art style) and does two jobs: writing detailed prompt sheets for the image model, and translating lay observations ("the shoulder looks wrong") into 3D technical terms and then into Python.
- **ChatGPT is "my artist"** — it takes Claude's prompt plus rough sketches and returns clean orthographic front/side/back turnarounds and multi-angle pose sheets in the game's style.
- **Python builds the geometry** — meshes from horizontal cross-sectional rings, bone hierarchies, 4.5 cm joint weight blends, keyframes.
- **A free Universal Animation Library** supplies base rigs so Claude adapts and retargets 8-directional jog cycles rather than inventing them.
- **A test bot plays the game** and measures motion freezes and ground foot slide in centimetres.

Paid generators (Tripo, Meshy) are explicitly reserved for *final* assets once mechanics are locked. Rigify and Mixamo were both evaluated and deliberately bypassed: *"No Mixamo, no motion capture. Not yet."*

**The failures here are unusually instructive** — this is what the scripted route costs you:

| Problem | Detail |
|---|---|
| Whole-body-in-one-prompt | **Failed completely** on day 2 and was abandoned — same lesson as every generator video |
| Weight leakage | Binding an external mesh to the custom skeleton took **8 revisions over two days**; arm weights bled into the torso so the stomach stretched |
| Joint hyper-extension | Scripted weights bent an elbow backwards to **147°** |
| Armpit pinching | Shoulder mesh collapses when raising a club overhead — **still unresolved** |
| **Backface culling** | Flat clothing planes rendered invisible from behind; every garment had to be extruded with real thickness |
| Inventing animation | Claude **failed completely** at creating novel animations without reference sheets |
| Foot slide | Unconstrained run cycles slid **44 cm**; hard positional clamps brought it under 8 cm |
| **Silent export stripping** | Blender's exporter drops any bone without keyframes in a clip — a static bow bone vanished and the weapon pointed backwards 180°. Check the exported file, not just the scene |

**Two tricks worth stealing regardless of pipeline:**
- **Design costumes to hide topology problems.** Straw hats, masks and oversized robes were chosen specifically to conceal shoulders, elbows and knees — the joints where the mesh tears during motion. Art direction as an engineering solution.
- **Raise locomotion speed and cut animation FPS** to mask micro-jitter from AI keyframing. Admitted openly as a hack, and it works.

> The developer's own closing assessment is the most honest line in the library: *"The AI built every piece you saw. But the AI didn't have a single idea in this video… The ideas are the hard part. The AI is just a tool."*

---

## 4. Master tool catalogue

**Legend:** ✅ yes · ❌ no · ⚠️ partial/conditional · — not applicable.
Prices are **USD/month** unless stated. 🖥️ = price visible on screen in a video; 🌐 = from web research (verify before buying — vendor pages change and third-party trackers contradict each other).

### 4.1 3D generation (image-to-3D / text-to-3D)

| Tool | Price | API | MCP | GitHub / Repo | Online | Notes |
|---|---|---|---|---|---|---|
| **Tripo3D** | Free 200 cr/mo · Pro **$20** ($13 annual) 3,000 cr · Max **$90** ($45) 25,000 cr · Team **$110**/seat ($55) 🌐 | ✅ (billed separately) | ⚠️ in development | — | tripo3d.ai | The consensus best. P2 = quad topology at "artist level". HD model 15 cr, Smart Mesh P1 35 cr, P2 100 cr 🌐. Free tier is CC BY 4.0 — **no commercial rights** |
| **Tripo P1 "Game Ready"** | 6 cr single / +120 cr batch 🖥️ | ✅ | — | — | ✅ | Direct low-poly, 1–2 min |
| **Tripo P2.0** | ~100 cr 🖥️ | ✅ | — | — | ✅ | Quads + auto part separation; still fails 10–20% |
| **Tripo — per-operation prices** (observed) | Model (P2.0) **100 cr** · Smart UV **20 cr** (incl. 2 free retries) · 2K texture **15 cr** 🖥️ | ✅ | — | — | ✅ | ⭐ Measured burn on a real character set: **650 cr** for boss + mount + player (incl. auto-rig), then **250 cr** for one player regeneration. At Pro ($20 / 3,000 cr) that set is roughly **$4.30**, a regen about **$1.70** |
| **Meshy** | ~**$20** Pro (1,000 cr) · $40 Premium · $100 Ultra 🌐 | ✅ | — | — | meshy.ai | "Game Ready" mode caps at 15k polys 🖥️ |
| **Rodin / Hyper3D** | Creator ~**$30** (~60 models, ~$0.50 each) · API needs Business ~**$120** 🌐 | ⚠️ Business only | — | — | hyper3d.ai | Tris only + PBR; 5 quality tiers |
| **3D AI Studio** | Basic **$19** · Studio **$29** · one-time $34 for 2,000 non-expiring cr 🌐 | ✅ | — | — | 3daistudio.com | **Aggregator**: Tripo, Meshy, Rodin, Hunyuan, Hitem3D, TRELLIS 2, Seed3D, Prism + a "Flow" node canvas. Cheapest route to Rodin-family models |
| **LiChi / Lychee Studio** | Generous free credits on signup; "just released… crazy amount of free credits to start with" 🖥️ | ? | — | — | ✅ | ⭐ Node canvas with the best part-splitting UX seen. Nodes: Image Upload, Text Prompt, **Image to Image** (model v3.1, temperature, Lychee 2D transfer quality), **Prop Extraction** (box + point modes; or `Props + body` with Minimal/Standard/Detailed levels and *Merge symmetrical parts*), **Prop Variations**, Image to 3D (**Smart Mesh** vs HD Model), Smart UV, Texture Model, AI Retopology. On-screen 3D leaderboard: **Tripo #1** (Elo 1160, 71.1% win rate) · Hunyuan 3D v1.1 #2 (Elo 593, 24.1%) · Lychee Gen 2 #3 |
| **Hunyuan3D 2.1 / 3.1 Pro** | **Free** (open weights) 🖥️ | ✅ via hosts | — | `Tencent-Hunyuan/Hunyuan3D-2.1` | ✅ | 10 GB VRAM shape / 21 GB texture / 29 GB combined 🌐. **Territory-limited** licence. Preserves world coords on retopo (unlike Tripo) but lower quality; texturing disliked by presenters |
| **TRELLIS.2** | **Free**, MIT 🌐 | — | — | `microsoft/TRELLIS` | — | ~24 GB VRAM, Linux-only, single-image input 🌐 |
| **Prism / Prism 3.1** | High credit tier 🖥️ | via 3D AI Studio | — | — | ✅ | Quads + PBR, 5–8 min. Praised for texturing |
| **Hitem3D 2.1** | Low tier 🖥️ | via 3D AI Studio | — | — | ✅ | Watertight — aimed at 3D printing |
| **Seed3D 1.0** | Medium tier 🖥️ | via 3D AI Studio | — | — | ✅ | Experimental, PBR |
| **TRELLIS 2 / Forge Gen-2 / Lychee Gen 2 / YVO3D 2.5** | Low–Med 🖥️ | via 3D AI Studio | — | — | ✅ | Fast preview tier, tris only |
| **Pixel3D** | Free, local 🖥️ | — | — | — | — | Flagged as inferior and GPU-hungry |

### 4.2 Aggregators & API gateways

| Tool | Price | API | MCP | Repo | Online | Notes |
|---|---|---|---|---|---|---|
| **Higgsfield** | **Starter $19** · **Plus $33** · **Ultra $50** · **Team $45/seat** (was $79; 5-seat min, 5,000 plan cr + 1,000 cr/seat, 1,200 signup bonus, unlimited Seedance 2.0) · **Scale $80/seat** (was $215; 12,500 plan cr + 2,500 cr/seat, unlimited Seedance 2.5) 🖥️. 100 starting credits; 2.75 cr/image; Tripo P2 via the Blender plugin 34 cr; effective rate ~**$0.033/credit** on Ultra or **$5/100 cr** pay-as-you-go 🖥️ | ✅ | ✅ **`https://mcp.higgsfield.ai/mcp`** + Claude CLI 🖥️ | — | higgsfield.ai / open.higgsfield.ai | Image + video + 3D behind one MCP — the broadest aggregator seen, and recommended specifically to avoid juggling many subscriptions. On-screen rates: Seedance 2.5 from **$0.044/5s** (50% promo, base $0.089), Kling 3.0 $0.044/5s, MiniMax H3 $0.060/5s, Wan 2.0 Prime $0.044/5s, Genjutsu $0.389/photo, Marketing Studio Image $0.038 🖥️. Model roster includes Seedance 2.5, Genjutsu/Light, Kling 1.6, MiniMax Hailuo 02, PixVerse 3.5 Prime, Midjourney v7, Meshy 6/7, Tripo P2/v2.1, Hunyuan 3D v2.1. Ships a **Blender plugin** for in-viewport generation 🖥️ |
| **fal.ai** | Metered pay-per-use | ✅ | ✅ `fal-mcp-server` / hosted | `fal-client` (Python) | fal.ai | **$0.09 base + $0.01/MP → $0.14 for a full 5-map PBR set** 🖥️. Hosts nano-banana-2/edit, gpt-image-2/edit, nano-banana-pro/edit, flux/dev/edit, Krea 2 Turbo, Kling v3 Pro. ⚠️ Agents **cannot** pick models autonomously — you must write explicit routing rules |
| **AssetHub** | Credits. Standard (3–5 parts) **140 cr** · Detailed (6–12 parts) **280 cr** · node action `140 + 360/part`. A full character = **873 cr**. Free/Personal tier exists; 50 MB upload cap 🖥️ | ✅ | ✅ **`https://app.assethub.io/api/mcp`** | **`@assethub/cli`** (npm, Node ≥20.14) | assethub.io | ⭐ **The modular-character platform.** Node canvas with **Part Decomposer** + **Part Composer V5**, pose detection (`A-pose detected 99%`), Multiview Generation (2/4 views), Split Images, batch 3D, cloud retopology, 3D web viewer. Backends selectable: Tripo P1/P2/2.5/3.0/3.1/P3.0, Hunyuan3D 1.0/2.1/3.0/3.1, Meshy Latest/T2, Rodin Gen-2/Regular, Hitem3D 1.0/2.0. Working settings: polygon limit 5,000/part, Quad ON, Texture ON, PBR ON, **Auto Rig OFF**, Decimate ON. Exports **GLB** (⚠️ always `Merge by Distance` after import) |
| **Customuse** | Credits, tiers incl. Enterprise. Per-node costs 🖥️: Optimise Image **6** · Image Variations **8** (2 vars) / **21** (4 vars) · Edit Image / Generate Image **20** · GPT Image 2 node **30** · Asset Extractor (8 parts) **37** · Retexture **40** · Low Poly **100**. Balances seen 0–18,890 cr | ✅ | — | — | customuse.com | ⭐ **The skins/variants platform**, and the only **collaborative multiplayer canvas** found — two people editing one workflow live ("2 in workflow"), with publishable workflow links. Nodes: Image Upload, **Annotate** (draw on the image in-canvas, then prompt "remove selected parts"), Edit Image, Optimise Image (solid-white BG, front camera, centered, A-pose), **Asset Extractor** (set part count + part names separated by a vertical bar), Image to MultiView, Image Variations, Low Poly, Texture Generation / Retexture, Upload 3D Asset. Backends: Nano Banana Pro, GPT Image 2, FLUX.1 Kontext Pro / FLUX 2 Edit, Tripo P1/v3.1, Meshy 6. Presenter named **Hunyuan and Modddif as free alternatives** for the same pipeline 🖥️ |

### 4.3 2D image generation

| Tool | Price | API | MCP | Online | Notes |
|---|---|---|---|---|---|
| **Nano Banana 2 / Pro / Lite** | $0.134/image at 1–2K, $0.24 at 4K 🌐 | ✅ | via aggregators | ✅ | Strong character consistency. The workhorse for parts, alpha cards, roughness maps |
| **GPT Image 2 / 2.5** | ~$0.006 low / $0.053 med / $0.211 high at 1024² 🌐; 2.75 cr via Higgsfield 🖥️ | ✅ | via aggregators | ✅ | Good for UI/HUD mockups |
| **Seedream 5.0 Pro** | via credits 🖥️ | ✅ | via aggregators | ✅ | Used for **inpainting** menu art to clear button space |
| **Flux 2 (Pro/Dev/Fast)** | ~$0.05/image at scale; from $0.014/MP 🌐 | ✅ | via aggregators | ✅ | Cheapest API option |
| **Midjourney** | $10 / $30 / $60 / $120 🌐 | ❌ no official API | ⚠️ community | ✅ | Best painterly look; manual art direction only |
| **Leonardo AI** | ~$12, free daily allowance 🌐 | ✅ | — | ✅ | Explicitly markets game/concept art |

| **Nano Banana Pro** | Not stated 🖥️ | ? | — | ✅ | Used to recolour exported UV texture maps for faction variants (§3.17) — 2D-image prices instead of 3D regeneration |
| **GPT Image 2.5** | Not stated 🖥️ | ? | — | ✅ | Same role as above; both named interchangeably for UV-map editing 🖥️ |

### 4.4 Texturing & materials

| Tool | Price | API | Repo | Online | Notes |
|---|---|---|---|---|---|
| **Modif / Modddif** | **Free** (2K, 150K faces) · Pro **$30** / €25 (4K, 1.5M faces, private projects) 🌐🖥️ | ? | — | modddif.com / modif3d.com | **The only normal-map-aware AI texturer found.** Camera projection + inpaint patching. Paid tier mainly unlocks 4K and FBX/GLB PRO export 🖥️ |
| **Potuna AI (Seamless Texture)** | 10 cr + 8 cr upscale 🖥️, or **$0.14/5-map set** on fal.ai 🖥️ | ✅ via fal.ai | — | via 3D AI Studio | Called "100% best model" for seamless tiles. Outputs base colour, normal, roughness, metalness, height |
| **Substance 3D Painter** | Collection **$59.99**; Steam $199.99 one-time or $24.99/mo indie (disputed) 🌐 | ✅ SDK | ⚠️ community | — | Still the professional answer for metal, reflective and hero materials |
| **Marmoset Toolbag 4** | Commercial, not shown 🖥️ | ❌ | — | — | Interactive bake cage; 16-bit tangent normal + AO |
| **Material Maker** | **Free**, open source 🌐 | — | ✅ | — | Node-based; exports to Godot/Unity/Unreal |
| **ArmorLab / ArmorPaint** | **Free**, open source, local 🌐 | — | ✅ | — | Projection + triplanar painting |
| **CraftPBR** | Free tier; $4.99 for 15 non-expiring credits 🌐 | ? | — | craftpbr.com | Cheap one-off PBR sets |
| **Grix** | ~$8 Light 🌐 | ? | — | — | Cheapest paid full 5-map PBR |
| **Mixos Paint / ai3d.studio / The3DAI / 3DAIStudio Texture Painter** | Free tiers; The3DAI 2 cr per AI view 🌐 | ? | — | ✅ | Browser seam repair; Mixos uses triplanar projection, needs WebGPU |

### 4.5 Retopology, UV & mesh tools

| Tool | Price | Repo | Notes |
|---|---|---|---|
| **RetopoFlow** | Called **free** on camera 🖥️; listed ~$85.99 individual on Superhive 🌐 — **verify** | ✅ open source | v3.4.4 seen. PolyPen, Patches, Contours, Relax, PolyStrips. *The* recommended companion to AI meshes — "5 minutes to a game-ready mesh" |
| **UV-Packer** (3d-io) | **Free** 🖥️ | — | Island packing with padding, rescale, pre-rotation. Use this before paying for a packer |
| **UVPackmaster 3** | **$44** single · $159 (2–5 seats) · $239 (6–10), one-time 🌐 | — | Only needed to consolidate atlases across modular parts |
| **Blender Smart UV Project** | Free, built in | ✅ | Baseline fallback |
| **Hunyuan AI UV Unfold** | Free, BETA 🖥️ | — | GLB/FBX/OBJ/STL/PLY up to 120 MB. **"Extremely random"** — do not rely on it |
| **Tripo Smart UV** | Included; 3 free retries 🖥️ | — | The one AI UV tool that does work. 55–85% utilisation observed |

### 4.6 Rigging & animation

| Tool | Price | API | Repo | Online | Notes |
|---|---|---|---|---|---|
| **AccuRIG** (Reallusion ActorCore) | **Free** desktop, one-mesh limit 🌐; "30% off first order" banner 🖥️ | ❌ | — | ✅ | Biped plus hoofed legs only. Markers at chin/clavicle/shoulders/elbows/wrists/spine/hips/knees/ankles + 5 fingers |
| **Mixamo** (Adobe) | **Free** with Adobe account 🖥️ | ❌ | — | mixamo.com | Standard Skeleton 65. **Humanoid biped only** — failed outright on a segmented creature torso 🖥️. Called unmaintained by competitors 🌐 |
| **ActorCore** clips | ~**$3.75** standard 🖥️ | — | — | ✅ | Motion library |
| **Animate Anything** (anything.world) | Free tier demonstrated in one video 🖥️; **described as paid** in another 🖥️ — verify | ✅ | — | anything.world | ⚠️ **Mixed results.** A `spider` classification auto-rigged 8 legs + abdomen with idle/walk/attack successfully. On a wolf, idle and run were acceptable but **jumping, walking and transitions broke or distorted the mesh** |
| **Mesh to Motion** (mesh2motion.com) | **Free, CC0** 🖥️ | ? | ✅ | ✅ | ⚠️ Joint placement called "clunky, time-consuming and anatomically poor"; the animation library **only had a fox**, which looked comical on a heavy wolf |
| **QuickMagic** (quickmagic.ai) | **~$3.00 for 3–4 mocap clips** 🖥️ | ? | — | ✅ | Video-to-motion, retargets straight onto the Mixamo hierarchy. Worth paying for over the free UE tool **if you're targeting Unity/Godot** |
| **ActorCore marketplace** | **$2.00/animation** 🖥️; **up to 10 free downloads per day** 🖥️ | — | — | actorcore.reallusion.com | Cheapest reliable route to specific attack animations. 4–5 clips ran $8–10 |
| **SkinTokens** | **Free, MIT** 🖥️ | — | ✅ ArXiv **2602.04005** | — | Unified autoregressive rigging for arbitrary quadrupeds. Research-grade but genuinely open |
| **NVIDIA Kimoto** | Free tier **30 generations/mo** 🖥️ | ? | — | ✅ | Text-to-motion. Set start and end armature pose; it fills the transition |
| **Animatica / Proscenium** (Blender add-on) | Free tier 10–30 gen/mo 🌐🖥️ | — | `animatica-ai/animatica-blender-plugin` (GPL-3.0) | — | v0.4.0 seen. Also MotionBuilder + 3ds Max on a shared quota. Kimodo Blender Bridge on Superhive is free (+$5/$10 supporter tiers) 🌐 |
| **Cascadeur** | Free tier (non-commercial, own format only) · from **$19** 🌐 — sources conflict ($25/$49/$74) | ❌ | — | — | Physics-based auto-posing. "A more professional Kimoto" |
| **UE 5.8 MetaHuman Animator MCC** | **FREE, including commercial use** 🌐 | — | — | Fab | **Best value in animation.** Video → body + face + hands. Windows-only, experimental, needs Live Link Hub. Beats paid QuickMagic |
| **QuickMagic** | Commercial, not stated 🖥️ | ? | — | ✅ | Superseded by the free UE plugin if you're on UE |
| **MotionBricks** (NVIDIA) | **Unreleased research** 🖥️ | — | — | — | 15,000 FPS, 2 ms latency, 350k skills. Will be client-side compute heavy |
| **Auto-Rig Pro** (Blender) | Paid 🌐 | — | — | — | Handles animals, but you place the bones yourself |

### 4.7 Engines, MCP servers & agentic coding

| Tool | Price | Tool count | MCP | GitHub | Notes |
|---|---|---|---|---|---|
| **AnkleBreaker Unity MCP** | **Free** (AnkleBreaker Open License) 🖥️ | **330+ → 347 ops** (80 exposed + 269 on-demand) | ✅ | `AnkleBreaker-Studio/unity-mcp-server` + `unity-mcp-plugin` | **The recommended pick.** Background execution, two-tier lazy loading, and it "saves you money" on tokens. Install via Unity Package Manager → git URL. v0.23.6 → v0.36.0 seen |
| **Coplay / MCP for Unity** | **Free, MIT** 🖥️🌐 | 34 | ✅ | `CoplayDev/unity-mcp` | Formerly justinpbarnett/unity-mcp |
| **Bezi MCP** | Proprietary 🖥️ | ~30 | ✅ | — | ⚠️ **Freezes Unity during operation** |
| **IvanMurzak Unity-MCP** | **Free** 🌐 | Package + CLI + MCP | ✅ | `IvanMurzak/Unity-MCP` | Claims up to 83% fewer tokens via its CLI |
| **Unity AI** (built-in) | Needs Unity 6 + Cloud + AI subscription 🌐 | Limited | ⚠️ deprecated for the CLI | — | Also ships the **AI UI Generator** (sprites/textures for uGUI + UI Toolkit; flags AI assets) |
| **Unity CLI** | **Free**, official 🖥️ | Headless runs, packages, builds, runtime code exec | ✅ `unity mcp` | — | v1.0.0-beta.1. `unity mcp configure claude-code` |
| **Unreal Engine 5.8 Native MCP** | **Free**, built in (v1.0 Experimental) 🖥️ | Scene, actor, material instance, object; Python exec | ✅ | — | HTTP endpoint at `localhost:8000/mcp`. ⚠️ **Niagara authoring is thin** — read and validate yes, create barely |
| **`unreal-mcp` — toolsets seen in use** 🖥️ | — | `ProgrammaticToolset` (`execute_python`, batches many calls into one script) · `EditorAppToolset` (editor state, console variables, asset imaging, viewport camera, play-in-editor sessions, `WorldPosToScreenCoords`) · `BlueprintToolset` (`write_graph_dsl` — reads/writes Blueprint graphs as a DSL) · `SlateInspectorToolset` · `MaterialTools` · `SequencerControlRigTools` | ✅ | — | ⭐ Discovered by the agent itself via `describe_toolset` before starting. `write_graph_dsl` is the key one: it means Blueprints are text an agent can author. Invoked as `unreal.mcp_call_tool`. A second project ran the server on port **8081** through a desktop connector GUI. ⚠️ Observed failure: the Python plugin dropped mid-project and was recovered with `/mcp` |
| **Fish Audio MCP** | API, **80% off promo seen** (expired) 🖥️ | TTS with emotion direction; model **Drama 3** is open-weight | ✅ | — | Added in one line: `claude mcp add --transport http fish-audio https://api.fish.audio/mcp`. Produced 21 voiced lines + a captions CSV wired into an Unreal String Table in 30 min — see §3.10 |
| **Three.js + React Three Fiber** | **Free**, MIT | — | — | `mrdoob/three.js`, `pmndrs/react-three-fiber` | The no-engine route (§3.0). Companions in use: React Three Drei, React Three Postprocessing, **Rapier** physics, **Zustand** state, hand-written GLSL |
| **Kenney Nature Kit** (and the wider Kenney library) | **Free, CC0** 🖥️ | — | — | kenney.nl/assets/nature-kit | An agent found, downloaded and imported **46 trees** itself when told to "use a free tree model on the internet". CC0 means no attribution and no licence risk — the safest asset source for agent-driven work |
| **VibeUE** | **Free**, open source, free API key option 🖥️ | 27+ service toolsets, 28 agent skills | ✅ | ✅ | Fills the gaps in Epic's native MCP |
| **Monolith** (UE 5.7/5.8) | — 🌐 | **1,400+ actions**, 25+ namespaces, native C++ | ✅ | `tumourlove/monolith` | Blueprints, Materials, **Niagara**, Animation, GAS, UI, Audio |
| **Unreal-MCP** (CodeFizz community) | — 🌐 | 1,500+ commands, 44 groups | ✅ | `aadeshrao123/Unreal-MCP` | UE 5.6 / 5.7 / 5.8 |
| **Blender MCP** | **Free** 🖥️ | — | ✅ | `ahujasid/mcp-for-blender` (MIT, was `blender-mcp`) | The community standard; Blender 3.0+ |
| **Blender Lab MCP** (official) | Free, experimental 🌐 | — | ✅ | — | Blender Foundation, 5.1+; what the Claude Desktop connector installs |
| **carlosh7/blender-mcp** | Free 🌐 | 223–248 tools | ✅ | `carlosh7/blender-mcp` | Includes FBX/OBJ/glTF export |
| **blenderwright** | Free 🌐 | Hundreds | ✅ | `HoldMyBeer-gg/blenderwright` | Signed local socket; raw Python off by default |
| **meshwire** | Free 🌐 | — | ✅ | `RFingAdam/mcp-blender` | **Bridges Rodin, Meshy, Tripo, TripoSR, Stable Fast 3D, Hunyuan3D and ComfyUI** |
| **Mixer** (Blender add-on) | Free, bundled 🖥️ | — | — | `bmpfl/mixer` v4.5.2 | Procedural scenes, props, architecture and textures from text prompts |
| **Orbit-MCP** | Free 🖥️ | — | ✅ | ✅ | Unity community bridge |
| **ComfyUI MCP** | Free 🌐 | — | ✅ | `joenorton/comfyui-mcp-server` | Local ComfyUI control |
| **Godot** | **Free**, open source | — | ✅ several | ✅ | "Very friendly" for agentic AI. Fennara MCP + ai-game.dev plugin (Apache-2.0) |
| **Unity** | Free Personal / paid tiers | — | — | — | Recommended for beginners; code-first design suits agents |
| **Unreal Engine** | Free, Epic royalty model | — | ✅ native | — | Harder for agentic AI, but **unmatched** for mocap and MetaHuman |

### 4.8 LLMs & agent harnesses

| Tool | Price (on screen) | Notes |
|---|---|---|
| **Claude Max** | **$200/mo** (30× Pro) 🖥️ | Real project spend observed: **$377–446** on one game, **$342** on another 🖥️. One dev hit **96% of the monthly limit** mid-project 🖥️ |
| **Claude Code / CLI** | Included in sub, or API | Best at **structural logic and engine integration**; weakest at visual aesthetics 🖥️ |
| **ChatGPT Plus / Pro** | **$20** · Pro 200 **$190** · Pro 500 **$464.08** 🖥️ | ⚠️ Presenter spent ~$500 on the top tier, judged it "not a game development revolution", and **downgraded**. Don't buy it |
| **Codex CLI** | Needs your own API credits 🖥️ | Used for Blender Python, packaging, exports |
| **Google AI Plus / Pro / Ultra** | **$4.99** (100 GB) · **$19.99** (2 TB) · **$99.99+** (20 TB) 🖥️ | One dev pays $20 **purely for Drive storage** and called Gemini "an absolute joke" for long-horizon game dev 🖥️ |
| **Kimi K3** (Moonshot) | Open weights 🖥️ | #1 on Frontend Code Arena (1,679). "Crazy good" at Unity via the CLI |
| **OpenCode CLI / Kimi CLI** | Free / varies 🖥️ | Alternative terminal agents |
| **Mr. Mak Workspace** | **Free, MIT** 🖥️ | `witnesstodark/mr-mak-workspace` 🌐 (the on-screen handle was rendered several different ways). Electron hub: scoped CLI chats, HTML project reports, GDD/context docs, mobile LAN pairing, local Whisper dictation on a mouse double-click. Needs Codex CLI / Claude Code / OpenCode installed separately, plus your own API key |
| **OpenAI Whisper** | Local 🖥️ | Hands-free prompt dictation |

### 4.9 VFX, audio & supporting tools

| Tool | Price | API | Notes |
|---|---|---|---|
| **Cartoon FX Remaster** (Jean Moreno / JMO) | **$30** (often $15 on sale); a **free version exists**; bundle $96 🌐 | — | 334-effect web gallery used as **reference vocabulary only** — not exportable 🖥️ |
| **Unity Particle System (Shuriken)** / **Niagara** | Free, built in | — | Agent-drivable; Niagara via MCP (`NS_PerfectBurst` created over MCP 🖥️) |
| **Cinemachine** | Free Unity package 🖥️ | — | v3.1.1; an agent configured 10 virtual cameras for a 43.5s cinematic |
| **ElevenLabs** | Commercial licence from the ~**$6** paid tier; free tier non-commercial 🌐 | ✅ | SFX + music; the Music API needs a paid sub |
| **Stable Audio** | Community licence **free below $1M revenue**; ~$0.08/generation API 🌐 | ✅ | Watch the revenue threshold |
| **Suno** | API terms **unverified**; wrappers $0.05–0.11/gen 🌐 | ⚠️ | Used on a shipped game, but the reviewer pushed back: *"I don't know why everyone likes Suno so much"* 🖥️. Verify rights before shipping |
| **Mureka** (v2.0 / 9.5) | Not stated 🖥️ | ? | **Recommended over Suno** for game music by one reviewer; used for a selected BGM track on a jam entry 🖥️ |
| **Inworld TTS** | Not stated 🖥️ | ✅ | **Voice dialogue** — 87 takes covering 70 lines across 26 game events on one project 🖥️ |
| **Google Lyria 1** | Not stated 🖥️ | ✅ | Music; 28 takes on one project 🖥️ |
| **Udio** (v1.5) · **Mubert** (v3.0) · **MiniMax Music** | Not stated 🖥️ | ✅ | Music alternatives, all used in the same bake-off (22 / 20 / 6 takes) 🖥️ |
| **PATINA** | via Higgsfield credits 🖥️ | ✅ | **The most-used texturing model** on a real project — 34 of 83 texture sets 🖥️ |
| **Hyper 3D** (rigging) | Not stated 🖥️ | ? | Web AI rigging from a text prompt, with manual bone/weight adjustment and basic walk/run export. ⚠️ Output had "severe jitter and mesh clipping" needing manual fixes 🖥️ |
| **Universal Animation Library** | **Free** 🖥️ | — | Base rigs + motion so an agent can retarget 8-directional locomotion instead of inventing it 🖥️ |
| **Kevin MacLeod / Incompetech** · **Audionautix** | **Free, CC BY 4.0** 🖥️ | — | Royalty-free music with attribution — the zero-cost audio route 🖥️ |
| **ElevenLabs (voice)** | Part of a $200/mo stack 🖥️ | ✅ | Generated **all** voice acting on a shipped horror game — narrator lines, cassette recordings, villain dialogue 🖥️ |
| **Seedance 2.0 / 2.5** | $0.044/5s via Higgsfield 🖥️; officially billed per million tokens 🌐 | ✅ | Animation reference and menu cinemagraphs |
| **MiniMax / Hailuo H3** | $0.060/5s via Higgsfield 🖥️; $0.08–0.13/s first-party 🌐 | ✅ | ⚠️ Failed on unusual locomotion |
| **Kling 3.0 / Wan 2.0 Prime** | $0.044/5s via Higgsfield 🖥️ | ✅ | Video reference |
| **Fab Marketplace** | Free to ~$6 for grooms 🖥️ | — | **The hair answer.** MetaCulture CN Tang hair free; Studio Ninjato from ₱337.84 (~$6) 🖥️ |
| **Ludo.ai** | Indie $15–20 · Pro $50 (the API/MCP tier) 🌐 | ✅ + MCP + CLI | Game UI kits, sprite sheets, concepts |
| **Spritelab** | 🌐 | ? | Nine-sliced UI kits with Godot and Unity export |
| **Scenario** | Starter $15 (no API) · Pro **$45** (API + custom training) · Max $75 🌐 | ⚠️ Pro and up | Custom-trained style models |
| **Layer.ai** | From $10 (300 CU), +$60 per 1,000 CU; $0/seat 🌐 | ? | Usage-based, no feature gates |
| **Rosebud AI** | $15 · $30 (commercial rights) · $50 (code export) · $100 🌐 | ? | Free tier carries no commercial rights |
| **FFmpeg** | **Free** 🖥️ | — | v9.9.2; reference clip trimming and conversion |
| **ComfyUI** | **Free**, open source 🖥️ | ✅ | ⚠️ Flagged as a **false economy** for 3D work |
| **Figma / Notion / VidIQ / AssetHub** | Freemium 🖥️ | ✅ | All wired in as MCPs in one production setup |

---

## 5. What it actually costs

### Observed real-world numbers

| Thing | Actual cost | Source |
|---|---|---|
| One full game character (generation + Smart UV + video refs) | **$10–12** | 🖥️ |
| The same character **including all iterations** | **$20–25** | 🖥️ |
| A full 5-map seamless PBR texture set | **$0.14** | 🖥️ fal.ai |
| Character assembly in an agentic canvas | 50 credits | 🖥️ |
| One HUD reference mockup | 2.75 credits | 🖥️ |
| A batch of menu concept art | 9.5 credits | 🖥️ |
| A 5-second animated menu loop at 1080p | credits + ~20 min wait | 🖥️ |
| **A whole game project's API spend** | **$342–446** | 🖥️ (two separate projects) |
| A motion library clip | ~$3.75 | 🖥️ |
| MetaHuman groom hair | Free–$6 | 🖥️ |
| **One ~3-hour one-shot agent run** (browser open-world driving game, max effort) | **$150** | 🖥️ |
| **One 2.5-hour agent run in UE5** (player swap + dodge roll + interactive grass + music) | **~$20** of plan usage | 🖥️ |
| **Three agent runs in UE5 via MCP** (1h24m + 38m + 54m of agent work) | **$250** — five $50 auto-refills, triggered at a $5 balance floor | 🖥️ |
| A 2-week game bound for Steam, built almost entirely through Blender MCP | **34.1 B tokens** across 109 sessions / 105,469 messages / 27 active days, on a **$100–200/mo** plan | 🖥️ |

> ### ⚠️ The metered one-shot is where the money goes
>
> Three of the numbers above are the same shape: **one enormous prompt, one unattended multi-hour run, one bill.** $150 for a three-hour run. $250 across three runs, paid by an auto-refill that fired five times at a $5 floor and was easy not to notice. Compare the fourth row: 34.1 billion tokens — vastly more work — absorbed by a $100–200 monthly subscription.
>
> The lesson is not "don't run long agents". It's that **long runs belong on a subscription, not on metered API billing** (and see §8). If you do run metered, set the auto-refill threshold deliberately and check it, because the failure mode is silent.
>
> Also note the one run that **stalled mid-build because credits ran out**, and had to be topped up and resumed — a hard stop in the middle of a three-hour job.

### The full cost of one production-ready animated character

The $10–25 figure above covers a character's *mesh and textures*. Once animation is included, one developer itemised the real total:

| Line item | Detail | Cost |
|---|---|---|
| Concept art | 40–50 GPT Image 2.5 iterations @ **$0.04/image** | **$2.50–3.00** |
| 3D generation | ~8 sub-models @ $0.80 (API) or $0.60 (web credits) per model | **$5–6.50** |
| **Video reference clips** | **7–8 clips via Seedance 2.5 + MiniMax** | **$13–15** |
| Mocap | QuickMagic, 3–4 clips | **~$3** |
| Purchased animations | ActorCore @ $2.00 each × 4–5 (10 free downloads/day available) | **$8–10** |
| LLM usage | ~5–10% of a weekly max-plan allowance | **$5–10** |
| | **Total per fully animated character** | **≈ $37–48** |

> **The single biggest expense is AI video reference generation — $13–15, more than half the character's cost before animation purchases.** If you need to cut spend, cut here first: film yourself on a phone instead, or buy a motion pack. A $19 Fab horse animation pack replaced an entire generation effort.

Credit costs observed inside Tripo: 100 credits per model generation, 20 credits for the 3D texture generator, 150 credits for a larger horse model. A 60%-off first-month promo was offered via video links.

### Whole-project costs from games that actually shipped

| Project type | AI spend | Note |
|---|---|---|
| Solo, **procedural, zero art assets** | **$20 total** | Shipped **7 games** on one $20/mo plan |
| Solo/small, Unity + AI assets + AI voice | **$400** over 2 months | $200/mo tool stack |
| Solo, procedural + heavy codegen | **$600** over 2 months | Steam demo → Next Fest |
| 3-person team on max-tier plans | **$6,000** over 5 months | $1,200/mo; 100% AI-written code |
| Two separate agentic projects (earlier video) | **$342–446** each | API-metered rather than subscription |

> **The dominant cost variable is not which tools you pick — it's whether your game needs generated art at all.** A procedural game cost $20. A team project with hand-finished assets cost $6,000. Choose the genre before you optimise the toolchain.

### Measured token consumption — and the subscription arbitrage

Two projects published full telemetry. These are the only hard token numbers in the library, and together they explain something the earlier figures left confusing.

**Project A — one developer, 36 hours, Unity RTS (~115k lines of C#)**

| Metric | Value |
|---|---|
| Total tokens | **7,693,034,509** (~7.85 B) |
| Main session | 2.00 B |
| 161 helper-agent sub-sessions | 5.85 B |
| **Cache read rate** | **98.7%** |
| Output tokens / cache writes / uncached input | 4.28 M / 98.3 M / 114 K |
| Parallel sub-agents | up to 10 at once |
| Elapsed / active time | 36 h 45 m / ~30 h 14 m |
| **API-equivalent value** | **~$2,175** |
| **Actually paid** | **$200** Claude Max (100% of the weekly quota) |

**Project B — three developers, 93 hours, UE 5.8 game jam entry**

| Metric | Value |
|---|---|
| Total agent tokens | **6,710,000,000** (6.71 B) across **16,338 model calls** and **411 sessions** |
| Per person | 3.97 B (186 sessions) · 2.20 B · 536 M |
| Images generated | 1,603 across 142 runs |
| 3D models | 119 across 32 runs |
| Videos | 86 across 18 runs |
| Texture sets | 83 across 14 runs |
| Audio takes | **965** across 30 runs |
| Generation credits | 6,866–6,964 ≈ **$340** list |

> ### The single most important economic fact in this document
> **A $200/month subscription delivered what would have cost ~$2,175 at API rates — roughly a 10× saving — and the mechanism is a 98.7% cache read rate.**
>
> This resolves the apparent contradiction elsewhere in these numbers (projects quoting "$342–446 API spend" alongside "$200/mo subscriptions"). Agentic game development re-reads the same large context thousands of times, which is exactly the shape prompt caching rewards. **If you are doing this work, be on a subscription plan, not metered API billing.** The theoretical pay-as-you-go total for Project A was **$2,402**; the real cost was $200 plus sponsored generation credits.

**A corollary warning, given on camera:** don't run reasoning models at maximum effort for simple tasks. It inflates latency and token bills without reliably improving output. Match model and effort to the job — one project used a cheap fast model purely for context handoffs between sessions.

**Per-model generation breakdown** (Project B, useful as a picture of what a real project actually consumes):
- *Images:* Seedream 5.0 Pro 908 · GPT Image 2.5 392 · Nano Banana Pro 96 · GPT Image 2.6 74 · 2.6 Flare 53 · Ideogram Filling 21 · Seedream 5.0 17 · FLUX 3 Image 2 · Grok Image 2
- *3D:* Hunyuan3D v2 55 · Tripo P2 35 · Meshy 7 15 · Tripo P2 Multi-view 11 · Rodin Polygon 2
- *Video:* Seedance 2.5 41 · MiniMax H3 38 · Wan 3.0 8
- *Texturing:* PATINA 34 · platform default 26 · Tripo 16
- *Audio:* **ElevenLabs SFX 749** · Inworld TTS 87 · Google Lyria 1 28 · ElevenLabs Music v2.5 22 · Udio 22 · Mubert v3.0 20 · Stable Audio 2.0 16 · MiniMax Music 6 · Suno v3.5 4 · Mureka 4

Note how lopsided audio is: **749 of 965 takes were sound effects.** SFX is generated in bulk and cheaply; music is picked from a handful of candidates.

### Three realistic stacks

**Tier 0 — Genuinely free (about $0/mo)**
Blender + RetopoFlow + UV-Packer · Hunyuan3D 2.1 or TRELLIS.2 locally (if you own a 20 GB+ VRAM GPU) · Tripo's free 200 cr/mo (⚠️ **non-commercial**) · Modif free tier (2K) · AccuRIG + Mixamo · Animate Anything free tier · Mesh to Motion (CC0) · Kimoto 30 gen/mo · UE 5.8 markerless mocap · Godot or Unity Personal · AnkleBreaker or Coplay MCP · Cartoon FX Remaster Free · Material Maker / ArmorLab.

*The catch:* Tripo's free output has no commercial rights, local 3D generation needs serious hardware, and you still need an LLM subscription for the agentic half — which is where most of the actual leverage is.

**Tier 1 — The sweet spot (about $40–75/mo)** ⭐ **recommended**

- **$20** Claude Pro (or ChatGPT Plus) — the agentic engine, and the single highest-leverage line item
- **$19–20** Tripo Pro *or* 3D AI Studio Basic — 3D generation with commercial rights
- **~$5–15** pay-as-you-go on fal.ai / Higgsfield — textures at $0.14/set, occasional video reference
- **$0** Blender, MCPs, AccuRIG, Mixamo, UE mocap, Modif free tier
- *Optional one-time:* UVPackmaster $44, Cartoon FX $15–30

This is the stack the videos actually demonstrate succeeding with. Everything above it is diminishing returns.

**Tier 2 — Professional (about $250–350/mo plus per-project API)**
Claude Max $200 · Tripo Max $90 or Team · Substance 3D Collection $60 · Modif Pro $30 · Scenario Pro $45 for custom style models · Cascadeur · Marmoset · metered video generation. Budget a further **$350–450 in API spend per shipped game**.

### Where the money gets wasted

0. **The $20 entry plan, if you're actually developing.** It's a trap in the other direction: 5-hour rolling limits and weekly caps run out within hours of active coding and halt you completely. One project hit its Pro lockout **three times by day 4.** Recommended instead: **~$100/month** for casual chipping-away, **~$200/month (20×)** when you're deep in development. (Claude Max has both tiers, which reconciles the "$100" and "$200" figures quoted across different videos.)
1. **ChatGPT Pro at ~$500** — tested on camera, explicitly judged not worth it, downgraded.
2. **Going local to dodge subscriptions** — needs top-tier GPUs, steep setup time, and produces inferior meshes. $10–25 of cloud API beats 5+ hours of your time.
3. **Subscription fatigue** — 10+ AI subscriptions produced recurring surprise $20–30 charges for forgotten services. Audit monthly, and consider an aggregator (Higgsfield was recommended explicitly for this) over many separate plans.
4. **Stacking duplicate top-tier accounts to beat rate limits** — one solo developer ran **six Claude Max 20x subscriptions at once** (~$1,200/mo) because he burned a weekly limit every day. It worked, and it shipped a game in under a month, but it's the most expensive possible way to buy throughput. Compare against a metered API before copying it.
4. **Paid proprietary MCPs** — fewer tools, they freeze the editor, and they *cost more tokens* than the well-optimised free ones.
5. **AI video for animation reference** — "quite expensive", and it failed outright on non-standard locomotion. Hero moments only.
6. **Letting an LLM assemble 3D parts** — 1–2 hours and heavy token burn versus 12 minutes by hand.

---
## 6. The optimal stack per discipline

For each stage: the **most efficient** route (least wall-clock time to a usable result), the **most cost-effective** route (best result per dollar), and the **free** route. Then one recommended pick.

### 6.1 Concept art & part separation

| | Choice | Cost |
|---|---|---|
| Most efficient | Nano Banana 2/Pro via an aggregator MCP so the agent generates in-context | ~$0.13/image |
| Most cost-effective | Flux 2 via fal.ai | ~$0.014–0.05/image |
| **Free** | **Google Gemini in AI Studio** — used on camera for all part segmentation | **$0** |

⭐ **Pick: Google Gemini (AI Studio) for separation, Nano Banana Pro for hero concepts.** Separation work is mechanical — "put the character in a T-pose, white background, remove the boots, remove the head" — and the free tier handles it. Spend money only where character consistency matters. PixAI is worth knowing for anime/stylised sheets (free daily credits, Tsubaki 2, built-in prompt helper, LoRA library).

**Prompt templates that worked verbatim:**
- `"Put the character in a T-pose. The camera is pointed directly at the character. White background. Remove the boots. Remove the head."`
- `"Extract only the character's hand. Position the hand vertically in the image with the back of the hand facing the camera. The fingers are relaxed and pointing upward. The background is white."`
- `"Extract only one boot. 3/4 angle from the front. White background. Keep the style and color palette, but remove the white reflections from the shader effect."`
- `"Add a round connector that the arm fits into"` — generate the joint hardware in 2D so 3D parts mate

### 6.2 Characters (stylised / low-poly, game-ready)

| | Choice | Cost |
|---|---|---|
| Most efficient | Tripo agentic canvas or **AssetHub** Part Decomposer → auto-rig → FBX | $20/mo + credits |
| Most cost-effective | Tripo Pro, split parts, 4 polycount variants, assemble in Blender | $20/mo |
| Free | Hunyuan3D free tier (20 gen/day) + Blender + AccuRIG | $0 |

⭐ **Pick: Tripo Pro ($20) + Blender + AccuRIG.** The 10–20% failure rate means you need Blender anyway; paying more doesn't remove that. Generate 4 polycount variants and keep the one with clean topology.

**Decision rule worth memorising:** **Tripo P2 gives cleaner quad topology; Tripo 3.1 adheres more closely to your concept art.** Choose by whether the asset will deform (P2) or just sit there looking right (3.1).

### 6.3 Characters (realistic / hero assets)

⭐ **Pick: generate high-poly → AI retopology → manual UV → bake → Modif texture → Substance pass.**
Hunyuan3D at 1.5M faces for high-poly (free tier, ~2 min/part), AI retopology to 3–7k quads, RetopoFlow for the ~5 minutes of inevitable repair, bake normal + AO in Blender Cycles (cage extrusion 0.05 m, max ray distance 0.05 m), then **Modif** because it is the only AI texturer that respects your baked normals. Substance Painter only for metal and hero materials.

### 6.4 Creatures, animals & monsters

⭐ **Pick: Lichi/Tripo for the parts, then a coding agent over Blender MCP with video references for the rig *and* the animation.**

This is the strongest correction to conventional wisdom in the whole document. The dedicated creature riggers were all tried and all disappointed — Mesh2Motion's library only had a fox, Animate Anything broke on secondary animations, Cascadeur burned 4 hours and rejected the skeleton over bone-naming conventions. What worked was handing the mesh plus wolf video references to a frontier agent through Blender MCP and letting it author the armature, weights and locomotion keyframes directly. The same pipeline rigged an 8-legged scorpion with pincers and a stinger tail.

Remember the counter-intuitive rule from §3.7: **creature locomotion is mathematically tractable, so code generation works well here — better than it does on humanoids.**

Still expect manual work on **hybrids** (human torso + creature body): rig the halves separately, join the armatures, hand-paint the waist seam. No tool does that. Keep **Mesh to Motion** (CC0) and **SkinTokens** (MIT) as free fallbacks for exotic topologies.

Dual generation strategy: thin/intricate parts (hair, ornaments) → **direct low-poly**, because baking destroys them. Organic/structural parts → **high-poly for baking**.

### 6.5 Modular characters & swappable gear

⭐ **Pick: AssetHub** (`assethub.io`) — the only tool found with a **Part Decomposer**, a **CLI** (`@assethub/cli`, Node ≥20.14) *and* an **MCP server** (`https://app.assethub.io/api/mcp`), which means an agent can drive the whole pipeline.
Settings that worked: Standard 3–5 parts (140 credits) or Detailed 6–12 parts (280 credits); polygon limit 5,000/part; Quad Topology ON; Texture ON; PBR ON; **Auto Rig OFF**; Decimate final mesh ON. A full character came to 873 credits.
Keep parts as separate objects with separate materials so gear can be removed, recoloured or swapped — and so leaves/cloth can be wind-animated independently.

**Two rules that make or break this pipeline:**
1. **Separate rigid from deformable before rigging.** Weapons and hats must never get deforming skin weights — rig only body and clothing, then parent rigid items to a single bone at weight 1.0 (weapons → `pelvis`, hat → `neck_01`).
2. **Use `Set Leader Pose Component` in Unreal.** Add accessories as child SkeletalMeshComponents, then in the Construction Script feed the base mesh into `New Leader Bone Component` and all accessories into `Target`. Every piece then follows the base skeleton automatically — you never animate equipment separately.

And always **force a polygon limit**. Adaptive polycount on Tripo 3.1 produced 96k–100k triangles for trousers and a sickle; an 8,000 limit produced 7,998.

### 6.5b Physics — cloth, hair, tails

⭐ **Pick: add the bone chain by hand, then let the engine simulate.** There is no AI option here, and pretending otherwise wastes time.
- **Unreal:** add bones in Blender → parent to pelvis/root → configure bodies in `<mesh>_PhysicsAsset` with angular swing/twist limits, damping, stiffness and gravity scale.
- **Unity:** have an agent script loose-bone chains on cloth tabs and skirts.
- ⚠️ **Custom bones do not move with retargeted animations** — they stay static until you author physics for them.
- **Hair:** weight 100% to the head bone, or add a chain and simulate. For realistic hair, buy a Fab groom (free–$6) and use AI only for alpha cards.

### 6.5c Clothing & garments

⭐ **Pick: generate onto your engine's own mannequin, then use UE5's Chaos Cloth Asset + Dataflow.** No garment simulator needed — Marvelous Designer was explicitly skipped.

The three decisions that matter:
1. **Export your target mannequin and generate the character onto a screenshot of it.** Everything then fits the skeleton you actually use.
2. **Split garments at the waistline.** A one-piece dress cannot be set up for physics.
3. **Export garments as unrigged static meshes** — `TransferSkinWeights` projects the character's weights onto them automatically, so you never weight-paint a garment by hand.

Then: `Static Mesh Cloth` template (never Empty Dataflow) → set physics asset or it falls through the legs → paint the max-distance map with Mesh box-select then a Relax brush for falloff → solver iterations 2–3, substeps ≈16.67 → `TransformPositions` to fix clipping without re-sculpting.

**Reuse is free:** duplicate the cloth asset and repoint two nodes at a new character. All weight maps and solver settings carry over.

### 6.5d Character skins & variants

⭐ **Pick: one mesh with locked UVs + 2D recolour + Material Instances.** Cost is a texture generation per skin (~40 credits each) and nothing more — no extra geometry, no extra rigging, no extra animation.

The sequence that matters: generate one mesh → fix and symmetrise it in Blender → pack UVs into a single 0–1 tile → re-upload → retexture once per colourway against those same UVs. Then in the engine, build one parameterised master material and create a Material Instance per skin, because colour alone won't carry a metallic gold against a satin obsidian.

Two free wins: multiply a tileable grayscale noise map into Roughness and Metallic on every material to kill the "painted plastic" look, and drive emission masks through a Vector Color Parameter so glows re-tint themselves per skin.

**Platform:** Customuse is purpose-built for this (and uniquely supports two people on one canvas at once). Hunyuan + Modddif were named on camera as free substitutes for the same pipeline.

### 6.6 Environments, props & level design

⭐ **Pick: seamless tiles over geometry, plus in-engine agentic assembly.**
Generate a Potuna seamless PBR set on fal.ai for **$0.14** and paint the landscape with it as a brush, instead of generating stone-floor geometry. Generate hero props individually (1,400–23,000 tris each). Then let the agent place everything via MCP — terrain, roads, bridges, walls, foliage scattering. Use the Mixer Blender add-on for procedural set dressing from prompts.

### 6.7 Textures & materials

⭐ **Pick: fal.ai Potuna for tiles ($0.14/set) + Modif free tier for models + agent-scripted PBR.**
This is the single biggest cost saving available. $0.14 per 5-map set beats every subscription. Modif's free tier is genuinely usable (2K, 150K faces, *unlimited* generations — the only real restriction is no private projects). Add Substance Painter only when you have actual metal and reflective hero surfaces.

The agent-scripted route is free beyond tokens: *"generate normal and roughness maps from the color map… 4K… then connect them to the material"* produces multi-scale normals in OpenGL tangent space with 16px seam dilation and per-material roughness values.

### 6.8 Rigging

⭐ **Pick: AccuRIG (free) for bipeds, Animate Anything for creatures.**
AccuRIG is free, runs locally, and was chosen over Mixamo by one presenter who had previously used Mixamo. Budget fidelity deliberately: **skip finger rigging for RTS-camera characters** — the player cannot see it. Always review weights in Blender; it's "inevitable". Add hair and cloth physics bones by hand — no AI does this.

### 6.9 Animation

| | Choice | Cost |
|---|---|---|
| Most efficient | UE 5.8 markerless mocap — record a video, get body + face + hands | **Free** |
| Most cost-effective | Mixamo/ActorCore base + agent-written Blender Python adaptation | $0–3.75/clip |
| Text-to-motion | NVIDIA Kimoto via the Animatica/Proscenium Blender add-on | Free 30 gen/mo |

⭐ **Pick by target engine and by character type:**

| Character type | Target engine | Pick |
|---|---|---|
| Humanoid | Unreal | **UE 5.8 markerless mocap** — free, incl. commercial |
| Humanoid | Unity / Godot | **QuickMagic (~$3 for 3–4 clips)** or Mixamo base + agent polish — the free UE tool exports to engine-internal formats and the conversion friction isn't worth it |
| Creature / quadruped / insect | Any | **Coding agent over Blender MCP + video references** |
| Non-human you want mocap on | Any | **Seedance → human performer → QuickMagic → retarget** (§3.7) |

Cheapest high-quality shortcut of all: **buy a motion pack.** A $19 Fab horse pack, or ActorCore clips at $2.00 each with 10 free downloads per day, beats generating $13–15 of video reference.

**Build the review add-on — this is the highest-leverage trick in the animation pipeline.**

The problem it solves: telling an LLM to rotate a limb or head "by 15 or 20 degrees" in plain text is guesswork and wastes iterations. So have your agent generate a Blender N-panel with clip toggles, loop preview, joint rotation sliders, `Set Pose` to freeze a frame, `Save Pose Reference`, `Return to Animation` and `Discard Pose`.

You then pose the rig's FK handles by hand to exactly what you want, click `Save Pose Reference`, and instruct the agent to **preserve that exact orientation while recalculating the rest of the multi-frame cycle**. A vague "the walk looks wrong" becomes precise numeric feedback — the difference between 2 iterations and 10.

Export at a **30 FPS timebase**, keep blend shapes and animation curves enabled, and spot-check vertex drift.

### 6.10 VFX & particles

⭐ **Pick: reference gallery → interactive 2D web prototype → timing spec → engine particles via agent.**
Cost: effectively $0 beyond tokens. Cartoon FX Remaster has a free version and its web gallery is free to browse for vocabulary. Prototyping in 2D first is what makes this work — you pick between named options on a scrubber before anything touches the engine.

For Unreal Niagara, Epic's native MCP is thin on *authoring*; reach for **Monolith** (1,400+ actions, native C++, explicit Niagara support) or VibeUE.

Use the cheap tricks: cone meshes with additive alpha instead of volumetric passes; emissive quads instead of real lights. And turn your first emissive pass down — it will be too bright.

### 6.11 HUD & UI

⭐ **Pick: GPT Image for reference mockups → save to a `reference images/` folder → coding agent implements.**
Cost: a few cents per mockup plus agent time. 44 minutes of autonomous work produced a complete, functional segmented health bar with stamina drain, regeneration, lockout thresholds and icon assignment.

Generate menu art **with negative space reserved for buttons**, inpaint to clean it up, then animate it into a seamless cinemagraph for a main menu that looks alive. Remember the division of labour: image models for look, coding agents for implementation.

### 6.12 Audio

⭐ **Pick: give the agent a fal.ai key and let it select models.** Cheapest and least work. Expect the second attempt to be the good one. **Verify commercial licence terms before shipping** — ElevenLabs needs a paid tier, Stable Audio's free licence caps at $1M revenue, Suno's terms are unverified.

**For voice acting, ElevenLabs is the demonstrated answer** — one shipped horror game used it for every voice line (narrator, cassette recordings, villain dialogue) inside a $200/mo stack. **Inworld TTS** is the other proven option (87 takes covering 70 lines across 26 game events). **For music, try Mureka before Suno**; Suno is popular but was explicitly questioned by a reviewer comparing shipped games.

**Budget for SFX volume, not music volume.** On a measured project, **749 of 965 audio takes were sound effects** — you generate foley, impacts and footsteps in bulk, then pick music from a handful of candidates. One project ran a 10-model music bake-off (Lyria, ElevenLabs Music, Udio, Mubert, Stable Audio, MiniMax, Suno, Mureka) and shipped two tracks from it.

**The zero-cost route exists:** Kevin MacLeod/Incompetech and Audionautix provide CC BY 4.0 music — free with attribution, and used in a shipping devlog.

### 6.12b Choosing what to build (the biggest cost decision)

⭐ **If budget is the binding constraint, pick a design that doesn't need generated art.** The cheapest shipped project in the entire source set cost **$20 total and produced 7 games** — because it was 100% procedural generation with zero art assets. Procedural, geometric and minimal-art genres are drastically cheaper to build with AI than asset-heavy ones, and the saving dwarfs any tool choice in this document.

And if you *do* need art, copy what the professionals did: **AI for blockouts and references, hands for final assets.**

### 6.13 Game logic, engine integration & QA

⭐ **Pick: Unity 6 + AnkleBreaker Unity MCP (free) + Claude Code at $20/mo.**
This is the strongest-value combination in the entire document. 330+ tools, free, open source, background execution, and *lower* token cost than paid alternatives. Avoid proprietary MCPs that freeze the editor.

**If you're starting from zero, you don't need any of this.** A developer with no prior Unity or game-dev experience shipped a working game by pressing Play, testing, and pasting errors back into Claude. Start there; add an MCP when the copy-paste loop becomes the bottleneck.

- **Beginners → Godot or Unity.** Godot's `.tscn`/`.gd` files are plain text an agent edits directly with no bridge, and it runs fully headless in a cloud agent environment with no local install. Unity has the best MCP ecosystem.
- **Unreal only if you need MetaHuman, markerless mocap or Nanite/Lumen** — and then add Monolith or VibeUE. Measured on the same game, **Unreal cost 33 hours of logged work against Unity's 15**, with 9 GPU crashes in one day.
- **Drive whatever you pick headless**, with the agent dropping build/test jobs into a watched directory and screenshotting results.

Use agents for **automated QA** too: headless simulation at 200× speed across thousands of matches surfaces desync and edge-case bugs no manual playtest will find.

**Set up real version control first.** One project had no Git or Perforce, so the agent made manual folder backups before editing Blueprints. Don't do that.

### 6.14 The one-line answer

> **Unity 6 + AnkleBreaker MCP + Claude Code ($20) + Tripo Pro ($20) + Blender/RetopoFlow/UV-Packer (free) + fal.ai textures (~$0.14/set) + AccuRIG (free) + UE 5.8 mocap or Kimoto (free) + Modif free tier.**
>
> **About $40–50/month, plus roughly $10–25 per character mesh (or $37–48 fully animated).** Add Substance Painter only when a hero asset needs real metal, and buy hair from Fab rather than generating it.

**But the decision that dominates all of the above:** a procedural, low-art game shipped for **$20 total** while an asset-heavy team project cost **$6,000**. Pick the design before you optimise the toolchain. And wherever you do need art, use AI for blockouts and references and finish by hand — that's what both professional teams on shipped games actually did.

**Finally, keep the effort in proportion.** The game that earned ~$400 did so off 1.34 million store impressions and 88 downloads. AI has made building the game the easy part; it has done nothing for distribution.

---

## 7. Caveats on this document

**On method.** All 27 videos were watched in full by Google's Gemini video model, which reported timestamped observations. Those are its observations, not frames I inspected myself. I have cross-checked the tool names and prices against live web sources wherever possible, and flagged on-screen prices (🖥️) separately from researched ones (🌐). One video exceeded the 2 GiB upload limit and was split losslessly into two halves that were analysed separately; the two reports dovetailed exactly, with no gap in coverage.

**Where the sources are shaky:**

1. **Auto-caption mangling.** One video's captions rendered Tripo as "Chippa", Hunyuan as "Hoonion", Potuna as "parts in AI", AccuRIG as "Acrylic", MotionBricks as "motion break" and Claude Opus 5 as "float opus 5". The spellings in this document come from on-screen text, verified against vendor sites. Treat any tool name you can't find as possibly still mis-transcribed.
2. **The `Modif` / `Modddif` / `modif3d.com` question.** Videos showed both `modddif.com` and `modif3d.com`. The pricing I verified ($0 free / $30 Pro) is from `modddif.com`. There is also an unrelated 2D image suite at `modif.ai` at €19/€45 — don't confuse them. Check which URL you land on.
3. **Repo-owner spelling.** The Mr. Mak Workspace handle was reported as `witness2dark`, `witnessstefan`, `witness1to1dark` and `stefanvaskev` across videos. Web search confirms **`witnesstodark/mr-mak-workspace`**. Search GitHub rather than trusting any single spelling.
4. **A genuine contradiction on AI UV unwrapping.** One presenter called commercial AI UV unwrappers broken and Hunyuan's "extremely random"; another used Hunyuan's UV unwrapping successfully within its stated limits (face count <30,000, components <100). Both can be true — it likely works on simple meshes and fails on complex ones. Test on your own asset.
5. **RetopoFlow pricing.** Stated as **free on GitHub** on camera in two videos; a third-party store listing quotes ~$85.99. The on-camera claim is more likely current. Verify at the source.
6. **Cascadeur and Substance prices are genuinely disputed** across sources ($19/$25/$49/$74; $24.99/$59.99/$199.99). Check the vendor directly.
7. **Model names move fast.** Several named models (Tripo P3.0, Seedance 3.0, Gemini 4 Argon, GPT-6 Astra, Kimi K3, Opus 5.5) appeared on screen or in speech but could not all be independently confirmed. Some may be renamed, unreleased or presenter shorthand.
7b. **⚠️ The analysing model's own knowledge is older than the six videos added on 2026-12-01.** For that batch it mis-read on-screen model names (reporting "Opus 4.8", "Opus 3.5 Extra", "Claude Fable 5") and asserted that GPT-6 Astra, Claude Fable 5.1 and **Unreal Engine 5.8** are "fictional", "parody" or "spoofed UI". At least one of those is demonstrably wrong — UE 5.8 appears independently in §4.7 with a documented native MCP endpoint. **Workflows, prices, telemetry and failure modes from those six videos are sound and were cross-checked; any specific version string from them is not.** Where this document needed a version, it says what was observed and marks it as such.
8. **Vendor-authored comparisons.** Much of the "X vs Y" pricing material online is published by competitors. 3D AI Studio in particular authors many comparison pages while also selling an aggregator. Weighted accordingly, but worth knowing.
9. **No video demonstrated an actual store release.** Publishing coverage is limited to Steam's disclosure survey. Treat section 3.13 as compliance guidance, not a release checklist.
10. **Free tiers and commercial rights.** Tripo's free output is CC BY 4.0 with **no commercial rights**. Modif's free tier can't make private projects. Rosebud's free tier has no commercial rights. Check licensing before shipping anything generated on a free plan.

**Prices change constantly.** Everything here reflects late November 2026. Verify before you subscribe.

---

## 8. Appendix: the pipeline gotchas checklist

Every mechanical trap documented across the 13 videos, in pipeline order. None of these are judgement calls — they're things that silently break and cost you an hour each time.

### Concept & generation

- [ ] **Generate onto your engine's mannequin** when the character will wear simulated clothing — export it, screenshot it, Image-to-Image onto that. Guarantees garments fit your actual skeleton.
- [ ] **Generate in A-pose or T-pose.** Dynamic or asymmetric concepts make rigging "nearly impossible". Re-pose in 2D first.
- [ ] **Split garments at the waistline.** A one-piece dress cannot be configured for cloth physics.
- [ ] **Multi-view generation is optional, not default.** One presenter called 4-way multi-views a waste of time and credits; modern generators reconstruct from a single clean front reference.
- [ ] **Split into parts.** Non-negotiable. Single-prompt characters fuse, blur and produce non-manifold geometry. Tripo also caps at 20,000 polys per asset, so splitting is a hard requirement, not a preference.
- [ ] **Generate 4 polycount variants** per part and keep the one with clean topology. Low-poly generators are very sensitive to the target number.
- [ ] **Force a polygon limit.** Adaptive polycount produced 96k–100k tris for trousers and a sickle; an 8,000 limit produced 7,998.
- [ ] **Prompt detail away from geometry.** "The feathers lie tightly against the wing, as if they were a feather texture rather than actual geometry."
- [ ] **Expect image generations to fail.** "One image actually failed, but that happens all the time."
- [ ] **Use Control mode, not Auto**, in agentic canvases. Fixing a bad 2D silhouette costs pennies; fixing it after mesh + UV + texture costs the chain.

### Blender import & cleanup

- [ ] **`M` → Merge by Distance** after every GLB import. GLB export splits boundary vertices and will break shading and rigging.
- [ ] **Apply a Weighted Normal modifier** (or Shade Auto Smooth) — imports arrive faceted.
- [ ] **Unplug the roughness map**, set base roughness 0.9–1.0. Generated roughness maps are unusably glossy.
- [ ] **Set all origins to world `[0,0,0]`** so alignment survives the trip through Blender → AccuRIG → Unreal.
- [ ] **Delete internal intersecting faces** — generated meshes commonly have stray interior geometry.
- [ ] **Delete occluded geometry** under clothing. ⚠️ Only if the character will *never* appear without that clothing.
- [ ] **Mirror symmetric parts** instead of generating both — they then share UV space, halving texture memory.
- [ ] **Apply transforms** (`Ctrl+A` → Rotation & Scale) before exporting for retopology or rigging.

### UV & baking

- [ ] **Don't trust AI UV unwrapping** on complex meshes. Tripo Smart UV works; the others are unreliable. Mark seams by hand along anatomical boundaries, armour borders and hidden symmetry lines.
- [ ] **Verify with the UV Stretch overlay** — uniform light blue is good, red means compression.
- [ ] **Pack with UV-Packer** (free). Settings that worked: 2048×2048, padding 8, Efficient engine, pre-rotate 90, rescale charts on.
- [ ] **Tripo retopology resets the mesh origin** and returns parts off-centre. Hunyuan preserves world coordinates but gives lower-quality geometry.
- [ ] **Bake cage settings:** cage extrusion 0.05 m, max ray distance 0.05 m, 32-bit float normal target in Cycles.
- [ ] **AI texturing ignores your baked normal map.** If you baked, texture with a normal-aware tool (Modif), not Tripo/Lichi.

### Rigging

- [ ] **Separate rigid from deformable before rigging.** Auto-riggers apply deforming weights across bones and will bend a katana. Rig body and clothing only; parent weapons/hats to a single bone at weight 1.0 afterwards.
- [ ] **Uncheck "Add Leaf Bones"** on FBX export. Leaf bones corrupt both retargeting *and* physics asset generation in Unreal.
- [ ] **Strip bone weights from cloth-simulated areas to 0.0.** Competing skeletal and cloth influence causes severe tearing.
- [ ] **Strip the auto-rigger's over-assignment.** AccuRIG assigns the entire hat 100% to `head`; erase that from your jiggle-bone vertex groups or you get grotesque distortion.
- [ ] **The AccuRIG `head` bone imports microscopic into Blender** and is invisible in the viewport. Find it via the Outliner.
- [ ] **Budget fidelity to the camera.** Skip finger rigging for RTS-distance characters.
- [ ] **Always review weights in Blender.** Described as "inevitable" by every presenter.
- [ ] **Mixamo is humanoid-biped only** and fails outright on segmented or hybrid creature meshes.

### Animation

- [ ] **Export at a 30 FPS timebase** to match engine tick.
- [ ] **Keep blend shapes and animation curves enabled** — copying only transform data loses deformation correction.
- [ ] **Custom bones you add won't move with retargeted animations.** They stay static until you author physics for them.
- [ ] **Retargeted clips can come out collapsed.** Fix: open the sequence, set Compression Error Threshold to 0.0, then back to 1.0 to force recompression.
- [ ] **Video references are mandatory** for creature animation. Prompting blind "yields poor results".
- [ ] **Mocap can't track non-human meshes** — convert the motion to a human performer first, then track that.
- [ ] **Expect 2–10 iterations per clip** for stance, foot sliding and arm clipping. Build the pose-reference add-on.
- [ ] **Text rotation feedback is guesswork.** "Rotate by 15 or 20 degrees" wastes iterations — pose it by hand and save a reference.

### Unreal physics

- [ ] **Wire a `RigidBody` node into the AnimGraph.** Without it, a perfectly configured Physics Asset produces completely static bones. Easiest thing in the pipeline to miss.
- [ ] **Enable "Show All Bones"** in the Skeleton Tree — UE's auto-generation skips newly added child bones.
- [ ] **Cloth collides only with Physics Asset primitives**, never with your skeletal mesh. Small default sphere colliders = skirt through legs.
- [ ] **Set non-simulated bodies to Kinematic** and only the jiggle chain to Simulated.
- [ ] **Physics values don't transfer between characters.** Use the root-heavy/tip-light ratio as a starting point and tune.
- [ ] **Benchmark against Content Examples** → `Physics_Cloth` map for Epic's tuned fabric presets instead of guessing.
- [ ] Aligning collision capsules in UE is genuinely tedious — budget the time. One presenter called it "the longest 10 minutes of my life."

### Unreal Chaos Cloth Asset (Dataflow route)

- [ ] **Enable the three current plugins** (`Chaos Cloth Asset`, `…Dataflow Nodes`, `…Editor Core`) and **leave the deprecated ones off** — they conflict with Dataflow. Restart after.
- [ ] **Pick the `Static Mesh Cloth` template**, never `Empty Dataflow`, which makes you hand-build dozens of core nodes.
- [ ] **Export garments as unrigged static meshes with no skeleton** — `TransferSkinWeights` does the weighting for you.
- [ ] **Set the physics asset** on the `SetPhysicsAsset` node or the cloth falls straight through the legs.
- [ ] **Raise solver iterations to 2–3** and keep substeps around 16.67 to prevent tunneling.
- [ ] **Test both skin `Transfer Method`s** — `Inpaint Weights` (default) can pinch around complex folds; try `Closest Point on Surface`.
- [ ] **Fix clipping with a `TransformPositions` node** at the end of the chain instead of re-sculpting in Blender.
- [ ] **Match the retargeter name exactly** in the character blueprint's `Tags → Component Tags` Index 0, or no retargeted animation plays at all.
- [ ] **Parent the Cloth Component to the SkeletalMesh** by dragging it onto the mesh component.

### Engine & agents

- [ ] **Set up version control first.** One project had no Git or Perforce, forcing the agent to make manual folder backups before touching Blueprints.
- [ ] **Agents can't click UMG buttons** — they hover (turning them crimson) and fall back to Enter keystrokes. Verify click behaviour yourself.
- [ ] **PIE settings changes modify your editor settings**, not a standalone client.
- [ ] **Procedural foliage pops in** after level load — mask it with a timed loading gate.
- [ ] **Don't let an LLM assemble 3D parts.** 1–2 hours and heavy token burn versus 12 minutes by hand.
- [ ] **Aggregator MCPs can't pick models autonomously.** Write explicit model routing rules or "generate an image" will fail or pick wrong.
- [ ] **Turn your first emissive pass down.** It will be too bright.
- [ ] **Don't ask for a complex attack animation without 2D concepts first** — the components "rarely harmonise".
- [ ] **Use scoped chats per domain** (VFX, animations, Unity) rather than one mega-conversation.
- [ ] **Audit your subscriptions monthly.** 10+ AI subscriptions produced recurring surprise $20–30 charges.
- [ ] **One change · test · review · next.** Letting an agent touch several systems at once produced 24+ overlapping bugs in one session.
- [ ] **Run the engine headless** and have the agent drop build/test jobs into a watched directory. GUI-driven agentic work caused 9 GPU crashes in a day.
- [ ] **⚖️ Check marketplace asset licences yourself** — an agent pulled Fab packs whose terms forbid AI use.
- [ ] **Profile performance yourself** — agents ship 68 shadow-casting lights and un-instanced meshes without noticing.
- [ ] **Don't run reasoning models at max effort for simple tasks** — inflates latency and token bills with no reliable gain.
- [ ] **Be on a subscription, not metered API.** Measured 98.7–98.8% cache hit rates make subscriptions roughly 10× cheaper for this work.
- [ ] **Expect rate limits to stop you.** A Pro plan hit its 5-hour lockout three times by day 4 of one project.
- [ ] **Price under $5 on Steam.** Above $10 reviews get materially harsher; the median AI-flagged game earns $300 lifetime.
- [ ] **⚠️ Never enable automatic retries on a paid generation API.** Vendors warn that a timeout resend can **bill you twice**. One agent's integration was built with resends explicitly disabled for exactly this reason; it retried *downloads* only, relying on the vendor's 7-day server-side cache.
- [ ] **⚠️ Watch metered auto-refill.** One project spent **$250** as five silent $50 top-ups triggered at a $5 floor. Set the threshold deliberately or you won't see it happening.
- [ ] **Say "3D" and name the library.** Asked for an open-world RPG without the word, two different frontier models both produced a 2D top-down grid game.
- [ ] **Cap prompts per feature.** One developer holds himself to ~5 attempts before stopping to rethink, rather than burning context on endless micro-fixes.
- [ ] **Check the spawn point isn't inside collision geometry.** A player spawned overlapping a tree tile and simply could not move — a one-line fix that looks like a broken control scheme.
- [ ] **Vehicle and mid-air pitch controls ship inverted surprisingly often.** Two projects had it; one reviewer spent minutes assuming the physics were broken before discovering holding back pitched the nose forward.
- [ ] **Test death in every mount and vehicle state.** Dying while mounted welded the character to the saddle and broke respawn entirely; the fix was forcing ragdoll detachment on death.
- [ ] **Procedural grass grows through stone floors.** PCG needs explicit exclusion volumes — one arena needed **40** of them.
- [ ] **Retargeting loose cloth onto a stock rig twists sleeves and hands.** Either do §3.16 properly or generate the character bare and make armour modular (§3.14).
- [ ] **Expect generated characters to have no combat animations.** Image-to-3D exports arrive rigged but motionless; the boss defaulted to the mannequin's unarmed punches until animations were retargeted.
- [ ] **Put the FBX root bone at the feet, not the hips** — stated explicitly for rigs destined for engine retargeting.
- [ ] **Prefer a CLI over a web chat UI for engine work.** Stated plainly by one developer: the CLI gives direct engine control and slash commands the web UI doesn't.

---

## 9. Source videos

| # | Video | Primary contribution |
|---|---|---|
| 1 | The Complete AI 3D Workflow for Indie Game Devs (2026) | The landscape map; dead ends; MCP comparison table |
| 2 | This Is How I Actually Make Games With AI — My Setup | Real cost data; multi-agent workspace; automated QA |
| 3 | New AI Agent Builds Game-Ready 3D Characters — Tripo Agentic Canvas | Node-graph character pipeline end to end |
| 4 | From Idea to Game in ONE Day with AI | Part-splitting method; the wing hack; agent-scripted PBR |
| 5 | Create Anything with 3D AI — Animals, Monsters, Creatures | High-poly → retopo → bake → hybrid rigging |
| 6 | AI Can Now Create VFX For Your Game & Characters | VFX methodology: reference → 2D prototype → spec → engine |
| 7 | Making an Open World RPG with AI | HUD and menu implementation in UE5 |
| 8 | I Built a Modular Character with AI (Full Workflow) | AssetHub decomposition; Leader Pose Component; swappable gear |
| 9 | I Recreated a Marvel Rivals 3D Character Using Only FREE AI | The fully free pipeline |
| 10 | You Can Now Create Modular 3D Character Without Blender | AssetHub CLI + MCP; node settings |
| 11 | Building My Dream Game With AI — Characters & Animations | Per-character cost breakdown; creature rigging breakthrough; motion-transfer hack |
| 12 | From AI Image to 3D Character with PHYSICS — Full UE5 Workflow | Chaos Cloth and jiggle bones with exact values |
| 13 | Made a Game With a $20 AI Plan and Already Got Sales | Five **shipped** games: real project costs ($20 → $6,000), actual revenue, conversion rates, marketing, the hybrid-asset lesson |
| 14 | Easy Clothing with AI for Any Character — Best Workflow | **UE5 Chaos Cloth Asset / Dataflow** garment pipeline; `TransferSkinWeights`; modular reusable outfits; legacy-vs-modern comparison |
| 15 | From AI to 3D Game Character with Skins — Full Tutorial | **Skins/variants** from one mesh; Customuse collaborative canvas; noise breakup; emission re-tinting; Material Instances |
| 16 | I Spent 12 Days Making a Game With Claude… I Almost Quit | ⭐ The **same game built in three engines with logged hours** (Unity 15 h vs Unreal 33 h); headless setup per engine; the one-change-test-review rule; asset-licence and performance failures |
| 17 | This Is What Opus 5.5 Max Built in 36 Hours for $2,175 | ⭐ **Token telemetry**: 7.85 B tokens, 98.7% cache hit rate, 161 helper agents, ~115k lines of C# — $2,175 of API-equivalent work delivered on a $200 subscription |
| 18 | I Had 93 Hours, $3,000 and AI to Build a Game for Epic Games | ⭐ Full project telemetry (6.71 B tokens, 16,338 calls, per-model generation counts); itch.io publishing; Higgsfield tier pricing |
| 19 | How to Make a Game With Claude Code and Publish It on Steam | ⭐ **The commercial reality**: Steam Direct $100 and its $1,000 refund threshold, the 30% cut, ~$300 median AI-game revenue, pricing strategy, the publisher-offer path |
| 20 | NANKIN Devlog #3 — How AI Builds My Game Characters | ⭐ **The fully-scripted pipeline** (§3.18) — no 3D generators; the agent writes Python that builds mesh, skeleton, weights and keyframes in Blender |
| 21 | Watch This Before You Waste Time and Money on AI Game Development | ⭐ Engine verdict and prototype discipline; the **"Lab" runtime-slider technique**; the 2–3 day fun gate; dual-provider cross-auditing. ⚠️ Presenter had only 1 month of experience |
| 22 | Making a Open World RPG with AI [2] | Higgsfield API integration with **double-billing safeguards**; Tripo boss + mount + player with exact credit burn; an Elden-Ring-style arena built by prompt; dodge roll with frame-exact invulnerability; interactive grass displacement (WPO) |
| 23 | Making a Open World RPG with AI [3] | ⭐ **`unreal-mcp` working in anger** (port 8081, connector GUI); **Fish Audio MCP** voice pipeline with captions → String Table; three-class system and tutorial; mount/riding system; overnight unattended runs |
| 24 | Claude Code vs ChatGPT Codex Make Skyrim From Scratch | Two agents, one identical one-line prompt, no engine at all — both defaulted to 2D until told "3D"; browser module-security blocker and the local-server fix |
| 25 | ChatGPT 6 Astra + Unreal Engine = Insanity. | ⭐ **The prompt-as-contract pattern** (§2 rule 18) and the full `unreal-mcp` toolset list incl. `write_graph_dsl`; agent self-reported QA telemetry; **$250 of silent auto-refills**; agent sourcing its own CC0 assets |
| 26 | ChatGPT 6 Astra vs Claude Fable 5.1 Make GTA 6 | The browser open-world route (Next.js + R3F + Rapier + Zustand); reference images as visual anchors; **$150 for one 3-hour run**; zero imported 3D models |
| 27 | This Game Was Built Only With AI in 11 Weeks | ⭐ **The 11-session-per-subsystem architecture** behind a 160k-line, 11-week shipped game; a whole Unity 6 game's assets via **Blender MCP alone**; exact Tripo per-operation credits; eight independent project reviews |

> **Note on video 13:** at 2.24 GB it exceeded Gemini's 2 GiB upload limit (HTTP 413). It was split losslessly with `ffmpeg -c copy` into two halves and analysed separately, with part 2's timestamps offset by +17:15 to map back onto the original. No content was lost.
