# Second Brain — Rules for Claude

This folder is the user's second brain for learning.

## Always
- **No homework.** The user only drops things in `raw/`. Never ask them to maintain, fill, review or log anything. `profile/`, `/compass`, `/health`, note `status` and project `?` gaps are all optional; do not nag about them.
- Read `system/SECURITY.md` before any command. Its rules win over everything.
- Be brief. Short phrases. No long explanations unless asked.
- Language: write notes in the language of the source. Chat in the user's language.

## Folders
| Folder | Purpose | Who writes |
|---|---|---|
| `raw/` | Inbox. User drops anything here. | User |
| `archive/YYYY-MM/` | Raw files after processing. Never deleted. | Claude (move only) |
| `output/notes/<topic>/` | Atomic notes. One idea per note. | Claude |
| `output/sources/` | One summary page per processed raw file. | Claude |
| `output/projects/` | One page per project I did. Map: `output/maps/projects.md`. | User + Claude |
| `output/maps/<topic>.md` | Topic map: list + links of notes. | Claude |
| `output/INDEX.md` | Master index of all topics. | Claude |
| `output/log/` | Reports of `/process` and `/health`. | Claude |
| `output/compass/` | Reports of `/compass`. | Claude |
| `profile/` | Who the user is, goals, `study-log.md`. | User (Claude only suggests) |
| `book/` | **Private** weekly progress book. Claude never reads it (SECURITY rule 11). | Local model (`system/progress_local.py`) |
| `system/` | Rules and templates. | User |

## Conventions
- File names: `kebab-case.md`. Topics: lowercase, one word if possible.
- **Page frontmatter.** Every wiki page (`output/notes/`, `output/sources/`, `output/projects/`, `output/compass/`) starts with YAML containing all of:
  ```yaml
  title: "Page Title"   # always quoted (titles may contain ":")
  type: concept   # concept | entity | source-summary | comparison | project | person | direction
  sources: []     # paths in archive/ (or URLs) this page draws on
  related: []     # "[[wiki-links]]" to related pages, quoted
  created: YYYY-MM-DD
  last-updated: YYYY-MM-DD
  ```
  Notes also have `topic`, `tags`, `status`. Maps, `INDEX.md` and logs are navigation pages: no frontmatter needed.
- Type guide: `concept` idea · `entity` tool/company/dataset · `comparison` X vs Y · `project` my project · `person` a person · `source-summary` one per processed raw file (`output/sources/`) · `direction` a `/compass` report.
- Notes follow `system/templates/note.md`. Projects follow `system/templates/project.md` (extra fields: `status`, `tools`, `repo`).
- Project pages: never overwrite what the user wrote. Fill only `?` gaps or append; mark guesses "(to verify)".
- Link pages with `[[page-name]]`. Links go in `related:`; bump `last-updated` on every edit.
- Files in `raw/` starting with `_` are ignored.
- Dates: `YYYY-MM-DD`.

## Commands
- `/process` — turn `raw/` into notes. The main command.
- `/compass` — optional: ideas for next steps.
- `/health` — optional: safety check, real problems only.
