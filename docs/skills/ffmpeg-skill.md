# `ffmpeg-skill` — video and audio editing, locally

> **In one sentence:** It edits video and audio on your own machine with FFmpeg — cutting, joining, reframing, captions, loudness, platform exports — with no cloud and no upload.

| | |
|---|---|
| **Slash command** | `/ffmpeg-skill` |
| **Arguments** | None — describe the edit; it routes to the right script |
| **Lives at** | `~/.claude/skills/ffmpeg-skill/` — 42 scripts plus `references/` and an MCP server |
| **Scope** | Personal, and copied to the games root as a universal agent |
| **Difficulty** | Beginner to use, Intermediate to install |
| **Needs** | **FFmpeg 6.1+** and **Python 3.10+**. Standard library only, no packages, no cloud |

---

## 1. Overview and how it works

Game development produces a lot of video — trailers, devlogs, store-page clips, bug recordings, capture for an animation reference. FFmpeg does all of it and its command line is famously hard to hold in your head.

This skill wraps **42 Python scripts** over FFmpeg, each one handling a task with sane defaults: cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR-to-SDR conversion, platform exports and format checks. You describe what you want; it picks the script and the flags.

Two properties make it a good fit for game work:

- **Everything runs locally.** Nothing uploads. Standard library only — no `pip install`. For unreleased game footage, that matters more than convenience.
- **It has a defined scope.** The skill is explicit about what it decides and what it asks you, which keeps it from making creative choices on your behalf.

It also ships an **MCP server**, which exposes 12 tools by default. All 42 scripts stay callable by name regardless, and you can narrow the MCP list with an environment variable if 12 is more than you need.

## 2. When to use (and when not to)

**Use it when**

- You mention any video or audio file — `.mp4`, `.mov`, `.wav`, `.m4a` — or footage, captions, a reel or a short.
- You're exporting for YouTube, TikTok or a storefront and need the right format.
- You need loudness normalised to a LUFS target.
- You want silence trimmed from a long devlog recording.
- You need to check whether a file actually meets a platform's spec.

**Don't use it when**

- **You want creative editing decisions** — what to cut, how to pace it. It executes edits; it doesn't direct.
- **You want to generate video or audio.** This is an editor, not a generator.
- **You want to upload one of these tutorial videos anywhere.** Those are third-party content: link them, never re-host.

## 3. Triggers and slash commands

| How it starts | Example |
|---|---|
| Slash command | `/ffmpeg-skill` |
| Spoken phrase | Any mention of a video or audio file, footage, captions, a reel or short, YouTube/TikTok delivery, LUFS, or ffmpeg — **even without the word "edit"** |

That last point is deliberate: saying "this clip is too long" is enough.

**How work actually runs:**

```powershell
python3 <skill-dir>/scripts/<name>.py
```

`--help` on any script lists every flag. A routing table in the skill maps a request to the right script.

## 4. Setup steps

1. **Install FFmpeg 6.1 or newer** and confirm:

   ```powershell
   ffmpeg -version
   ```

   ⚠️ The version matters. Older FFmpeg silently lacks filters the scripts rely on.

2. **Confirm Python 3.10 or newer:**

   ```powershell
   python --version
   ```

3. **Install the skill.** The easiest route is its own setup command, which places it at `~/.claude/skills/ffmpeg-skill`:

   ```powershell
   npx ffmpeg-skill setup
   ```

   Or copy the whole directory manually — `SKILL.md`, `scripts/` (42 files), `references/`, `mcp/` and `docs/`.

4. **Optional — narrow the MCP tool list.** The MCP server exposes 12 tools by default. For a smaller editing-focused set:

   ```powershell
   $env:FFMPEG_SKILL_MCP_TOOLS = "probe,cut,fit,export,check"
   ```

   All 42 scripts remain callable by name either way.

5. **Optional — install as a universal agent** at the games root via `/49-game-dev check`. Refresh it later with `npx ffmpeg-skill setup`.

**Check it worked:** ask it to probe any video file. You should get a format report rather than an error about a missing binary.

## 5. Inputs the user should prepare beforehand

- [ ] **The actual file paths.** Quote anything containing spaces.
- [ ] **FFmpeg 6.1+ and Python 3.10+ on your PATH.**
- [ ] **Your target platform**, if exporting — YouTube, TikTok, a storefront. Each has different requirements and the skill knows them.
- [ ] **Timestamps, if you're cutting.** Roughly is fine; it will ask if it needs precision.
- [ ] **A loudness target, if you care** — otherwise it uses a sensible default.
- [ ] **Disk space.** Video operations are large, and some need an intermediate file.

## 6. Use cases

### "Cut this devlog down"
Trims to timestamps, or removes silence automatically from a long recording — the single biggest time-saver on devlog footage.

### "Export this for TikTok"
Reframes to vertical and applies the platform's format requirements, rather than you looking them up.

### "The audio is too quiet"
Normalises to a LUFS target, which is what platforms actually measure.

### "Add captions"
Burns in or attaches captions depending on where it's going.

### "Does this meet the spec?"
Checks a file against a platform's requirements before you waste an upload finding out.

### "This HDR capture looks washed out"
Converts HDR to SDR properly, rather than the naive conversion that greys everything.

