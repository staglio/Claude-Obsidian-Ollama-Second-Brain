# system/

Rules, templates and tools of the second brain.

| File | What it is |
|---|---|
| [`SECURITY.md`](SECURITY.md) | Security rules. They win over everything. |
| [`templates/`](templates/) | Templates for notes and projects. |
| [`progress_local.py`](progress_local.py) | Weekly progress book written by a local model. |

---

## `progress_local.py` — weekly progress book

One short chapter per week about **what changed** in the vault. Tracking only: no tasks, no advice.
The narrative is written by a **local model** through [Ollama](https://ollama.com). Nothing leaves the PC.

### Pipeline

| Step | Function(s) | What happens |
|---|---|---|
| 1. Read | `read_vault`, `read_frontmatter` | Reads the YAML header of every note, project and source page. Read-only. |
| 2. Compare | `load_previous_snapshot`, `find_changes` | Compares with the last weekly snapshot: new notes, status changes (`new → reviewed → mastered`), new projects, project status changes. First run: uses the `created` date. |
| 3. Ask | `build_fact_sentences`, `build_prompt`, `ask_local_model` | Turns the changes into short fact sentences and sends **only those** to Ollama's `/api/generate`, asking for a 60–120 word story. No invention, no advice. Temperature 0.2. |
| 3b. Check | `find_story_problems`, `write_story` | Every number in the story must be in the facts; a project can be named only if the facts name it. Fails → retry once → fall back to the plain fact sentences. |
| 4. Write | `build_numbers_section`, `build_chapter`, `write_book_index` | Writes the chapter, saves a new snapshot, updates the book index. |

If Ollama is not running, step 3 is skipped and the chapter still contains all the numbers.

### Output

| Path | Content |
|---|---|
| `book/YYYY-Www.md` | The weekly chapter. |
| `book/BOOK.md` | Index of all chapters, newest first. |
| `book/.snapshots/YYYY-Www.json` | Status of every note and project, used for next week's comparison. |

### Usage

```bash
python system/progress_local.py                    # current ISO week
python system/progress_local.py --week 2026-W48    # a specific week
python system/progress_local.py --no-story         # numbers only, no model
python system/progress_local.py --model llama3.1:8b
python system/progress_local.py --root PATH        # vault folder (default: parent of system/)
```

| Setting | Default | Change it with |
|---|---|---|
| Model | `qwen3:8b` | `--model` or env `BRAIN_MODEL` |
| Ollama address | `http://localhost:11434` | env `OLLAMA_URL` |
| Vault folder | parent of `system/` | `--root` |

### Requirements

- Python 3.9+ — standard library only, nothing to install.
- Ollama running with a model pulled: `ollama pull qwen3:8b`. Not needed with `--no-story`.

### Privacy

- The only network call goes to Ollama on `localhost`.
- `book/` is private: Claude Code is blocked from it by `SECURITY.md` rule 11 **and** by deny rules in
  `.claude/settings.json`.
- In this repository `book/` is committed so the output can be read. For personal use, add `/book/` to
  `.gitignore`.
- Running it again for the same week overwrites that week's chapter and snapshot.
