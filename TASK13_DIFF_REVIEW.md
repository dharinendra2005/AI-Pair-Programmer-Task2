# Task 13 Diff Review (`TASK13_CHANGES.patch`)

This document reviews the actual Git diff (`2 files changed, 203 insertions(+), 8 deletions(-)`) recorded in [`TASK13_CHANGES.patch`](./TASK13_CHANGES.patch) on branch `feature/task-13-agent-feature`.

---

## 1. Original Behaviour (`main`)

- `TaskTracker` only supported `list_tasks(only_pending=False)`—allowing either all tasks or pending-only tasks.
- Users could not search by keyword, filter by completed status, filter by estimated duration (`minutes`), or combine filters.
- `print_tasks(tasks)` always printed `"No tasks found."` on an empty list.
- The CLI menu had options `1`–`6` (`View all tasks`, `View summary`, `Exit`).

---

## 2. New Behaviour (`feature/task-13-agent-feature`)

- `TaskTracker` adds `search_and_filter_tasks(keyword="", status=None, min_minutes=None, max_minutes=None)` plus clean wrappers `search_tasks`, `filter_by_status`, and `filter_by_duration`.
- Users can search case-insensitively by keyword, filter by `"pending"`, `"completed"`, or `"all"`, filter by inclusive `min_minutes`/`max_minutes` bounds, or combine all criteria at once.
- `print_tasks(tasks, empty_message="No tasks found.")` keeps `"No tasks found."` as the default while allowing `"No matching tasks found."` for search/filter results.
- `run_demo()` showcases both a combined filter and a zero-match query, and `main()` adds option `5. Search and filter tasks` (`1`–`7`).

---

## 3. Files Changed in Implementation Patch

| File | Diff Summary |
| :--- | :--- |
| [`task_tracker.py`](./task_tracker.py) | `+121 / -9` lines (search/filter methods, `parse_optional_positive_int`, `print_tasks` parameter, demo & CLI option 5) |
| [`test_task_tracker.py`](./test_task_tracker.py) | `+85 / -2` lines (7 new test methods in `TestTaskSearchAndFilter` covering 17 total tests) |

---

## 4. Important Code Changes (Before vs. After)

### Change A: Unified Search & Filter Logic (`task_tracker.py`)
- **Before:** Only `list_tasks(only_pending: bool = False)` existed—no keyword, completed-only, or duration filters.
- **After:** Implemented one central `search_and_filter_tasks(...)` method with validation and single-pass filtering, plus thin wrappers (`search_tasks`, `filter_by_status`, `filter_by_duration`) delegating to it.
- **Why Necessary:** Avoids duplicating validation or loop logic across separate search, status, and duration methods while keeping the API easy for beginners to call.

### Change B: Explicit Boolean & Range Validation (`task_tracker.py`)
- **After:**
  ```python
  if isinstance(bound, bool) or not isinstance(bound, int):
      raise ValueError(f"{label} study minutes must be a whole number.")
  if bound <= 0:
      raise ValueError(f"{label} study minutes must be greater than zero.")
  ```
- **Why Necessary:** In Python, `isinstance(True, int)` is `True`. Explicitly rejecting `bool` and checking `min_minutes > max_minutes` prevents silent bugs on invalid filter inputs.

### Change C: Backward-Compatible `print_tasks` & CLI Helper (`task_tracker.py`)
- **Before:** `def print_tasks(tasks: list[dict]) -> None:`
- **After:** `def print_tasks(tasks: list[dict], empty_message: str = "No tasks found.") -> None:` plus `parse_optional_positive_int(raw_value, field_name)`.
- **Why Necessary:** Existing calls to `print_tasks(tracker.list_tasks())` remain 100% unchanged, while search/filter calls display `"No matching tasks found."`. `parse_optional_positive_int` keeps the CLI loop readable and safe when users press Enter or enter invalid numbers.

### Change D: Unit Tests (`test_task_tracker.py`)
- **After:** Preserved all 10 tests in `TestTaskTracker` unchanged and added `TestTaskSearchAndFilter` (`7` test methods covering keyword search, pending/completed/all, duration bounds, combined filters, blank/no-match results, invalid filter errors, and CLI integer parsing).

---

## 5. Issues Identified During Diff Review & Corrections Made

1. **Duplicate Filter Logic Avoided:** Checked that `search_tasks`, `filter_by_status`, and `filter_by_duration` do not duplicate loops—all three call `search_and_filter_tasks`.
2. **Menu Numbering Consistency Checked:** Updated `"Enter choice (1-6): "` and `"Invalid choice. Please enter a number from 1 to 6."` to `(1-7)` and `1 to 7` after adding option `5`.
3. **No Unrelated Edits:** Verified via `git diff` that `add_task`, `complete_task`, `delete_task`, `list_tasks`, and `get_summary` were not modified.

---

## 6. Final Review Conclusion

- **Regression check:** All 10 original tests pass unchanged (`17/17` total passing in `0.002s`).
- **Demo & CLI check:** Both `python task_tracker.py --demo` and interactive menu option `5` executed and verified.
- **Approval status:** Approved for inclusion on `feature/task-13-agent-feature` (awaiting human/maintainer PR review before merging to `main`).
