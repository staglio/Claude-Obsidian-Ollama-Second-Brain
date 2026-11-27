"""
Progress Book — a weekly chapter written by a LOCAL language model (Ollama).

What it does, in four steps:
    1. READ     the vault: every note, project and source page (read-only).
    2. COMPARE  it with last week's snapshot: what is new, what changed.
    3. ASK      a local model (Ollama, on this PC) to tell the week as a short story,
                then CHECK the story against the facts (numbers, project names).
                If it fails twice, the plain facts are used instead.
    4. WRITE    the chapter to book/YYYY-Www.md and save a new snapshot.

Why a local model?
    The book is private. Nothing leaves this computer: the only network call
    goes to Ollama on localhost. Claude Code is blocked from reading book/.

How to run it:
    python system/progress_local.py                    # chapter for this week
    python system/progress_local.py --week 2026-W48    # chapter for a given week
    python system/progress_local.py --no-story         # numbers only, no model
    python system/progress_local.py --model llama3.1:8b

Requirements:
    Python 3.9+ (standard library only, nothing to install).
    Ollama running, with a model pulled:  ollama pull qwen3:8b
"""

from __future__ import annotations  # lets "date | None" work on Python 3.9

import argparse
import json
import os
import re
import urllib.request
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path


# =============================================================================
# SETTINGS
# Values can be changed with environment variables, without touching the code.
# =============================================================================

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
DEFAULT_MODEL = os.environ.get("BRAIN_MODEL", "qwen3:8b")

# The vault is the folder that contains system/ (one level above this file).
DEFAULT_VAULT = Path(__file__).resolve().parent.parent

# How long we wait for the model before giving up (seconds).
# Local models on a laptop can be slow, so this is generous.
MODEL_TIMEOUT_SECONDS = 600

# Max items shown in each list of the chapter, to keep it short.
MAX_ITEMS_IN_LIST = 20


# =============================================================================
# DATA SHAPES
# Small containers that give a name to each piece of information.
# =============================================================================

@dataclass
class Note:
    slug: str           # file name without ".md", e.g. "r-squared"
    title: str
    topic: str          # e.g. "statistics"
    status: str         # new | reviewed | mastered
    created: date | None


@dataclass
class Project:
    slug: str
    title: str
    status: str         # idea | active | done | paused


@dataclass
class Source:
    slug: str
    title: str


@dataclass
class Vault:
    """Everything we read from the vault, at this moment."""
    notes: dict[str, Note] = field(default_factory=dict)
    projects: dict[str, Project] = field(default_factory=dict)
    sources_this_week: list[Source] = field(default_factory=list)


@dataclass
class Changes:
    """What changed compared with last week."""
    new_notes: list[str] = field(default_factory=list)                    # slugs
    note_status_changes: list[tuple[str, str, str]] = field(default_factory=list)     # (slug, old, new)
    new_projects: list[str] = field(default_factory=list)                 # slugs
    project_status_changes: list[tuple[str, str, str]] = field(default_factory=list)  # (slug, old, new)

    def is_quiet_week(self, vault: Vault) -> bool:
        nothing_changed = not (
            self.new_notes
            or self.note_status_changes
            or self.new_projects
            or self.project_status_changes
        )
        return nothing_changed and not vault.sources_this_week


# =============================================================================
# STEP 0 — SMALL HELPERS
# =============================================================================

def read_text(path: Path) -> str:
    """Return the content of a file, or an empty string if it cannot be read."""
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def read_frontmatter(path: Path) -> dict[str, str]:
    """
    Read the YAML header at the top of a Markdown page.

    A page looks like this:
        ---
        title: "R-squared"
        topic: statistics
        status: new
        ---
        ...body...

    We only need simple "key: value" lines, so we parse them by hand
    instead of installing a YAML library.
    """
    text = read_text(path)

    # Grab everything between the first two "---" lines.
    header_match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not header_match:
        return {}

    values = {}
    for line in header_match.group(1).splitlines():
        # "key: value   # optional comment"
        line_match = re.match(r"^([\w-]+):\s*(.*?)\s*(#.*)?$", line)
        if line_match:
            key = line_match.group(1)
            value = line_match.group(2).strip().strip('"')
            values[key] = value
    return values


