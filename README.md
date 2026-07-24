# System Design Mastery — 180-Day Study Vault

This repo is where all study notes, diagrams, `.excalidraw` files, and other
materials for the 180-day System Design Mastery curriculum live — one folder
per day, grouped by phase.

## Layout

```
phase-1-foundations/
  README.md                      <- phase goal, exit criteria, day index
  day-001-latency-numbers.../
    README.md                    <- today's topic, focus, and note template
    assets/                      <- images, screenshots, .excalidraw files
  day-002-.../
  ...
phase-2-data-layer/
...
phase-9-interview-craft/

mocks/
  MOCK-PROTOCOL.md               <- the shared 60-minute mock protocol + rubric pointer
  mock-01-url-shortener.md       <- per-mock scorecard (one file per mock, #1-#20)
  ...

ROADMAP.md                       <- full original curriculum, verbatim, for reference
RESOURCES.md                     <- books / blogs / papers / tools checklist (Appendix B)
PROGRESS.md                      <- phase + mock + parallel-track tracker (Appendix D)
scripts/scaffold.py              <- regenerates the folder tree (idempotent, see below)
.claude/                         <- Claude Code project conventions + helper commands
```

Day folder names are `day-NNN-slug`, zero-padded so they sort correctly (day-001
… day-180). Mock days additionally link to the matching file(s) in `mocks/`.

## Daily workflow

Each day is a 3-hour block. Open that day's `README.md` — it already has the
topic and focus/deliverable filled in from the curriculum — and fill in the
four sections as you go:

| Block | Time | Section in the day's README |
|---|---|---|
| Study | 90 min | 1. Study Notes |
| Active recall | 30 min | 2. Active Recall — explain aloud, no notes, ideally recorded |
| Application | 45 min | 3. Application — sketch a design, do the math, save diagrams to `assets/` |
| Notes | 15 min | 4. Notes Summary — 5-10 lines, your own words, never copy-paste |

Drop images, screenshots, and `.excalidraw` files straight into that day's
`assets/` folder and link them from the README so they stay attached to the
day they belong to.

Rules worth keeping in view (from the roadmap):
- Explain every topic aloud, every day — articulation is what interviews test.
- Draw by hand or on a whiteboard tool, not by typing — it's the only way to
  find your diagramming weaknesses before an interviewer does.
- Compute every estimation drill; never skim the math.
- ⭐/`[STAR]` days are strengths — rehearse articulation, don't "study" them as new material.
- Never skip a mock. Mocks are the only real measurement in this plan.
- Keep DSA running in parallel at ~5 hrs/week — see `ROADMAP.md` Appendix C.

## Mock days

Every 🎯 mock day's README points at the shared `mocks/MOCK-PROTOCOL.md` (the
60-minute structure and interviewer-behavior rules) and at its own
`mocks/mock-NN-*.md` file, which holds the rubric scorecard for that specific
run. Fill the scorecard in immediately after each mock, while the feedback is
fresh, then transfer the average into `PROGRESS.md`.

## Updating progress

After finishing a day: tick its status checkbox in that day's `README.md`,
then tick it off in `PROGRESS.md`'s phase table. After a mock: fill the
scorecard in `mocks/mock-NN-*.md`, then copy the per-dimension scores into the
mock table in `PROGRESS.md`.

## Regenerating the structure

`scripts/scaffold.py` is idempotent — it never overwrites a `README.md` that
already exists, so it's safe to re-run after fixing a typo in the script's
embedded curriculum data. It will only fill in missing folders/files.

## Working with Claude Code here

See `.claude/CLAUDE.md` for the conventions Claude follows in this repo, and
`.claude/commands/` for helper slash commands (`/log-day`, `/mock-review`) that
speed up daily logging and post-mock scoring.
