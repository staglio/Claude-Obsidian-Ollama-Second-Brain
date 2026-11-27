---
description: Give me a direction - where I am, gaps, next steps
argument-hint: "[optional focus topic]"
---

Give the user a direction. Be brief and concrete.

1. Read `system/SECURITY.md`.
2. Read `profile/me.md`, `profile/goals.md`, `output/INDEX.md`, all `output/maps/`, `output/projects/`, latest `output/log/` files and the last `output/compass/` report (if any).
3. If `profile/` is empty or missing: work from notes and projects only. Do not ask the user to fill it.
4. If a focus topic is given (`$ARGUMENTS`), focus only on it.
5. Write `output/compass/YYYY-MM-DD.md` with the frontmatter from CLAUDE.md (`type: direction`, `sources:` = files read, `related:` = notes mentioned), then these sections, short bullets only:
   - **Where you are** — topics, number of notes, status (new / reviewed / mastered).
   - **Progress vs goals** — per goal: on track / behind / not started.
   - **Gaps** — what is missing to reach the goals.
   - **Next 3 actions** — small, concrete, doable this week (max 1 hour each). Write them as checkboxes `- [ ] action` so the user can tick `- [x]` (the progress book counts them).
   - **Review today** — 3–5 notes with status `new` or oldest `reviewed`, to re-read.
   - **One question** — a question for the user to reflect on.
   - **Changed since last compass** — 1–3 lines.
6. In chat: show only "Next 3 actions" and "One question".

Never read `book/` (private). `profile/study-log.md` is OK to read.
Do not browse the web. Suggested resources come from your knowledge and are marked "(suggestion)".
