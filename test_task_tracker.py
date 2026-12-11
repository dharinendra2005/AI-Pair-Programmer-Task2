"""Unit tests for task_tracker.py."""

import unittest

from task_tracker import TaskTracker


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


if __name__ == "__main__":
    unittest.main()
