# Knowledge base — sanitised snapshots

**These are not live copies. Do not re-sync them from a working folder.**

| File | What it is |
|---|---|
| `AI-Game-Dev-Workflows-2026.md` | The synthesis guide: phased roadmap, 19 discipline workflows, 109 catalogued tools with prices, cost models, an 86-item gotchas checklist |
| `VIDEO-INDEX.md` | Which videos are analysed, the topic → video map, known gaps, documented conflicts |
| `PROJECT-INTAKE.md` | The long-form eight-question intake |
| `_templates/` | The per-project context template and the day-one kit |
| `_projects/README.md` | The one-folder-per-project convention |

## Why "do not re-sync"

The author's working copies live on their own machine and contain **absolute paths specific to it** — where the videos sit, where a plugin cache is. These shipped copies have those paths removed or replaced with a placeholder, because a stranger cloning this repo must not inherit someone else's folder layout.

So the two diverge **on purpose**, and the divergence grows every time the author edits their working copy. A well-meaning `cp` from a working folder to here will:

1. Reintroduce personal paths, and
2. **Fail CI**, which greps `bootstrap/knowledge/` for exactly that.

The CI failure is the safety net working. If you hit it, you have re-synced something you should have merged by hand.

## If the guide genuinely needs updating

Copy it, then **remove every absolute path** before committing. At the time of writing that means one in `VIDEO-INDEX.md` — a path into the author's plugin cache, in the "how to analyse a newly added video" section, which should read `<watch skill dir>/scripts/watch.py` instead.

Check your work the way CI does:

```bash
grep -rInE 'C:\\Users|[A-Z]:\\[0-9]|/Users/[a-z]|/home/[a-z]+/' bootstrap/knowledge
```

Nothing should match.

## What is deliberately absent

The **29 per-video analysis reports** (~533 KB) are not distributed. They are AI-generated summaries of third-party YouTube videos, detailed enough to substitute for watching them — which is a redistribution question this repo does not want to answer on anyone's behalf.

The guide and the index are the author's own synthesis and index, which is why those travel.

**No video files are in this repository.** They are linked, never hosted. The index carries confirmed URLs and credits every channel.

---

*Part of [claude-gamedev-skills](https://github.com/ThiinkMG/claude-gamedev-skills). MIT-licensed under `bootstrap/`.*
