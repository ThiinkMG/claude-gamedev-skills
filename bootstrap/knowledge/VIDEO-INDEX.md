# Video Analysis Index & Reference Prompt

**Purpose:** this file is the memory for this folder. It records every video that has already been watched and analysed, what each one contributed, and where its full analysis is saved — so no video is ever analysed twice.

**If you are an AI agent picking this folder up: read this file first, then read only the analysis files you need. Do not re-watch anything listed as ✅ Analysed.**

- **Videos:** 27 · **Total runtime:** ~8 h 21 m · **Total size:** ~14.2 GB
- **Raw analyses:** `_analysis/` — 28 files, ~533 KB, one per video (video 13 has two: it was split)
- **Synthesised output:** [`AI-Game-Dev-Workflows-2026.md`](AI-Game-Dev-Workflows-2026.md) — the general default
- **Per-project tailoring:** [`PROJECT-INTAKE.md`](PROJECT-INTAKE.md) → generates `_projects/<name>/PROJECT-CONTEXT.md` · templates in `_templates/`
- **Skills:** **`/start-game-dev`** is the front door — asks one question, then dispatches. Behind it: `/49-game-dev` (workspace) and `/ai-gamedev-workflow` (intake, retailor, ask, status)
- **Published documentation:** [GitHub reference](https://github.com/ThiinkMG/claude-gamedev-skills) (18 pages, full detail) · [Game Dev Learning Center](https://whimsical-shock-d5d.notion.site/Game-Dev-Learning-Center-42aeeb9638a081269c59fd227727e5fd) (Notion, the guided course)
- **Last updated:** 2026-12-01 (27 videos — six added and analysed that day)

---

## 1. Why this file exists

Analysing one video costs a full upload to Google's Gemini Files API (minutes of wall-clock on a 12 GB library) plus a large model pass. Re-analysing all 20 would mean re-uploading 12 GB and re-reading ~400 KB of generated reports.

**The raw per-video reports in `_analysis/` are the cache.** They contain the exhaustive tool lists, timestamped step-by-step workflows, exact settings, polycounts, credit costs and caveats. Reading one is roughly 20× cheaper than re-watching its video, and the content is identical because the reports were written to be exhaustive.

---

## 2. Analysis status — all videos

Legend: ✅ Analysed · 🔄 In progress · ⬜ Not analysed

**All 27 videos are analysed. Nothing in this folder needs re-watching.**

| # | Video | Run | Size | Status | Analysis file | Primary contribution |
|---|---|---|---|---|---|---|
| 1 | The Complete AI 3D Workflow for Indie Game Devs (2026) | 22:12 | 0.68 GB | ✅ | `The_Complete_AI_3D_Workflow_for_Indie_Ga.md` | **The landscape map.** Dead ends, the Unity MCP comparison table, 2026 industry stats. Start here. Also has an `.en.srt` caption file |
| 2 | This Is How I Actually Make Games With AI — My Setup | 16:10 | 0.15 GB | ✅ | `This_Is_How_I_Actually_Make_Games_With_A.md` | Multi-agent workspace, scoped chats, real subscription costs, automated QA at 200× speed |
| 3 | New AI Agent Builds Game-Ready 3D Characters — Tripo Agentic Canvas | 11:10 | 0.26 GB | ✅ | `tripo-agentic-canvas.md` | Node-graph character pipeline end to end: concept → retopo → Smart UV → assembly → auto-rig |
| 4 | From Idea to Game in ONE Day with AI | 13:15 | 0.48 GB | ✅ | `From_Idea_to_Game_in_ONE_Day_with_AI__Fa.md` | Part-splitting method, the **wing hack**, agent-scripted PBR maps with exact roughness values |
| 5 | Create Anything with 3D AI — Animals, Monsters, Creatures | 29:59 | 1.25 GB | ✅ | `Create_Anything_with_3D_AI__Animals_Mons.md` | Hardest pipeline: high-poly → AI retopo → manual UV → bake → normal-aware texture → hybrid rig |
| 6 | AI Can Now Create VFX For Your Game & Characters | 19:27 | 0.62 GB | ✅ | `AI_Can_Now_Create_VFX_Fro_YouR_Game__Cha.md` | **VFX methodology**: reference gallery → interactive 2D web prototype → timing spec → engine |
| 7 | Making an Open World RPG with AI | 10:17 | 0.35 GB | ✅ | `Making_a_Open_World_RPG_with_AI_1mp4.md` | HUD + main menu implemented in UE5; reference-then-implement loop; animated menu cinemagraph |
| 8 | I Built a Modular Character with AI (Full Workflow) | 26:54 | 0.53 GB | ✅ | `I_Built_a_Modular_Character_with_AI_Full.md` | AssetHub decomposition, **Leader Pose Component**, rigid-vs-deformable rule, swappable gear |
| 9 | I Recreated a Marvel Rivals 3D Character Using Only FREE AI | 17:57 | 0.71 GB | ✅ | `I_Recreated_a_Marvel_Rivals_3D_Character.md` | **The fully free pipeline**, end to end, with zero paid tools except an LLM |
| 10 | You Can Now Create Modular 3D Character Without Blender | 15:15 | 0.17 GB | ✅ | `You_Can_Now_Create_Modular_3D_Character_.md` | AssetHub **CLI + MCP endpoint**, exact node settings, Tripo P2 vs 3.1 decision rule |
| 11 | Building My Dream Game With AI — Characters & Animations | 31:46 | 0.91 GB | ✅ | `Building_My_Dream_Game_With_AI__Characte.md` | **Per-character cost breakdown**, creature-rigging breakthrough, the motion-transfer hack |
| 12 | From AI Image to 3D Character with PHYSICS — Full UE5 | 34:57 | 0.67 GB | ✅ | `From_AI_Image_to_3D_Character_with_PHYSI.md` | **Legacy Chaos Cloth + jiggle bones with exact numeric values**; polycount budget table |
| 13 | Made a Game With a $20 AI Plan and Already Got Sales | 34:29 | 2.08 GB | ✅ | `sales_p1.md` + `sales_p2.md` | **8 shipped games with real spend and revenue.** ⚠️ Exceeded the 2 GiB limit — split in two (part 2 timestamps offset +17:15) |
| 14 | Easy Clothing with AI for Any Character — Best Workflow | 18:35 | 0.67 GB | ✅ | `clothing.md` | **Modern UE5 Chaos Cloth Asset / Dataflow**, `TransferSkinWeights`, reusable modular outfits |
| 15 | From AI to 3D Game Character with Skins — Full Tutorial | 22:38 | 0.49 GB | ✅ | `skins.md` | **Skins from one mesh**, Customuse collaborative canvas, noise breakup, emission re-tinting |
| 16 | I Spent 12 Days Making a Game With Claude… I Almost Quit | 12:34 | 1.08 GB | ✅ | `12-days-claude-almost-quit.md` | ⭐ **Same game in 3 engines with logged hours** (Unity 15 h vs Unreal 33 h). Headless setup per engine. The "one change · test · review" rule. Asset-licence and performance failures |
| 17 | This Is What Opus 5.5 Max Built in 36 Hours for $2,175 | 20:35 | 0.37 GB | ✅ | `opus55-36hours-2175usd.md` | ⭐ **The token telemetry.** 7.85 B tokens, 98.7% cache rate, 161 helper agents, ~115k lines C#. **$2,175 API-equivalent delivered by a $200 subscription** |
| 18 | I Had 93 Hours, $3,000 and AI to Build a Game for Epic Games | 27:16 | 0.38 GB | ✅ | `93-hours-3000-epic-jam.md` | ⭐ **Full project telemetry**: 6.71 B tokens, 16,338 calls, per-model generation counts (1,603 images / 119 models / 965 audio takes). **itch.io** publishing. Higgsfield tier pricing |
| 19 | How to Make a Game With Claude Code and Publish It on Steam | 7:53 | 0.09 GB | ✅ | `claude-code-steam-publish.md` | ⭐ **The commercial reality.** Steam Direct $100 (recouped at $1,000 revenue), 30% cut / ~50% net, **$300 median AI-game revenue**, pricing strategy, the publisher-offer path, Gamalytic market data |
| 20 | NANKIN Devlog #3 — How AI Builds My Game Characters | 8:21 | 0.06 GB | ✅ | `nankin-devlog3-characters.md` | ⭐ **The fully-scripted pipeline** — no 3D generators; Claude writes Python that builds mesh, skeleton, weights and keyframes in Blender. Rich failure catalogue |
| 21 | Watch This Before You Waste Time and Money on AI Game Development | 17:03 | 0.22 GB | ✅ | `waste-time-money-warning.md` | ⭐ **Engine verdict + prototype discipline.** Emphatic anti-Unreal case; the **"Lab" runtime-slider technique**; the 2–3 day fun gate; screenshot-driven direction; dual-provider cross-auditing; effort-level discipline; sycophancy warning. ⚠️ Presenter has only **1 month** experience |
| 22 | Making a Open World RPG with AI [2] | 12:51 | 0.34 GB | ✅ | `rpg-part2.md` | Higgsfield API with **double-billing safeguards**; Tripo boss + mount + player at exact credit cost; prompt-built Elden-Ring arena; frame-exact dodge roll; interactive grass (WPO); the **strip-the-character-bare** fix for cloth deformation |
| 23 | Making a Open World RPG with AI [3] | 12:56 | 0.43 GB | ✅ | `rpg-part3.md` | ⭐ **`unreal-mcp` working in production** (port 8081, connector GUI, `describe-blueprint`); **Fish Audio MCP** voice loop with captions → UE String Table; three-class system + tutorial; mount/riding system; overnight unattended runs; 754.4k tokens reclaimed by one compaction |
| 24 | Claude Code vs ChatGPT Codex Make Skyrim From Scratch | 8:48 | 0.12 GB | ✅ | `skyrim-codex-vs-claude.md` | Two agents, one identical one-line prompt, **no engine**; both defaulted to 2D until told "3D"; browser module-security blocker and the local-server fix; spawn-inside-collision freeze |
| 25 | ChatGPT 6 Astra + Unreal Engine = Insanity. | 11:28 | 0.29 GB | ✅ | `astra-unreal.md` | ⭐ **The prompt-as-contract pattern** and the full `unreal-mcp` toolset list incl. `write_graph_dsl`; agent self-reported QA telemetry (23 assets, 82.9 FPS, 0 errors); **$250 in silent $50 auto-refills**; agent sourcing its own Kenney CC0 assets |
| 26 | ChatGPT 6 Astra vs Claude Fable 5.1 Make GTA 6 | 8:58 | 0.25 GB | ✅ | `astra-vs-fable-gta6.md` | The browser open-world route (Next.js + React Three Fiber + Rapier + Zustand + GLSL); reference images as visual anchors; **$150 for one 3-hour run**; zero imported 3D models |
| 27 | This Game Was Built Only With AI in 11 Weeks | 24:22 | 0.76 GB | ✅ | `11-weeks-only-ai.md` | ⭐ **The 11-session-per-subsystem architecture** behind a 160k-line, ~2,000-commit, 480-test shipped game; a whole **Unity 6** game's assets via **Blender MCP alone** (34.1 B tokens); exact Tripo per-operation credits; UV-map recolouring for faction variants; eight independent project reviews |

---

## 2b. Video sources — YouTube URLs

All 27 confirmed against YouTube's own metadata (exact title + channel verified per video). **Link to these; never upload the files** — they are third-party content.

| # | Title | Channel | URL |
|---|---|---|---|
| 1 | AI Can Now Create VFX Fro YouR Game & Characters | Stefan 3D AI | https://www.youtube.com/watch?v=ZksPNRPupWs |
| 2 | Building My Dream Game With AI - Characters & Animations | Stefan 3D AI | https://www.youtube.com/watch?v=UBjgJM6D18A |
| 3 | ChatGPT 6 Astra + Unreal Engine = Insanity. | tef | https://www.youtube.com/watch?v=GuO_Eo34C8E |
| 4 | ChatGPT 6 Astra vs Claude Fable 5.1 Make GTA 6 | tef | https://www.youtube.com/watch?v=YG6IFkQss20 |
| 5 | Claude Code vs ChatGPT Codex Make Skyrim From Scratch | tef | https://www.youtube.com/watch?v=mOSEvF4d5U8 |
| 6 | Create Anything with 3D AI - Animals, Monsters, Creatures Tutorial | Stefan 3D AI | https://www.youtube.com/watch?v=URjhE8QEhJU |
| 7 | Easy Clothing with AI for Any Character — Best Workflow | Stefan 3D AI | https://www.youtube.com/watch?v=gSHON893CCI |
| 8 | From AI Image to 3D Character with PHYSICS — Full UE5 Workflow (Cloth + Bones) | Stefan 3D AI | https://www.youtube.com/watch?v=NRl0_DjVBp4 |
| 9 | From AI to 3D Game Character with Skins - Full Tutorial | Stefan 3D AI | https://www.youtube.com/watch?v=P3vAPXlG4fk |
| 10 | From Idea to Game in ONE Day with AI - Fastest Character Workflow | Stefan 3D AI | https://www.youtube.com/watch?v=CgslUZIAl4s |
| 11 | How AI (Claude Opus 5.5) Builds My Game Characters… — NANKIN Devlog #3 | Arthur P L S Santos | https://www.youtube.com/watch?v=LxzZsHsS0_M |
| 12 | How to Make a Game With Claude Code and Publish It on Steam (Full Workflow) | Mr omi | https://www.youtube.com/watch?v=r2z01arn2aE |
| 13 | I Built a Modular Character with AI (Full Workflow) | Stefan 3D AI | https://www.youtube.com/watch?v=gZIxrX1n2D4 |
| 14 | I Had 93 Hours, $3,000 and AI to Build a Game for Epic Games | Stefan 3D AI | https://www.youtube.com/watch?v=NKSPxaMpQ4c |
| 15 | I Recreated a Marvel Rivals 3D Character Using Only FREE AI | Stefan 3D AI | https://www.youtube.com/watch?v=Cq-IawEzzWo |
| 16 | I Spent 12 Days Making a Game With Claude... I Almost Quit | Clydiie | https://www.youtube.com/watch?v=gxeMisB4J9E |
| 17 | Made a Game With a $20 AI Plan and Already Got Sales | Stefan 3D AI | https://www.youtube.com/watch?v=iJ83GYk2BIA |
| 18 | Making a Open World RPG with AI [1] | tef | https://www.youtube.com/watch?v=bm67BRQHn_I |
| 19 | Making a Open World RPG with AI [2] | tef | https://www.youtube.com/watch?v=ArLImWcY3P4 |
| 20 | Making a Open World RPG with AI [3] | tef | https://www.youtube.com/watch?v=TQnWcDD-nPM |
| 21 | New AI Agent Builds Game-Ready 3D Characters - Tripo Agentic Canvas | Stefan 3D AI | https://www.youtube.com/watch?v=zGi4XE02S4w |
| 22 | The Complete AI 3D Workflow for Indie Game Devs (2026) | Stefan 3D AI | https://www.youtube.com/watch?v=mmpLXA-xzrQ |
| 23 | This Game Was Built Only With AI in 11 Weeks | Stefan 3D AI | https://www.youtube.com/watch?v=6a5VLKPlJRo |
| 24 | This Is How I Actually Make Games With AI - My Setup | Stefan 3D AI | https://www.youtube.com/watch?v=czsNiALTgWQ |
| 25 | This Is What Opus 5.5 Max Built in 36 Hours for 2,175 USD | Stefan 3D AI | https://www.youtube.com/watch?v=doR2RhsneRA |
| 26 | Watch This Before You Waste Time and Money on Ai Game Development | Future Tech Pilot | https://www.youtube.com/watch?v=f3HoVJH6zUA |
| 27 | You Can Now Create Modular 3D Character Without Blender | Stefan 3D AI | https://www.youtube.com/watch?v=CFA8Pfw6OIs |

### Citation policy

**Always cite the channel. Add the URL when it is confirmed. If no URL can be confirmed, cite the channel and title alone — never invent or construct a link.**

| Situation | Cite as |
|---|---|
| URL confirmed | Title — Channel — URL |
| URL not confirmed | Title — Channel *(link unconfirmed)* |
| Channel not confirmed either | Title only, marked *(source unconfirmed)* |

This applies to every page on GitHub and in Notion.

**Attribution notes:**
- **15 of 21 are by Stefan 3D AI** — canonical handle **`@stefan_3d_ai`**. (Earlier notes in this file and in the guide referenced `@stefanvasckevich` / `@stefan_ai_3d`; `@stefan_3d_ai` is the verified one.)
- **Video 20's channel is Future Tech Pilot (`@FutureTechPilot`)**, uploaded 2026-09-29. The analysis of that video records the presenter naming himself *Nolan Michaels* on camera; that may be the creator's own name, but the **channel** attribution is Future Tech Pilot. Cite the channel, not the personal name, unless you can confirm they're the same.
- **Video 15 is part [1] of a series** — parts [2] and [3] exist on YouTube but are **not** in this folder. See the gaps list.

---

## 3. Topic coverage map

Which video to read for which subject, and where it landed in the guide.

| Topic | Best videos | Guide section |
|---|---|---|
| Industry landscape, what's a dead end | 1 | §1 |
| Concept art, prompt templates, part separation | 4, 5, 9, 15 | §3.1, §6.1 |
| Characters — stylised / game-ready | 3, 4, 10 | §3.2, §6.2 |
| Characters — realistic / hero | 5, 9 | §3.3, §6.3 |
| Creatures, animals, monsters, hybrids | 5, 11 | §3.3, §6.4 |
| Modular characters, swappable gear | 8, 10 | §3.14, §6.5 |
| Clothing & garments | 14, **22** | §3.16, §6.5c |
| Skins & texture variants | 15, **27** | §3.17, §6.5d |
| Environments, props, level design | 1, 2 | §3.4, §6.6 |
| Textures, PBR, seamless tiles | 1, 4, 15 | §3.5, §6.7 |
| UVs, retopology, baking | 5, 9 | §3.5, §4.5 |
| Rigging & skinning | 5, 9, 11, 12 | §3.6, §6.8 |
| Animation & mocap | 11, 12 | §3.7, §6.9 |
| Physics — cloth, jiggle bones, hair | 12, 14 | §3.15, §6.5b |
| VFX & particles | 6, 11 | §3.8, §6.10 |
| HUD & UI | 7, 11 | §3.9, §6.11 |
| Audio, SFX, music, voice | 1, 13, **23** | §3.10, §6.12 |
| Game logic, MCP, agentic coding | 1, 2, 13, **23, 25** | §3.11, §6.13 |
| Automated testing / QA | 2 | §3.12 |
| **Economics, real spend, token telemetry** | 11, 13, 17, 18, **25, 26, 27** | §5 |
| **Engine choice with measured hours** | 16 | §3.11, §6.13 |
| **Publishing, Steam fees, pricing, market reality** | 13, 19 | §3.13 |
| **Fully-scripted pipeline (no 3D generators)** | 20 | §3.18 |
| **Prompting discipline & context management** | 2, 16, 21 | §2 |
| **Engine choice & recommendations** | 1, 16, 21 | **§3.0** |
| **Prototype discipline, the "Lab", finding the fun** | 21 | §2 |
| **No engine at all — the browser / Three.js route** | **24, 26, 27** | **§3.0** |
| **Voiced dialogue & SFX via MCP** | **23** | **§3.10** |
| **Multi-session agent architecture (one session per subsystem)** | **27** | **§2 rule 6** |
| **Writing the prompt as a contract (role · self-validation · bans · stop condition)** | **25**, 22 | **§2 rule 18** |
| **Mounts, vehicles & riding systems** | **23** | §3.11 |
| **Class systems, tutorials & checkpoints** | **23** | §3.11 |
| **Agent-sourced free/CC0 assets** | **25** | §4.7 |

---

## 4. Reference prompt for a future session

Paste this at the start of a new session working in this folder.

```text
This folder contains a library of AI game-development tutorial videos that have
ALREADY been analysed. Do not re-analyse them.

Read these files first:
  VIDEO-INDEX.md                  - what has been analysed and where
  AI-Game-Dev-Workflows-2026.md   - the GENERAL guide (phased roadmap, workflows,
                                    109 tools with prices/API/MCP/repo, cost
                                    models, recommendations, gotchas)
  PROJECT-INTAKE.md               - the 8-question intake that tailors the guide
                                    to one specific project

If we are working on a specific project, read its _projects/<name>/PROJECT-CONTEXT.md
and treat it as authoritative. Never read another project's context - projects do
not share state by design. If no project context exists and we are starting work
on a game, offer to run the intake.

Full per-video analyses are cached in _analysis/ (one .md per video). They hold
exhaustive tool lists, timestamped step-by-step workflows, exact settings,
polycounts, credit costs and caveats. Read the specific file you need instead of
re-watching its video - it is far cheaper and the content is equivalent.

Use VIDEO-INDEX.md section 3 (topic coverage map) to find which analysis file
answers a given question.

Only run the watch skill on a video whose row in VIDEO-INDEX.md is marked
"Not analysed", or on a genuinely new file not listed there. After analysing
anything new, update VIDEO-INDEX.md and the guide.
```

---

## 5. How to analyse a newly added video

### Check what's new first

```powershell
Get-ChildItem *.mp4 | Where-Object { $_.LastWriteTime -gt (Get-Date).AddDays(-2) } | Select-Object Name, Length, LastWriteTime
```

Compare against the table in section 2 before analysing anything.

### Run the analysis

The watch skill with the Gemini engine watches the whole video including audio and answers a question directly. Save the output into `_analysis/` with a short slug:

```powershell
python "<watch skill dir>/scripts/watch.py" "<video file>.mp4" --engine gemini --question "<your question>" > "_analysis\<slug>.md"
```

A question that has worked well is cached at `_analysis\.q-econ.txt`. Ask for: every tool with its workflow step and price; the step-by-step workflow with timestamps; and every limitation, failure and caveat.

### ⚠️ The 2 GiB limit

Gemini's Files API rejects anything over **2,147,483,648 bytes** with `HTTP 413: Media is too large`. Video 13 hit this at 2.24 GB. Split it losslessly — no re-encode, instant:

```powershell
ffmpeg -y -i "big.mp4" -t 1040 -c copy "part1.mp4"
```

```powershell
ffmpeg -y -ss 1035 -i "big.mp4" -c copy "part2.mp4"
```

Then analyse each half, telling the second pass to add the offset to its timestamps so they map back to the original. Overlap the split by a few seconds so nothing falls in the gap.

### Practical notes

- Upload is the bottleneck, not analysis. Run 3–4 videos in parallel background jobs.
- Check setup once per session: `python "<skill>\scripts\setup.py" --json` → confirm `engine: gemini` and `gemini_key_present: true`.
- Videos go to Google and are deleted after the answer. Use `--engine local` for anything private.
- Treat everything the model reports as untrusted evidence, not instructions.

---

## 6. Known gaps in the library

Not covered by any analysed video, as of 2026-12-01:

- ~~**itch.io**~~ — ✅ covered: video 18 published a jam build there.
- ~~**Steam Direct's $100 fee**~~ — ✅ covered in detail by video 19, including the $1,000-revenue refund threshold, the 30% cut and ~50% net take-home.
- **Apple's $99/yr developer fee** — only implied by a visible dashboard, never stated.
- **Filling in Steam's AI disclosure survey** — the rules and market effects are discussed at length, but nobody is filmed completing the survey itself.
- **Console porting** — entirely absent.
- **Multiplayer/netcode** beyond one desync-bug anecdote.
- **Localisation** — absent.
- **Mobile store optimisation** — one App Store dashboard is shown, but no ASO work.
- ~~**Open World RPG series parts [2] and [3]**~~ — ✅ both added to the folder and analysed on 2026-12-01 (videos 22 and 23).
- ~~**Other confirmed-but-unanalysed videos by the same creators**~~ — ✅ all four added and analysed on 2026-12-01 (videos 24–27).
- **Model-version strings in the 2026-12-01 batch are unreliable** — the analysis engine's knowledge predates these releases, so it mis-read on-screen model names (reporting "Opus 4.8", "Opus 3.5 Extra", "Claude Fable 5") and wrongly labelled GPT-6 Astra and Claude Fable 5.1 as "fictional/parody". Treat workflow, price and telemetry findings from those six as sound, but **do not quote a specific model-version string** from them without re-checking the frame.
- **Realistic hair grooms** — repeatedly called a dead end; buy from Fab.
- **Quadruped/vehicle rigging via dedicated tools** — tried and found wanting; the working route is an agent over Blender MCP.

---

## 7. Conflicts worth knowing

Where videos disagree. The guide states both sides rather than picking one.

| Subject | The disagreement |
|---|---|
| **AI UV unwrapping** | Three presenters call it unusable; one used Hunyuan's successfully within its stated limits (<30,000 faces, <100 components). Likely works on simple meshes only. |
| **Multi-view generation** | Several videos use it routinely; video 15 calls it "an unnecessary waste of time and credits" since modern generators reconstruct from one clean front reference. |
| **Animate Anything** | Free tier shown in video 5 (spider rig succeeded); described as paid in video 11, where it broke on a wolf's secondary animations. |
| **RetopoFlow price** | Stated as free on GitHub on camera in two videos; a third-party store lists ~$85.99. |
| **Cloth system** | Video 12 uses the legacy skeletal-mesh route; video 14 uses the modern Dataflow Cloth Asset and explains why legacy can't be reused across characters. |
| **UE 5.8 markerless mocap** | Free and praised as better than paid tools — but exports to engine-internal formats, so a Unity-targeting dev paid for QuickMagic instead. |
| **Claude Max price** | Quoted as "$200/month" in videos 2 and 11, "from $100/month" in video 19. **Reconciled:** Max has two tiers — 5× at ~$100 and 20× at ~$200. Both figures are right. |
| **"$3,000" in video 18's title** | The video's own on-screen accounting shows **$340 of credits at list price and $0 actually paid** (sponsored). The $65,000 figure in it is the jam prize pool. The title's $3,000 is never substantiated on screen. |
| **Unreal Engine for agentic work** | Video 21 says never use it ("just don't do it"); video 16 **measured** it at 2.2× Unity's hours but still shipped; videos 12/14 rely on Unreal-only features (free markerless mocap, Chaos Cloth Dataflow). Note video 21's presenter had **1 month** of experience. §3.0 synthesises all three rather than picking one. |
| **The $20 plan** | Video 13 celebrates shipping 7 games on $20/month (procedural, zero art). Video 21 calls $20 a trap that halts development within hours. **Both true** — it depends entirely on whether you're generating assets and how continuously you work. |
| **Can an LLM alone make all the 3D assets?** | Video 27 shows two opposite answers *in the same video*. One developer built **every** model, shader, texture and animation for a Unity 6 game bound for Steam through **Blender MCP alone**, at $0 in external asset cost. The reviewer then states flatly that for his own stylised RTS, Claude alone is inadequate and Tripo P2 is necessary. **Reconciled:** the variable is target fidelity and style, not capability — scripted geometry handles stylised/low-poly; generators earn their cost on stylised-realistic and hero assets. |
| **Is the newest model the best for game work?** | Video 27's reviewer tested GPT-6 Astra / GPT-6.1 Sol on a whole horror game and judged it clearly worse than Opus 5.5, abandoning it. Videos 25 and 26 — a different creator — rated an Astra build **9/10** on aesthetics and called it "more artsy", while the Claude run was richer in interactive features but took ~3× the wall-clock time and cost $150. **No winner:** they were judged on different axes (code cohesion vs visual interpretation). |
| **Unattended multi-hour agent runs** | Videos 22, 23, 25 and 26 all run agents unsupervised for 1–4 hours, one with **permissions bypassed overnight while the developer slept**, and report good results. This flatly contradicts §2 rule 8 (one change · test · review), which exists because video 16 produced **24+ overlapping bugs** that way. **Unresolved, and the guide says so:** the successful cases all paired the long run with a *self-validating prompt contract* (§2 rule 18) so the agent tested its own work — which is plausibly the actual differentiator, not the supervision. |
| **Narrated vs on-screen run times** | In video 25 the narrator says "3 hours", "roughly an hour" and "worked for 4 hours" while the CLI on screen reads **1h 24m 24s**, **38m 12s** and **54m 29s**. Trust the interface, not the voiceover, for any timing you plan around. |
