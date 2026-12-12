# Task 13 Implementation Plan — Search and Filter Feature (`AI-Pair-Programmer-Task2`)

## 1. Task Objective

Extend the existing **Python Task & Study Tracker** (`task_tracker.py`) with a complete, beginner-friendly **Search and Filter** feature using Google Antigravity in agentic mode—planning first, implementing cleanly without breaking existing functionality, reviewing every Git diff, verifying with unit tests, and documenting all steps.

---

## 2. Existing Application Overview

Inspected `task_tracker.py` (174 lines) and `test_task_tracker.py` (86 lines, 10 passing tests):
- `TaskTracker` stores tasks in `self.tasks` as dictionaries: `{"id": int, "title": str, "minutes": int, "completed": bool}`.
- Existing methods: `add_task(title, minutes=30)`, `complete_task(task_id)`, `delete_task(task_id)`, `list_tasks(only_pending=False)`, and `get_summary()`.
- Existing CLI functions: `print_tasks(tasks)`, `run_demo()`, and `main()` (interactive 6-option menu + `--demo` flag).
- Existing validation style: methods raise `ValueError` on invalid inputs, and `main()` catches `ValueError` cleanly.

---

## 3. Feature Requirements

The Search and Filter feature must support:
1. **Keyword search:** Case-insensitive substring search by task title/keyword.
2. **Pending status filter:** Return only tasks with `completed == False`.
3. **Completed status filter:** Return only tasks with `completed == True`.
4. **Duration filter:** Filter by estimated duration (`min_minutes`, `max_minutes`, or both).
5. **Combined filtering:** Combine keyword search, status filter, and duration bounds in a single query.
6. **Clear empty-result output:** Display `"No matching tasks found."` when no tasks match.
7. **Safe input validation:** Reject invalid keyword types, invalid status strings, non-integer/boolean/non-positive durations, and inverted ranges (`min_minutes > max_minutes`) with `ValueError`.
8. **Backward compatibility:** Preserve all existing `TaskTracker` methods, return shapes, `--demo`, and all 10 existing unit tests.

---

## 4. Files That Need Modification

| File | Planned Changes |
| :--- | :--- |
| `task_tracker.py` | Add search/filter validation & methods on `TaskTracker`, optional `empty_message` on `print_tasks`, demo filter showcase in `run_demo()`, and Search & Filter menu option in `main()`. |
| `test_task_tracker.py` | Add unit tests for keyword search, Pending/Completed filters, duration filtering, combined filters, no-match results, invalid inputs, and `print_tasks` output. |
| `README.md` | Document Task 13 overview, Search & Filter usage, updated CLI menu, sample output, test results, and learnings. |

*(Additional Task 13 artifacts: `TASK13_DIFF_REVIEW.md`, `TASK13_CHANGES.patch`, `TASK13_REVIEW_NOTES.md`.)*

---

## 5. New Functions & Methods Required

1. **`TaskTracker.search_and_filter_tasks(keyword="", status=None, min_minutes=None, max_minutes=None) -> list[dict]`**
   - Central validated search and filter engine combining keyword, status (`"pending"`, `"completed"`, `"all"`, or `None`), and duration bounds (`min_minutes`, `max_minutes`).
2. **`TaskTracker.search_tasks(keyword: str) -> list[dict]`**
   - Clean wrapper calling `search_and_filter_tasks(keyword=keyword)`.
3. **`TaskTracker.filter_by_status(status: str) -> list[dict]`**
   - Clean wrapper calling `search_and_filter_tasks(status=status)`.
4. **`TaskTracker.filter_by_duration(min_minutes=None, max_minutes=None) -> list[dict]`**
   - Clean wrapper calling `search_and_filter_tasks(min_minutes=min_minutes, max_minutes=max_minutes)`.
5. **`parse_optional_positive_int(raw_value: str, field_name: str) -> int | None`**
   - Helper for CLI input parsing so blank input returns `None` and non-numeric or `<= 0` input raises a clear `ValueError`.
6. **`print_tasks(tasks: list[dict], empty_message: str = "No tasks found.") -> None`**
   - Backward-compatible enhancement allowing `"No matching tasks found."` for empty search/filter results.

---

## 6. Implementation Approach

1. Implement a single unified `search_and_filter_tasks` method and thin convenience wrappers (`search_tasks`, `filter_by_status`, `filter_by_duration`) so filtering logic is never duplicated.
2. Validate `bool` before `int` (`isinstance(value, bool) or not isinstance(value, int)`) because `bool` subclasses `int` in Python.
3. Update `run_demo()` to showcase a combined search/filter call and a no-match call.
4. Add interactive option `5. Search and filter tasks` in `main()` (renumbering `View summary` to `6` and `Exit` to `7`) with safe `ValueError` handling.

---

## 7. Testing Strategy

- Keep all **10 baseline tests** passing unchanged.
- Add unit tests in `test_task_tracker.py` covering:
  - Case-insensitive keyword search (`"git"` matches `"Learn Git basics"`).
  - Pending-only and Completed-only filtering.
  - Duration filtering (`min_minutes` only, `max_minutes` only, and inclusive `[min, max]` range).
  - Combined keyword + status + duration filtering.
  - Empty keyword / whitespace handling and no-matching-tasks behavior (`[]` + `"No matching tasks found."` printed output).
  - Invalid inputs: invalid status (`"archived"`), non-string keyword (`123`), `<= 0` duration (`0`, `-5`), boolean duration (`True`), `min_minutes > max_minutes`, and `parse_optional_positive_int` bad inputs.

---

## 8. Potential Risks & Mitigations

| Risk | Mitigation |
| :--- | :--- |
| Breaking existing `print_tasks(tasks)` callers | Keep `empty_message: str = "No tasks found."` as an optional default parameter. |
| Python `isinstance(True, int)` returning `True` | Explicitly reject `isinstance(val, bool)` when validating `min_minutes` and `max_minutes`. |
| Breaking existing `TaskTracker` methods | Leave `add_task`, `complete_task`, `delete_task`, `list_tasks`, and `get_summary` untouched. |

---

## 9. Expected Results

- `python -m unittest test_task_tracker.py -v` passes all existing 10 tests plus all new Search and Filter tests.
- `python task_tracker.py --demo` completes cleanly and displays both existing demo output and Search & Filter demonstration output.
- Zero external dependencies introduced (standard library only).