def parse_date(text: str) -> date | None:
    """Turn "2026-11-26" into a date. Return None if it is not a date."""
    try:
        return date.fromisoformat(text[:10])
    except ValueError:
        return None


def current_week_label(today: date) -> str:
    """Return the ISO week of a day, e.g. "2026-W48"."""
    year, week_number, _ = today.isocalendar()
    return f"{year}-W{week_number:02d}"


def week_start_and_end(week_label: str) -> tuple[date, date]:
    """From "2026-W48" return (Monday, Sunday) of that week."""
    year_text, week_text = week_label.split("-W")
    monday = date.fromisocalendar(int(year_text), int(week_text), 1)
    sunday = monday + timedelta(days=6)
    return monday, sunday


def is_within(day: date | None, start: date, end: date) -> bool:
    return day is not None and start <= day <= end


def plural(count: int, word: str) -> str:
    """plural(1, "note") -> "1 note",  plural(3, "note") -> "3 notes"."""
    return f"{count} {word}" if count == 1 else f"{count} {word}s"


# =============================================================================
# STEP 1 — READ THE VAULT
# =============================================================================

def read_vault(vault_dir: Path, week_start: date, week_end: date) -> Vault:
    """Read notes, projects and this week's sources. Never writes anything."""
    vault = Vault()

    # Notes live in output/notes/<topic>/<note>.md
    for path in sorted(vault_dir.glob("output/notes/*/*.md")):
        info = read_frontmatter(path)
        vault.notes[path.stem] = Note(
            slug=path.stem,
            title=info.get("title", path.stem),
            topic=info.get("topic", ""),
            status=info.get("status", "new"),
            created=parse_date(info.get("created", "")),
        )

    # Projects live in output/projects/<project>.md
    for path in sorted(vault_dir.glob("output/projects/*.md")):
        info = read_frontmatter(path)
        vault.projects[path.stem] = Project(
            slug=path.stem,
            title=info.get("title", path.stem),
            status=info.get("status", ""),
        )

    # Sources: one page per processed file. We only keep this week's.
    for path in sorted(vault_dir.glob("output/sources/*.md")):
        info = read_frontmatter(path)
        if is_within(parse_date(info.get("created", "")), week_start, week_end):
            vault.sources_this_week.append(
                Source(slug=path.stem, title=info.get("title", path.stem))
            )

    return vault


# =============================================================================
# STEP 2 — COMPARE WITH LAST WEEK
# A "snapshot" is a small JSON file that remembers the status of every note
# and project at the end of a week. Next week we compare against it.
# =============================================================================

def load_previous_snapshot(snapshot_dir: Path, week_label: str) -> tuple[dict, str | None]:
    """
    Find the most recent snapshot BEFORE this week.
    Return (snapshot, its week label), or ({}, None) if this is the first chapter.
    """
    # Week labels sort correctly as text: "2026-W09" < "2026-W10".
    older_files = sorted(
        path for path in snapshot_dir.glob("*.json") if path.stem < week_label
    )
    if not older_files:
        return {}, None

    latest = older_files[-1]
    snapshot = json.loads(latest.read_text(encoding="utf-8"))
    return snapshot, latest.stem


