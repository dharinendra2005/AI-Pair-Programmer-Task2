"""Simple Task & Study Tracker CLI for AI Pair Programmer Task 2."""

import argparse


class TaskTracker:
    """Manage a list of study tasks and track completion progress."""

    def __init__(self) -> None:
        self.tasks: list[dict] = []
        self._next_id: int = 1

    def add_task(self, title: str, minutes: int = 30) -> dict:
        """Add a new task after validating the title and study duration."""
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("Task title cannot be empty.")
        if minutes <= 0:
            raise ValueError("Study minutes must be greater than zero.")

        task = {
            "id": self._next_id,
            "title": cleaned_title,
            "minutes": minutes,
            "completed": False,
        }
        self.tasks.append(task)
        self._next_id += 1
        return task

    def complete_task(self, task_id: int) -> dict:
        """Mark the task with the given ID as completed."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                return task
        raise ValueError(f"Task with ID {task_id} was not found.")

    def delete_task(self, task_id: int) -> dict:
        """Remove a task by ID and return the deleted task."""
        for index, task in enumerate(self.tasks):
            if task["id"] == task_id:
                return self.tasks.pop(index)
        raise ValueError(f"Task with ID {task_id} was not found.")

    def list_tasks(self, only_pending: bool = False) -> list[dict]:
        """Return all tasks, or only incomplete tasks when only_pending is True."""
        if only_pending:
            return [task for task in self.tasks if not task["completed"]]
        return list(self.tasks)

    def get_summary(self) -> dict:
        """Calculate overall task counts and study minutes."""
        total_tasks = len(self.tasks)
        completed_tasks = sum(1 for task in self.tasks if task["completed"])
        pending_tasks = total_tasks - completed_tasks
        total_minutes = sum(task["minutes"] for task in self.tasks)
        completed_minutes = sum(
            task["minutes"] for task in self.tasks if task["completed"]
        )
        completion_percentage = (
            round((completed_tasks / total_tasks) * 100, 1)
            if total_tasks > 0
            else 0.0
        )

        return {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "total_minutes": total_minutes,
            "completed_minutes": completed_minutes,
            "completion_percentage": completion_percentage,
        }

    def search_and_filter_tasks(
        self,
        keyword: str = "",
        status: str | None = None,
        min_minutes: int | None = None,
        max_minutes: int | None = None,
    ) -> list[dict]:
        """Search tasks by keyword and filter by status and duration bounds."""
        if not isinstance(keyword, str):
            raise ValueError("Search keyword must be a text string.")
        cleaned_keyword = keyword.strip().lower()

        normalized_status: str | None = None
        if status is not None:
            if not isinstance(status, str):
                raise ValueError("Status filter must be 'pending', 'completed', or 'all'.")
            candidate = status.strip().lower()
            if candidate in ("", "all"):
                normalized_status = None
            elif candidate in ("pending", "completed"):
                normalized_status = candidate
            else:
                raise ValueError("Status filter must be 'pending', 'completed', or 'all'.")

        for label, bound in (("Minimum", min_minutes), ("Maximum", max_minutes)):
            if bound is not None:
                if isinstance(bound, bool) or not isinstance(bound, int):
                    raise ValueError(f"{label} study minutes must be a whole number.")
                if bound <= 0:
                    raise ValueError(f"{label} study minutes must be greater than zero.")

        if (
            min_minutes is not None
            and max_minutes is not None
            and min_minutes > max_minutes
        ):
            raise ValueError("Minimum study minutes cannot exceed maximum study minutes.")

        results: list[dict] = []
        for task in self.tasks:
            if cleaned_keyword and cleaned_keyword not in task["title"].lower():
                continue
            if normalized_status == "pending" and task["completed"]:
                continue
            if normalized_status == "completed" and not task["completed"]:
                continue
            if min_minutes is not None and task["minutes"] < min_minutes:
                continue
            if max_minutes is not None and task["minutes"] > max_minutes:
                continue
            results.append(task)
        return results

    def search_tasks(self, keyword: str) -> list[dict]:
        """Search tasks whose titles contain the given keyword (case-insensitive)."""
        return self.search_and_filter_tasks(keyword=keyword)

    def filter_by_status(self, status: str) -> list[dict]:
        """Filter tasks by status ('pending', 'completed', or 'all')."""
        return self.search_and_filter_tasks(status=status)

    def filter_by_duration(
        self,
        min_minutes: int | None = None,
        max_minutes: int | None = None,
    ) -> list[dict]:
        """Filter tasks within inclusive minimum and/or maximum duration bounds."""
        return self.search_and_filter_tasks(
            min_minutes=min_minutes,
            max_minutes=max_minutes,
        )


def parse_optional_positive_int(raw_value: str, field_name: str) -> int | None:
    """Parse an optional positive integer CLI input; blank input returns None."""
    cleaned = raw_value.strip()
    if not cleaned:
        return None
    try:
        value = int(cleaned)
    except ValueError as exc:
        raise ValueError(f"{field_name} must be a whole number.") from exc
    if value <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")
    return value


def print_tasks(tasks: list[dict], empty_message: str = "No tasks found.") -> None:
    """Display tasks in a readable list format."""
    if not tasks:
        print(empty_message)
        return

    for task in tasks:
        status = "Done" if task["completed"] else "Pending"
        print(f"[{task['id']}] {task['title']} ({task['minutes']} min) - {status}")


def run_demo() -> None:
    """Run a non-interactive sample workflow to demonstrate the tracker."""
    tracker = TaskTracker()
    tracker.add_task("Read AI pair programming basics", 25)
    tracker.add_task("Practice reviewing AI code suggestions", 30)
    tracker.add_task("Write unit tests", 20)
    tracker.complete_task(1)

    print("=== Task & Study Tracker Demo ===")
    print_tasks(tracker.list_tasks())
    summary = tracker.get_summary()
    print(
        f"\nSummary: {summary['completed_tasks']}/{summary['total_tasks']} tasks done "
        f"({summary['completion_percentage']}%), "
        f"{summary['completed_minutes']}/{summary['total_minutes']} minutes completed."
    )

    print("\n--- Search & Filter Demo (keyword='AI', status='pending') ---")
    filtered = tracker.search_and_filter_tasks(keyword="AI", status="pending")
    print_tasks(filtered, empty_message="No matching tasks found.")

    print("\n--- Search & Filter Demo (keyword='Docker') ---")
    no_match = tracker.search_tasks("Docker")
    print_tasks(no_match, empty_message="No matching tasks found.")


def main() -> None:
    """Run either the demo or the interactive command-line menu."""
    parser = argparse.ArgumentParser(description="Beginner Task & Study Tracker")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a quick sample demonstration and exit.",
    )
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    tracker = TaskTracker()
    print("Welcome to the Task & Study Tracker!")

    while True:
        print("\nChoose an option:")
        print("1. Add a task")
        print("2. Mark a task complete")
        print("3. Delete a task")
        print("4. View all tasks")
        print("5. Search and filter tasks")
        print("6. View summary")
        print("7. Exit")

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            title = input("Task title: ")
            minutes_raw = input("Estimated minutes (default 30): ").strip()
            try:
                minutes = int(minutes_raw) if minutes_raw else 30
                task = tracker.add_task(title, minutes)
                print(f"Added task #{task['id']}: {task['title']}")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "2":
            task_id_raw = input("Enter task ID to complete: ").strip()
            try:
                task = tracker.complete_task(int(task_id_raw))
                print(f"Completed task #{task['id']}: {task['title']}")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "3":
            task_id_raw = input("Enter task ID to delete: ").strip()
            try:
                task = tracker.delete_task(int(task_id_raw))
                print(f"Deleted task #{task['id']}: {task['title']}")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "4":
            print_tasks(tracker.list_tasks())
        elif choice == "5":
            keyword = input("Keyword (leave blank for any): ")
            status_raw = input("Status (pending / completed / all, blank for any): ")
            min_raw = input("Minimum minutes (leave blank for none): ")
            max_raw = input("Maximum minutes (leave blank for none): ")
            try:
                min_minutes = parse_optional_positive_int(min_raw, "Minimum study minutes")
                max_minutes = parse_optional_positive_int(max_raw, "Maximum study minutes")
                matches = tracker.search_and_filter_tasks(
                    keyword=keyword,
                    status=status_raw,
                    min_minutes=min_minutes,
                    max_minutes=max_minutes,
                )
                print_tasks(matches, empty_message="No matching tasks found.")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "6":
            summary = tracker.get_summary()
            print(
                f"Completed {summary['completed_tasks']} of {summary['total_tasks']} tasks "
                f"({summary['completion_percentage']}%, "
                f"{summary['completed_minutes']}/{summary['total_minutes']} min)."
            )
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
