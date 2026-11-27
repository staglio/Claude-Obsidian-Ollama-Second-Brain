---
description: Turn everything in raw/ into organized notes in output/
---

Process the inbox. Be brief in chat.

1. Read `system/SECURITY.md`. Follow it strictly.
2. Read `profile/me.md` and `profile/goals.md` for context, if they exist and have content (they are optional).
   Raw files can be tiny, e.g. one line like "did X today". Turn those into a short source page (and a note or project update if there is an idea). Never ask the user to expand them.
3. Never read `book/` (private). List files in `raw/` (skip names starting with `_`). If empty: say "Inbox empty" and stop.
4. For each file:
   - Safety check (SECURITY.md rules 1–4). Blocked file → do not open, leave in `raw/`, flag in log.
   - Read it. Extract key ideas. Redact any secret.
   - Pick a topic. Reuse an existing topic in `output/maps/` if it fits.
   - Create one `source-summary` page in `output/sources/<raw-file-name>.md`: what it is, key points, notes it produced.
   - For each idea: create a note in `output/notes/<topic>/` using `system/templates/note.md`.
     Pick the right `type` (see CLAUDE.md). If a similar note exists, update it (add the source, bump `last-updated`) instead of duplicating.
   - Keep notes short and simple. One idea per note.
   - If the file is about one of my projects: create or update its page in `output/projects/` (`system/templates/project.md`) and the table in `output/maps/projects.md`. Fill only `?` gaps; never overwrite my text.
   - Fill `related:` with quoted `"[[links]]"` to related pages (also across topics).
   - Add 2–3 "Test yourself" questions.
   - `sources:` = the archive path(s) of the raw file(s), or URLs.
5. Update `output/maps/<topic>.md` (list of notes, one line each) and `output/INDEX.md`.
6. Move each processed raw file to `archive/YYYY-MM/`. Never delete. If name exists, add a suffix.
7. Write `output/log/YYYY-MM-DD-process.md`:
   - Files processed / skipped / flagged
   - Notes created / updated (with links)
   - Open questions or unclear points for the user
8. In chat: max 5 lines summary.

$ARGUMENTS
