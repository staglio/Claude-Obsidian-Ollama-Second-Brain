---
title: "Claude × Obsidian Second Brain"
type: project
sources: [archive/2026-11/github-claude-obsidian-second-brain.md]
related: ["[[github-claude-obsidian-second-brain]]", "[[atomic-notes]]", "[[link-to-old-notes]]", "[[rules-file-is-the-product]]", "[[flag-dont-fix]]"]
created: 2026-11-26
last-updated: 2026-11-26
status: done
tools: [Claude Code, Obsidian, Markdown]
repo: https://github.com/staglio/Claude-Obsidian-Second-Brain
---

## In one line
A notebook that organizes itself: I write messy notes, Claude files them.

## Question
Organizing notes helps you learn, but it is slow and boring, so nobody does it. Can an AI do the filing while I do the thinking?

## Data
My study notes from a machine learning course (lectures, quick thoughts, questions).

## How I did it
1. **Obsidian vault** = a folder of text files that link to each other: Inbox → Notes → Maps → Sources → Archive.
2. **Rules file** (`CLAUDE.md`) tells Claude how to behave: one idea per note, never invent links, never delete.
3. **3 commands**, written in plain English:
   - `/process` — turns inbox notes into small linked notes and archives the original.
   - `/connect` — suggests missing links, asks before changing anything.
   - `/ask` — answers questions using only my notes, with citations.

## Results
- Demo vault: 17 notes, 3 maps, 3 lecture summaries on ML basics.
- Notes connect into one network, visible in Obsidian's graph.
- Doubtful claims get flagged ("Check this"), not silently fixed.

## What I learned
- [[rules-file-is-the-product]] — clear rules matter more than clever prompts.
- [[flag-dont-fix]] — I trust the AI only if its changes are visible.
- [[link-to-old-notes]] — learning = linking new ideas to what I already know.
- [[atomic-notes]] — the hard part is deciding how big a note should be.

## Limits & next steps
- Runs only when I type the command. No undo. Same input can give slightly different notes.
- Next: this repo (Second Brain v2) adds `/compass` (direction) and `/health` (checks).

## How I explain it (30 sec)
> Taking notes is easy; organizing them is what makes you learn, and it's the step everyone skips. I built a system where I drop messy notes in an inbox and Claude Code splits them into small linked notes, files them and reports what it did. All the behavior lives in one plain-text rules file. The key lesson: strict rules like "flag, don't fix" are what make AI output trustworthy.
