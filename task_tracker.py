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


def print_tasks(tasks: list[dict]) -> None:
    """Display tasks in a readable list format."""
    if not tasks:
        print("No tasks found.")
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
        print("5. View summary")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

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
            summary = tracker.get_summary()
            print(
                f"Completed {summary['completed_tasks']} of {summary['total_tasks']} tasks "
                f"({summary['completion_percentage']}%, "
                f"{summary['completed_minutes']}/{summary['total_minutes']} min)."
            )
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