def find_changes(vault: Vault, previous: dict, week_start: date, week_end: date) -> Changes:
    changes = Changes()
    previous_notes = previous.get("notes", {})
    previous_projects = previous.get("projects", {})
    is_first_chapter = not previous

    # --- Notes ---
    for slug, note in vault.notes.items():
        if is_first_chapter:
            # No snapshot yet: a note is "new" if it was created this week.
            if is_within(note.created, week_start, week_end):
                changes.new_notes.append(slug)
        elif slug not in previous_notes:
            changes.new_notes.append(slug)
        else:
            old_status = previous_notes[slug]["status"]
            if old_status != note.status:
                changes.note_status_changes.append((slug, old_status, note.status))

    # --- Projects ---
    for slug, project in vault.projects.items():
        if is_first_chapter:
            continue  # nothing to compare with yet
        if slug not in previous_projects:
            changes.new_projects.append(slug)
        else:
            old_status = previous_projects[slug]["status"]
            if old_status != project.status:
                changes.project_status_changes.append((slug, old_status, project.status))

    return changes


def make_snapshot(vault: Vault) -> dict:
    """What we save to compare against next week: only the statuses."""
    return {
        "notes": {slug: {"status": note.status} for slug, note in vault.notes.items()},
        "projects": {slug: {"status": p.status} for slug, p in vault.projects.items()},
    }


# =============================================================================
# STEP 3 — ASK THE LOCAL MODEL FOR A SHORT STORY
# =============================================================================

def build_fact_sentences(vault: Vault, changes: Changes) -> list[str]:
    """
    Turn the computed changes into short, plain English sentences.

    Why sentences and not raw data? Small models make fewer mistakes when
    they only have to REPHRASE facts, not interpret a data structure.
    Empty categories are left out, so the model cannot talk about them.
    """
    facts = []

    added = [vault.notes[s].title for s in changes.new_notes]
    if added:
        topics = sorted({vault.notes[s].topic for s in changes.new_notes})
        facts.append(f"I added {plural(len(added), 'new note')}, about: {', '.join(topics)}.")
        facts.append(f"Some of the new notes: {'; '.join(added[:8])}.")
    else:
        facts.append("I added no new notes.")

    # Split status changes by destination, so "reviewed" and "mastered"
    # can never be mixed up.
    for status in ("reviewed", "mastered"):
        titles = [
            vault.notes[s].title
            for s, _old, new in changes.note_status_changes
            if new == status
        ]
        if titles:
            facts.append(f"{plural(len(titles), 'note')} moved to '{status}': {'; '.join(titles)}.")

    if vault.sources_this_week:
        titles = [source.title for source in vault.sources_this_week]
        facts.append(f"I processed {plural(len(titles), 'source file')}: {'; '.join(titles)}.")

    for slug in changes.new_projects:
        project = vault.projects[slug]
        facts.append(f"New project page: {project.title} (status: {project.status}).")

    for slug, old, new in changes.project_status_changes:
        facts.append(f"Project {vault.projects[slug].title} changed status from {old} to {new}.")

    facts.append(f"The vault now has {len(vault.notes)} notes in total.")
    return facts


def build_prompt(fact_sentences: list[str]) -> str:
    """The model only sees the fact sentences, and strict rules on how to use them."""
    numbered_facts = "\n".join(
        f"{number}. {fact}" for number, fact in enumerate(fact_sentences, start=1)
    )
    rules = [
        "You write the 'Story' paragraph of a student's private weekly learning log.",
        "RULES:",
        "- Rewrite the FACTS below as one short paragraph (60-120 words).",
        "- Use ONLY these facts. Do not add events, numbers, feelings or opinions.",
        "- Do not mention anything that is not in the facts (e.g. projects completed, notes moved).",
        "- Keep every number exactly as written. Write numbers as digits.",
        "- First person ('I'), past tense, plain English. No advice, no goals, no lists.",
        "- Output only the paragraph, without a heading.",
    ]
    return "\n".join(rules) + "\n\nFACTS:\n" + numbered_facts


# Number words a model might use instead of digits ("four projects").
NUMBER_WORDS = {
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
}


