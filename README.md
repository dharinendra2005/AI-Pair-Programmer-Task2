# AI-Pair-Programmer-Task2

A beginner-friendly Python **Task & Study Tracker** built with **Google Antigravity** to demonstrate how an AI pair programmer assists with writing, explaining, reviewing, debugging, and testing code safely.

---

## Project Description

**Task & Study Tracker** (`task_tracker.py`) is a lightweight command-line application that helps learners add study tasks with estimated durations, mark tasks as completed, delete tasks, filter pending tasks, and view a progress summary including completion percentage.

This project was created for **Task 2 – Set Up an AI Pair Programmer** in an AI-Assisted Development Internship, with full documentation of AI-assisted workflows and human review practices.

---

## Objective

- Set up and use **Google Antigravity** as an AI pair programmer on a working coding project.
- Practice generating code, explaining existing logic, identifying and fixing bugs, and writing automated tests with AI assistance.
- Learn how to carefully review, accept, or reject AI code suggestions instead of blindly copying code.
- Follow privacy and security best practices and prepare a clean repository for GitHub.

---

## Tools and Technologies Used

- **AI Pair Programmer:** Google Antigravity
- **Programming Language:** Python (standard library only — tested with Python 3.14)
- **Testing Framework:** Python built-in `unittest`
- **Version Control:** Git (prepared for GitHub)

---

## Installation Steps

No third-party Python packages are required. You only need Python 3 installed.

1. **Clone or download the project folder** (or open the local folder `AI-Pair-Programmer-Task2`):
   ```bash
   git clone https://github.com/dharinendra2005/AI-Pair-Programmer-Task2.git
   cd AI-Pair-Programmer-Task2
   ```
2. **Verify Python is installed:**
   ```bash
   python --version
   ```

---

## How to Run the Project

### 1. Run the Quick Demo Mode
Runs a pre-loaded sample workflow and prints the task list and completion summary:
```bash
python task_tracker.py --demo
```

### 2. Run the Interactive CLI
Starts the interactive menu where you can add, complete, delete, and view tasks:
```bash
python task_tracker.py
```

### 3. Run the Automated Unit Tests
Verifies all 17 unit tests (10 core + 7 search/filter tests) in `test_task_tracker.py`:
```bash
python -m unittest test_task_tracker.py -v
```

---

## Task 13 – Search & Filter Feature (Agentic Development)

Implemented on branch `feature/task-13-agent-feature` using **Google Antigravity** with a plan-first, diff-reviewed workflow.

### Feature Description
Users can now search and filter study tasks without modifying existing task management operations:
- **Keyword Search (`search_tasks(keyword)`):** Case-insensitive substring search across task titles.
- **Status Filter (`filter_by_status(status)`):** Filter by `"pending"`, `"completed"`, or `"all"`.
- **Duration Filter (`filter_by_duration(min_minutes, max_minutes)`):** Filter tasks by inclusive minimum and/or maximum estimated study minutes.
- **Combined Search & Filter (`search_and_filter_tasks(...)`):** Combine keyword, status, and duration bounds in a single query.
- **Interactive CLI Option 5 (`Search and filter tasks`):** Prompts for optional keyword, status, and duration bounds, prints `"No matching tasks found."` when empty, and handles invalid inputs safely via `ValueError`.

### How Search & Filters Work
```python
tracker.search_and_filter_tasks(
    keyword="AI",
    status="pending",
    min_minutes=20,
    max_minutes=45,
)
```
All filters are validated first (`bool` values, non-positive durations, invalid status strings, and `min_minutes > max_minutes` raise `ValueError`) before scanning `tracker.tasks`.

### Sample Output (`python task_tracker.py --demo`)
```text
=== Task & Study Tracker Demo ===
[1] Read AI pair programming basics (25 min) - Done
[2] Practice reviewing AI code suggestions (30 min) - Pending
[3] Write unit tests (20 min) - Pending

Summary: 1/3 tasks done (33.3%), 25/75 minutes completed.

--- Search & Filter Demo (keyword='AI', status='pending') ---
[2] Practice reviewing AI code suggestions (30 min) - Pending

--- Search & Filter Demo (keyword='Docker') ---
No matching tasks found.
```

### Task 13 Artifacts
- [`TASK13_IMPLEMENTATION_PLAN.md`](./TASK13_IMPLEMENTATION_PLAN.md) — Development plan written before implementation.
- [`TASK13_CHANGES.patch`](./TASK13_CHANGES.patch) — Actual Git diff patch of `task_tracker.py` and `test_task_tracker.py`.
- [`TASK13_DIFF_REVIEW.md`](./TASK13_DIFF_REVIEW.md) — Diff review, before/after explanations, and regression check.
- [`TASK13_REVIEW_NOTES.md`](./TASK13_REVIEW_NOTES.md) — Honest reflection on agentic workflow and human review.

