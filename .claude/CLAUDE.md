# System Design Mastery — 180-Day Study Vault

This repo is Rakib Hasan's personal study vault for a 180-day System Design
Mastery curriculum (see `ROADMAP.md` for the full source plan). It is a
notes/knowledge repo, not a software project — there is no build, no tests,
no app to run. Your job here is almost always one of:

1. Help log a day's study session into that day's `README.md`.
2. Help score/log a mock interview.
3. Update `PROGRESS.md` to reflect what's been completed.
3. Answer questions about system design topics, occasionally pulling in
   context from earlier days' notes in this repo.
4. Maintain the scaffold itself (`scripts/scaffold.py`) if the curriculum changes.

## Layout conventions

- `phase-N-<name>/README.md` — phase goal + exit criteria + day index.
- `phase-N-<name>/day-NNN-<slug>/README.md` — one day's template: Study Notes,
  Active Recall, Application, Notes Summary, Resources used, Diagrams/assets.
  `NNN` is always zero-padded to 3 digits so folders sort correctly.
- `phase-N-<name>/day-NNN-<slug>/assets/` — images, screenshots, `.excalidraw`
  files for that specific day. Keep assets scoped to the day they belong to
  rather than a shared top-level assets folder — it keeps each day
  self-contained and easy to review later.
- `mocks/MOCK-PROTOCOL.md` — the shared 60-minute mock structure + interviewer
  behavior rules (used by all 20 mocks).
- `mocks/mock-NN-<slug>.md` — one file per mock, holding that mock's scorecard
  (the 10-dimension rubric from `ROADMAP.md` Appendix A).
- `ROADMAP.md` — verbatim source curriculum. **Read-only reference** — don't
  edit it to reflect progress; that's what `PROGRESS.md` is for.
- `RESOURCES.md` — checklist of books/blogs/papers/tools (Appendix B copy).
- `PROGRESS.md` — the living tracker: phase completion, all 20 mock scores,
  parallel-track tallies (DSA problems/week, behavioral stories, applications).
- `scripts/scaffold.py` — idempotent generator for the whole phase/day/mocks
  tree, with the entire curriculum embedded as data. Re-run it after editing
  the embedded data (e.g. to fix a typo) — it will never overwrite a
  `README.md` that already has content, so it's safe against clobbering notes.

## Working conventions

- **Never overwrite existing notes.** A day's `README.md` is user-authored
  content once they've started filling it in. Append or edit surgically;
  don't regenerate wholesale.
- **Don't invent progress.** Only tick a status checkbox or fill in
  `PROGRESS.md` when the user actually confirms a day/mock is done — ask if
  it's ambiguous whether they finished.
- When asked to "log today" or similar without a day number, figure out which
  day is current by checking `PROGRESS.md`'s phase table and scanning for the
  first day folder whose `README.md` status checkbox isn't `[x] Done`, in day
  order. If more than one candidate is plausible, ask which day.
- When helping fill in a day's notes from a conversation, write in the
  user's own words/summary of what they studied — don't paste large verbatim
  excerpts from books or blogs (copyright + it defeats the "active recall in
  your own words" point of the exercise).
- Mock scorecards: fill the rubric table in the specific `mocks/mock-NN-*.md`
  file first, then mirror the per-dimension scores + average into the mock
  row in `PROGRESS.md`.
- If the user references "day X", resolve it to the folder via the day
  number prefix (`day-0XX-*`), don't guess by topic name alone since topics
  can be similar across phases.

## Context on the user

Rakib Hasan has production experience with Redis (cluster/sentinel/streams),
Postgres (internals, connection pooling, query optimization, online schema
migration), Elasticsearch + CDC pipelines (Debezium), and a large-scale
notification/push system (100M+/day). These map to the ⭐/`[STAR]` days in the
roadmap — on those days, help with articulation/rehearsal (explaining aloud,
tightening the story with real numbers) rather than treating the material as
new. He also writes technical content in Bangla and is targeting FAANG-style
interviews; system design is one third of that loop (see `ROADMAP.md`
Appendix C for the other two thirds — DSA and behavioral prep — which live
outside this repo).