def find_story_problems(story: str, fact_sentences: list[str], vault: Vault) -> list[str]:
    """
    A cheap, deterministic check of the model's story. Returns a list of problems
    (empty list = the story passed).

    1. Every number in the story must also appear in the facts.
    2. A project may be named only if the facts name it.
    """
    facts_text = " ".join(fact_sentences)
    allowed_numbers = {int(n) for n in re.findall(r"\d+", facts_text)}
    problems = []

    story_numbers = [int(n) for n in re.findall(r"\d+", story)]
    for word in re.findall(r"[a-z]+", story.lower()):
        if word in NUMBER_WORDS:
            story_numbers.append(NUMBER_WORDS[word])
    for number in story_numbers:
        if number not in allowed_numbers:
            problems.append(f"number {number} is not in the facts")

    for project in vault.projects.values():
        if project.title in story and project.title not in facts_text:
            problems.append(f"project '{project.title}' is not in the facts")

    return problems


def write_story(vault: Vault, changes: Changes, model: str) -> tuple[str, str]:
    """
    Ask the model for a story and check it. Try twice.
    If both attempts fail the check, use the plain fact sentences instead:
    a dull story is better than a wrong one.

    Returns (story_markdown, how_it_was_written).
    """
    fact_sentences = build_fact_sentences(vault, changes)
    prompt = build_prompt(fact_sentences)

    for attempt in (1, 2):
        story = ask_local_model(prompt, model)
        problems = find_story_problems(story, fact_sentences, vault)
        if not problems:
            return "## Story\n" + story, f"model, passed check (attempt {attempt})"
        print(f"Attempt {attempt}: story rejected -> {'; '.join(problems)}")

    fallback = " ".join(fact_sentences)
    note = "_(Written from the facts: the model's story did not pass the automatic check.)_"
    return "## Story\n" + fallback + "\n\n" + note, "facts only (model failed the check)"