### What I Learned (Task 13)
1. **Plan before coding:** Writing an implementation plan first keeps agentic edits focused and prevents unrelated changes.
2. **Diff review catches subtle edge cases:** Inspecting the patch ensures backward compatibility (`print_tasks` default parameter) and strict input validation (`bool` vs `int`).
3. **Tests confirm zero regressions:** Running all 17 `unittest` cases proves existing functionality still works identically.

---

## AI Assistant Features Demonstrated

Detailed examples and an **AI vs. Human Responsibility Log** are recorded in [AI_DEMO_LOG.md](AI_DEMO_LOG.md). The key workflows demonstrated include:

1. **Code Generation:** Generated the initial `TaskTracker` class, CLI menu, unit tests, and later added `delete_task(task_id)` and `completion_percentage`.
2. **Code Explanation:** Explained `list_tasks()` and `get_summary()` in plain beginner-friendly language.
3. **Error Identification & Fixing:** Identified a potential `ZeroDivisionError` when computing `completion_percentage` on an empty task list (`total_tasks == 0`), added a safe `0.0` fallback, and verified it with a dedicated unit test.
4. **AI vs. Human Attribution:** Clearly separated what AI generated or executed from what the human developer decided, reviewed, and approved.

---

## Example Prompts Used

- *"Create a simple beginner-friendly Python Task & Study Tracker project with unit tests."*
- *"Add a `delete_task(task_id)` method to `TaskTracker` that removes a task by ID or raises a `ValueError` if it is not found. Also add `completion_percentage` to `get_summary()` and update the unit tests."*
- *"Explain how `list_tasks` and `get_summary` work in `task_tracker.py` in simple terms for a beginner."*
- *"Check for edge-case errors such as dividing by zero when there are no tasks yet."*

---

## AI Suggestion Review Process

Before accepting any AI-generated code into the project, the following review checklist was used:

1. **Understand Every Line:** Read the proposed changes and verify how each function works.
2. **Check Edge Cases & Error Handling:** Rejected silent `None` returns for missing IDs and unguarded division (`completed_tasks / total_tasks`); accepted explicit `ValueError` exceptions and a `total_tasks > 0` check.
3. **Check Security & Cleanliness:** Confirm no credentials, secrets, or unsafe commands are introduced.
4. **Run Tests After Changes:** Executed `python task_tracker.py --demo` and `python -m unittest test_task_tracker.py -v` (10/10 passing) before keeping any edit.
5. **Accept or Reject Deliberately:** Only accept changes that are clean, readable, and verified.

---

## Privacy and Security Considerations

### Safe AI Usage Rules
- **Never share sensitive data with AI:** Do not type, paste, or commit passwords, API keys, access tokens, OTPs (one-time passwords), personal identification numbers, or confidential company/client data into AI prompts or source files.
- **Inspect project files before committing:** Always review every file and configure `.gitignore` so secrets, `.env` files, and local cache directories are never uploaded to GitHub.
- **Keep human approval in the loop:** Review AI-proposed code and commands before accepting or running them.

### Verified Google Antigravity Settings (Local Environment)
Inspected from the installed extension (`google-antigravity v1.14.0`) and VS Code user settings (`AppData\Roaming\Code\User\settings.json`), where no custom `antigravity.*` overrides were set (so extension defaults apply):

| Setting | Verified Default | Plain-Language Meaning |
| --- | --- | --- |
| `antigravity.enableTelemetry` | `true` | Controls extension telemetry. Review or toggle this in Settings (`Ctrl+,`) based on your privacy preference. |
| `antigravity.autoAcceptOnChat` | `true` | Automatically accepts pending background edits when starting a new chat turn. Set to `false` if you want all edits to stay open until manually accepted or rejected. |
| `antigravity.enableInlineDiff` | `true` | Displays inline diff highlights and CodeLenses so you can review edits directly in your editor (`false` uses side-by-side diff tabs). |
| `antigravity.autoOpenFiles` | `false` | Keeps files from opening automatically in the editor when the agent proposes edits. |
| `antigravity.enableComments` | `true` | Enables adding review comments for the agent in editors and Git diff views. |
| `antigravity.caCertificates` | `""` (empty) | Optional path to a custom PEM CA certificate file for corporate TLS environments. |
| `antigravity.channel` | `"production"` | Uses the standard production release channel for the extension. |

*(Additional observed local editor setting: `"files.autoSave": "afterDelay"` is enabled in VS Code User Settings.)*

---

## Screenshots

*(Add screenshots of your terminal demo run, unit test output, Google Antigravity workspace, and privacy settings here before your final internship submission.)*

- `Screenshot 1:` Running `python task_tracker.py --demo`
- `Screenshot 2:` Running `python -m unittest test_task_tracker.py -v` (10 tests passing)
- `Screenshot 3:` Google Antigravity editor & AI suggestion review
- `Screenshot 4:` Google Antigravity privacy / environment settings

---

## Conclusion

This project shows how a beginner developer can pair with **Google Antigravity** to design, build, explain, debug, and test a working Python application while staying in control through careful code review, automated testing, and responsible privacy practices.
