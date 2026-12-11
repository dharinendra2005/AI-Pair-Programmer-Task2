# AI Pair Programmer Demonstration Log

This document records the four practical AI pair programming workflows demonstrated in **Task 2** using Google Antigravity on the `TaskTracker` project (`task_tracker.py` and `test_task_tracker.py`).

---

## 1. Demonstrating Code Generation

**Goal:** Add a `delete_task` feature and a `completion_percentage` summary metric.

**Example Prompt:**
> "Add a `delete_task(task_id)` method to `TaskTracker` that removes a task by ID or raises a `ValueError` if it is not found. Also add `completion_percentage` to `get_summary()` and update the unit tests."

**What AI Generated:**
- Added `TaskTracker.delete_task(self, task_id: int) -> dict` in `task_tracker.py`.
- Added `completion_percentage` to `TaskTracker.get_summary()` in `task_tracker.py`.
- Updated the interactive menu in `main()` and `run_demo()`.
- Added unit tests `test_delete_task_removes_task`, `test_delete_missing_task_raises_error`, and `test_get_summary_handles_empty_tracker_without_division_error` in `test_task_tracker.py`.

---

## 2. Demonstrating Code Explanation

**Goal:** Understand how existing helper methods work in plain, beginner-friendly language.

**Example Prompt:**
> "Explain how `list_tasks` and `get_summary` work in `task_tracker.py` in simple terms for a beginner."

**Plain-Language Explanation:**
- `list_tasks(only_pending=False)`:
  - If `only_pending` is `True`, it builds a new list containing only tasks where `task["completed"]` is `False`.
  - Otherwise, `list(self.tasks)` returns a copy of all tasks so callers do not accidentally modify the internal list directly.
- `get_summary()`:
  - Counts total tasks with `len(self.tasks)`.
  - Uses `sum(1 for task in self.tasks if task["completed"])` to count finished tasks.
  - Subtracts completed tasks from total tasks to get `pending_tasks`.
  - Sums `"minutes"` across all tasks and across completed tasks, then calculates `completion_percentage` safely.

---

## 3. Demonstrating Error Identification & Fixing

**Scenario:** A naive completion percentage formula looks like this:

```python
# Unsafe version (would crash when total_tasks is 0):
completion_percentage = round((completed_tasks / total_tasks) * 100, 1)
```

**Bug Identified:**
- When a user opens the app and checks the summary before adding any tasks, `total_tasks` is `0`. Dividing by `0` causes a `ZeroDivisionError` crash.

**Fix Applied & Verified:**
```python
completion_percentage = (
    round((completed_tasks / total_tasks) * 100, 1)
    if total_tasks > 0
    else 0.0
)
```
- Verified with `test_get_summary_handles_empty_tracker_without_division_error` in `test_task_tracker.py` (all 10 tests pass).

---

## 4. Reviewing, Accepting, and Rejecting AI Suggestions

### Example Code Review Before Accepting
When reviewing AI-generated code for `delete_task` and `completion_percentage`:
- **Rejected approach:** Returning `None` silently when `task_id` is missing, or dividing by `total_tasks` without checking `total_tasks > 0`. Silent `None` returns hide mistakes, and unguarded division crashes on an empty list.
- **Accepted approach:** Raising a clear `ValueError(f"Task with ID {task_id} was not found.")` (matching `complete_task`) and returning `0.0` when `total_tasks == 0`.

### How to Review, Accept, or Reject AI Suggestions in Google Antigravity
1. **Read the diff carefully:** Check every added or modified line to make sure you understand what it does.
2. **Check edge cases and errors:** Ask what happens with empty inputs, zero values, or invalid IDs.
3. **Check for security issues:** Ensure no passwords, tokens, or unsafe commands were added.
4. **Test before keeping:** Run the program (`python task_tracker.py --demo`) and unit tests (`python -m unittest test_task_tracker.py -v`).
5. **Accept or Reject:**
   - **Accept** only the changes that pass review and tests.
   - **Reject or request edits** if code is hard to read, misses edge cases, or introduces unwanted behavior.

---

## 5. AI vs. Human Responsibility Log

| Step / Action | Performed By | Notes |
| --- | --- | --- |
| Decided project goals and approved each stage | **Human (Intern)** | Reviewed plans and granted permission before changes |
| Proposed project structure and generated `task_tracker.py` & `test_task_tracker.py` | **AI (Google Antigravity)** | Generated clean starter code and unit tests |
| Generated `delete_task` and `completion_percentage` updates | **AI (Google Antigravity)** | Added feature and edge-case protection |
| Reviewed code diffs, edge cases, and accepted safe implementation | **Human (Intern) + AI** | Verified `ZeroDivisionError` guard and consistent `ValueError` handling |
| Executed `task_tracker.py --demo` and `unittest` suite | **AI (with Human supervision)** | Confirmed all 10 unit tests pass |
| Inspecting Antigravity settings, approving GitHub login, final internship submission | **Human (Intern)** | Human remains in control of credentials and final submission |