def ask_local_model(prompt: str, model: str) -> str:
    """
    Send the prompt to Ollama's HTTP API and return the answer.
    Docs: https://github.com/ollama/ollama/blob/main/docs/api.md
    """
    request_body = {
        "model": model,
        "prompt": prompt,
        "stream": False,                    # one full answer, not word by word
        "options": {"temperature": 0.2},    # low = calmer, more factual
    }
    request = urllib.request.Request(
        url=OLLAMA_URL + "/api/generate",
        data=json.dumps(request_body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=MODEL_TIMEOUT_SECONDS) as response:
        answer = json.load(response).get("response", "")

    # Some models (e.g. qwen3) "think out loud" inside <think>...</think>. Drop it.
    answer = re.sub(r"<think>.*?</think>", "", answer, flags=re.DOTALL)
    return answer.strip()


# =============================================================================
# STEP 4 — WRITE THE CHAPTER
# =============================================================================

def bullet_links(slugs: list[str]) -> str:
    """Turn ["a", "b"] into indented Obsidian links: "\n  - [[a]]\n  - [[b]]"."""
    return "".join(f"\n  - [[{slug}]]" for slug in slugs[:MAX_ITEMS_IN_LIST])


def build_numbers_section(vault: Vault, changes: Changes, previous_week: str | None) -> str:
    """The factual part of the chapter. Always written, even without the model."""
    lines = [f"_Compared with: {previous_week or 'nothing (first chapter)'}_", "", "## This week"]

    lines.append(
        f"- Notes added: **{len(changes.new_notes)}** (total {len(vault.notes)})"
        + bullet_links(changes.new_notes)
    )

    if changes.note_status_changes:
        moved = "".join(
            f"\n  - [[{slug}]]: {old} → {new}"
            for slug, old, new in changes.note_status_changes
        )
        lines.append("- Notes that moved forward:" + moved)

    if vault.sources_this_week:
        lines.append(
            f"- Things processed: {len(vault.sources_this_week)}"
            + bullet_links([source.slug for source in vault.sources_this_week])
        )

    if changes.new_projects:
        lines.append("- New projects: " + ", ".join(f"[[{s}]]" for s in changes.new_projects))

    if changes.project_status_changes:
        lines.append(
            "- Project status: "
            + ", ".join(f"[[{s}]] {old} → {new}" for s, old, new in changes.project_status_changes)
        )

    if changes.is_quiet_week(vault):
        lines.append("- A quiet week. Nothing new, and that is fine.")

    # --- Topics table: total notes per topic, and how many were added this week ---
    total_per_topic: dict[str, int] = {}
    for note in vault.notes.values():
        total_per_topic[note.topic] = total_per_topic.get(note.topic, 0) + 1

    added_per_topic: dict[str, int] = {}
    for slug in changes.new_notes:
        topic = vault.notes[slug].topic
        added_per_topic[topic] = added_per_topic.get(topic, 0) + 1

    lines += ["", "## Topics", "| Topic | Notes | Added this week |", "|---|---|---|"]
    for topic, total in sorted(total_per_topic.items()):
        lines.append(f"| {topic} | {total} | {added_per_topic.get(topic, 0)} |")

    return "\n".join(lines)


def build_chapter(week_label: str, week_start: date, week_end: date, story: str, numbers: str) -> str:
    today = date.today()
    header = (
        "---\n"
        f'title: "Week {week_label}"\n'
        "type: direction\n"
        "sources: [output/]\n"
        "related: []\n"
        f"created: {today}\n"
        f"last-updated: {today}\n"
        "---\n\n"
        f"# Week {week_label} ({week_start} → {week_end})\n\n"
    )
    story_part = story + "\n\n" if story else ""
    return header + story_part + numbers + "\n"


def write_book_index(book_dir: Path) -> None:
    """book/BOOK.md lists every chapter, newest first."""
    chapters = sorted(book_dir.glob("*-W*.md"), reverse=True)
    lines = [
        "# Progress Book",
        "",
        "> Private. Written locally by `system/progress_local.py`. Claude does not read this folder.",
        "",
    ]
    lines += [f"- [[{chapter.stem}]]" for chapter in chapters]
    (book_dir / "BOOK.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# =============================================================================
# MAIN — puts the four steps together
# =============================================================================

def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Write this week's chapter of the progress book.")
    parser.add_argument("--week", help='ISO week, e.g. "2026-W48" (default: this week)')
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Ollama model (default: {DEFAULT_MODEL})")
    parser.add_argument("--root", type=Path, default=DEFAULT_VAULT, help="vault folder (default: parent of system/)")
    parser.add_argument("--no-story", action="store_true", help="skip the model, write numbers only")
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    week_label = args.week or current_week_label(date.today())
    week_start, week_end = week_start_and_end(week_label)

    book_dir = args.root / "book"
    snapshot_dir = book_dir / ".snapshots"
    snapshot_dir.mkdir(parents=True, exist_ok=True)

    # 1. READ
    vault = read_vault(args.root, week_start, week_end)

    # 2. COMPARE
    previous_snapshot, previous_week = load_previous_snapshot(snapshot_dir, week_label)
    changes = find_changes(vault, previous_snapshot, week_start, week_end)

    # 3. ASK THE MODEL (optional, and never fatal)
    story = ""
    story_source = "skipped (--no-story)"
    if not args.no_story:
        try:
            story, story_source = write_story(vault, changes, args.model)
        except Exception as error:
            # Ollama off, model missing, timeout... The chapter is still written.
            story = (
                "## Story\n"
                f"_Skipped: local model not reachable ({type(error).__name__}). "
                f"Is Ollama running? Model: {args.model}_"
            )
            story_source = "skipped (model not reachable)"

    # 4. WRITE
    numbers = build_numbers_section(vault, changes, previous_week)
    chapter = build_chapter(week_label, week_start, week_end, story, numbers)
    (book_dir / f"{week_label}.md").write_text(chapter, encoding="utf-8")

    snapshot_file = snapshot_dir / f"{week_label}.json"
    snapshot_file.write_text(json.dumps(make_snapshot(vault), indent=1), encoding="utf-8")

    write_book_index(book_dir)

    print(
        f"Chapter written: book/{week_label}.md | "
        f"story: {story_source} | model: {args.model}"
    )


if __name__ == "__main__":
    main()