## 7. Step-by-step how-to

1. **Describe the edit and name the file.** "Cut the first 30 seconds off `devlog3.mp4`".
2. **It probes the file first.** Codec, resolution, duration, audio layout — because the right flags depend on what's actually in the file.
3. **It asks only what it genuinely needs.** The skill is explicit about what it assumes versus what it must ask, so you don't get interrogated about defaults.
4. **The script runs** with the chosen flags.
5. **You get a structured report** — the skill has a defined report format, so you can see what it did rather than guessing from a new file appearing.
6. **Check the output** before deleting the original. Always.

**You're done when:** the output file exists and the report says what was changed.

## 8. Incremental build vs. one-shot — which to use

| Approach | Use when | Cost of being wrong |
|---|---|---|
| **Incremental** — one operation, check, then the next | Anything you care about, or any long source file | Low. You spot a wrong crop on the first clip, not after a batch |
| **One-shot** — chain several operations in one pass | A quick throwaway, or a chain you've already validated on one file | Re-encoding repeatedly degrades quality. A wrong flag early means every later step inherits it |

**Recommended here: incremental, and watch for re-encoding.** Each lossy pass costs quality, so where an operation can be done with a stream copy rather than a re-encode, that's worth knowing. (That property is also how an oversized video gets split for analysis without any quality loss at all — a copy-mode split is exact.)

## 9. Best prompting tips

- **Name the file explicitly**, with quotes if it has spaces. Ambiguity here produces the wrong file edited.
- **Say the destination platform.** "For YouTube" selects a whole set of correct defaults.
- **Give rough timestamps** and let it ask if it needs precision.
- **Ask it to probe first** when you're unsure what you have. Codec surprises explain most unexpected results.
- **Say if quality matters more than speed.** It changes whether a stream copy or a re-encode is appropriate.
- **Keep the original until you've checked the output.** The scripts write new files, but verify before deleting anything.

### Example prompts

**Trimming a long devlog**
```text
I've got "devlog3-raw.mp4", about 40 minutes of screen capture with long silent
gaps while I was reading code. Remove the silences, then cut it to start at the
first spoken word. Keep quality high — this is going on YouTube.
```

**Platform export**
```text
Take "trailer-master.mov" and give me two exports: one for YouTube at the best
quality that's sensible, and one vertical cut for TikTok from the 8s to 38s
section. Normalise the audio on both.
```

**Checking before uploading**
```text
Probe "store-trailer.mp4" and tell me whether it meets Steam's requirements for
a store trailer. Don't change anything yet — I just want to know what's wrong.
```

## 10. Pros and cons

| Pros | Cons |
|---|---|
| Entirely local — unreleased footage never leaves your machine | You must install FFmpeg and Python yourself |
| Standard library only, no `pip install` | FFmpeg below 6.1 fails in confusing ways |
| 42 scripts covering the real breadth of video work | A large surface; you rely on its routing to pick correctly |
| Knows platform requirements, so you stop looking them up | Platform specs change; verify before a big upload |
| Structured report, so you can see what it did | — |
| MCP server with a configurable tool list | 12 default MCP tools may be more than you want in context |
| Explicit about what it decides vs. asks | It won't make creative choices for you |

## 11. Things to keep in mind

- ⚠️ **FFmpeg 6.1+ is a hard requirement.** Older versions lack filters the scripts use, and the failures are not obvious.
- ⚠️ **Never edit, move or overwrite an original you can't replace.** Especially true for third-party footage. Work on copies.
- **Don't re-host third-party video.** The tutorial videos referenced across this site are other people's copyrighted content — link them. That is also why this documentation hosts no video files.
- **Repeated re-encoding costs quality.** Chain operations in one pass where you can, or use stream copy where the operation allows it.
- **Video work needs real disk space**, and some operations write an intermediate file.
- **Check output before deleting input.** A wrong flag produces a file that exists and is wrong.
- **The skill has a section on "things that look right but are wrong."** Worth reading once — it covers the traps that produce plausible-looking broken output.

## 12. Related videos

No video documents this skill. Two of the analysed videos are relevant to the kind of work it supports.

| Video | Channel | Why it's relevant |
|---|---|---|
| [AI Can Now Create VFX For Your Game & Characters](https://www.youtube.com/watch?v=ZksPNRPupWs) | Stefan 3D AI | The VFX workflow runs on video reference and timing specs — exactly the material you end up cutting and reframing |
| [Making an Open World RPG with AI [1]](https://www.youtube.com/watch?v=bm67BRQHn_I) | tef | Uses an animated menu cinemagraph, which is a short looping video asset — a concrete case for local video editing in a game pipeline |

## 13. Related skills

| Skill | What it does instead | Page |
|---|---|---|
| `/ai-gamedev-workflow` | Which AI tools to use for generating video and audio, and what they cost | [ai-gamedev-workflow](ai-gamedev-workflow.md) |
| `the-narrator` | Script and dialogue writing — the content, not the edit | [the-narrator](the-narrator.md) |
| `/49-game-dev` | Installs this as a universal agent at the games root | [49-game-dev](49-game-dev.md) |

---

*Part of the [Claude Game Dev Skills](../index.md) reference. Last updated: 2026-12-01.*
