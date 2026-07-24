---
description: Log today's (or a given) study day into its README.md and update PROGRESS.md
argument-hint: [day-number] [notes about what you studied / did]
---

Help me log a study session for this System Design vault.

Arguments given: $ARGUMENTS

Steps:
1. Work out which day this is. If a day number was given in the arguments,
   use it. Otherwise, check `PROGRESS.md`'s phase table and scan day folders
   in order for the first one whose `README.md` status checkbox isn't
   `[x] Done` — if more than one plausible candidate exists, ask which day.
2. Open that day's `phase-*/day-NNN-*/README.md`.
3. Using whatever I've told you about what I studied, did, or found today
   (from the arguments above, or by asking me follow-up questions if I
   haven't said enough), fill in each section in my own words:
   - Study Notes
   - Active Recall (what I explained aloud, in my own words)
   - Application (the design/problem I worked through)
   - Notes Summary (5-10 lines)
   - Resources used today
   - Diagrams/assets (list anything I mention saving into `./assets/`)
   Don't paste verbatim excerpts from books/blogs — summarize in my words.
   Don't overwrite sections I've already filled in from a previous pass;
   append or merge instead.
4. If I indicate the day is fully done, tick the status checkbox to Done and
   fill in the completion date, then tick the corresponding row/date in
   `PROGRESS.md`'s phase table if this was the last day of that phase.
5. If this was a mock day, tell me to use `/mock-review` instead for the
   scorecard part.
6. Show me a short summary of what changed.
