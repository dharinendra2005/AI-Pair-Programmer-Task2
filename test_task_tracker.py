"""Unit tests for task_tracker.py."""

import io
import unittest
from contextlib import redirect_stdout

from task_tracker import TaskTracker, parse_optional_positive_int, print_tasks


class TestTaskTracker(unittest.TestCase):
    """Verify core behavior and validation in TaskTracker."""

    def setUp(self) -> None:
        self.tracker = TaskTracker()

    def test_add_task_assigns_incremental_ids(self) -> None:
        first = self.tracker.add_task("Learn Git basics", 20)
        second = self.tracker.add_task("Review AI output", 15)

        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)
        self.assertFalse(first["completed"])

    def test_add_task_rejects_empty_title(self) -> None:
        with self.assertRaises(ValueError):
            self.tracker.add_task("   ", 20)

    def test_add_task_rejects_non_positive_minutes(self) -> None:
        with self.assertRaises(ValueError):
            self.tracker.add_task("Valid title", 0)

    def test_complete_task_updates_status(self) -> None:
        task = self.tracker.add_task("Run unit tests", 25)
        updated = self.tracker.complete_task(task["id"])

        self.assertTrue(updated["completed"])

    def test_complete_missing_task_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.tracker.complete_task(99)

    def test_list_tasks_can_filter_pending_only(self) -> None:
        t1 = self.tracker.add_task("Task 1", 10)
        self.tracker.add_task("Task 2", 15)
        self.tracker.complete_task(t1["id"])

        pending = self.tracker.list_tasks(only_pending=True)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["title"], "Task 2")

    def test_delete_task_removes_task(self) -> None:
        t1 = self.tracker.add_task("Task to keep", 15)
        t2 = self.tracker.add_task("Task to delete", 20)

        deleted = self.tracker.delete_task(t2["id"])
        self.assertEqual(deleted["id"], t2["id"])
        self.assertEqual(len(self.tracker.list_tasks()), 1)
        self.assertEqual(self.tracker.list_tasks()[0]["id"], t1["id"])

    def test_delete_missing_task_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.tracker.delete_task(404)

    def test_get_summary_counts_tasks_and_minutes(self) -> None:
        t1 = self.tracker.add_task("Task A", 30)
        self.tracker.add_task("Task B", 45)
        self.tracker.complete_task(t1["id"])

        summary = self.tracker.get_summary()
        self.assertEqual(
            summary,
            {
                "total_tasks": 2,
                "completed_tasks": 1,
                "pending_tasks": 1,
                "total_minutes": 75,
                "completed_minutes": 30,
                "completion_percentage": 50.0,
            },
        )

    def test_get_summary_handles_empty_tracker_without_division_error(self) -> None:
        summary = self.tracker.get_summary()
        self.assertEqual(summary["completion_percentage"], 0.0)


class TestTaskSearchAndFilter(unittest.TestCase):
    """Verify Search and Filter functionality, empty results, and validation."""

    def setUp(self) -> None:
        self.tracker = TaskTracker()
        t1 = self.tracker.add_task("Read AI pair programming basics", 25)
        self.tracker.add_task("Practice reviewing AI code", 45)
        t3 = self.tracker.add_task("Write Python unit tests", 20)
        self.tracker.add_task("Review Git diff carefully", 60)
        self.tracker.complete_task(t1["id"])
        self.tracker.complete_task(t3["id"])

    def test_search_tasks_by_keyword_is_case_insensitive(self) -> None:
        matches = self.tracker.search_tasks("  ai  ")
        self.assertEqual([t["id"] for t in matches], [1, 2])

    def test_filter_by_pending_and_completed_status(self) -> None:
        pending = self.tracker.filter_by_status("pending")
        completed = self.tracker.filter_by_status("COMPLETED")
        all_tasks = self.tracker.filter_by_status("all")

        self.assertEqual([t["id"] for t in pending], [2, 4])
        self.assertEqual([t["id"] for t in completed], [1, 3])
        self.assertEqual(len(all_tasks), 4)

    def test_filter_by_duration_bounds(self) -> None:
        at_least_45 = self.tracker.filter_by_duration(min_minutes=45)
        up_to_25 = self.tracker.filter_by_duration(max_minutes=25)
        in_range = self.tracker.filter_by_duration(min_minutes=25, max_minutes=45)

        self.assertEqual([t["id"] for t in at_least_45], [2, 4])
        self.assertEqual([t["id"] for t in up_to_25], [1, 3])
        self.assertEqual([t["id"] for t in in_range], [1, 2])

    def test_combined_keyword_status_and_duration_filter(self) -> None:
        matches = self.tracker.search_and_filter_tasks(
            keyword="review",
            status="pending",
            min_minutes=40,
            max_minutes=50,
        )
        self.assertEqual([t["id"] for t in matches], [2])

    def test_empty_inputs_and_no_matching_tasks_output(self) -> None:
        # Blank keyword and blank status return all tasks safely
        self.assertEqual(
            len(self.tracker.search_and_filter_tasks(keyword="   ", status="  ")),
            4,
        )

        no_match = self.tracker.search_tasks("Kubernetes")
        self.assertEqual(no_match, [])

        buf = io.StringIO()
        with redirect_stdout(buf):
            print_tasks(no_match, empty_message="No matching tasks found.")
        self.assertEqual(buf.getvalue().strip(), "No matching tasks found.")

    def test_invalid_filter_values_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            self.tracker.search_and_filter_tasks(keyword=123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            self.tracker.filter_by_status("archived")
        with self.assertRaises(ValueError):
            self.tracker.filter_by_duration(min_minutes=0)
        with self.assertRaises(ValueError):
            self.tracker.filter_by_duration(max_minutes=-10)
        with self.assertRaises(ValueError):
            self.tracker.filter_by_duration(min_minutes=True)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            self.tracker.filter_by_duration(min_minutes=50, max_minutes=20)

    def test_parse_optional_positive_int(self) -> None:
        self.assertIsNone(parse_optional_positive_int("   ", "Min"))
        self.assertEqual(parse_optional_positive_int(" 30 ", "Min"), 30)
        with self.assertRaises(ValueError):
            parse_optional_positive_int("abc", "Min")
        with self.assertRaises(ValueError):
            parse_optional_positive_int("0", "Min")


if __name__ == "__main__":
    unittest.main()
