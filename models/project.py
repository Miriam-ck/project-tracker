from models.task import Task


class Project:
    """A project that holds many tasks."""

    def __init__(self, title, description="", due_date=None):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        """Add a task to the project."""
        self.tasks.append(task)

    def find_task(self, title):
        """Return the task with this title, or None."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None

    def contributors(self):
        """Return the names of everyone assigned to a task."""
        return {t.assigned_to for t in self.tasks if t.assigned_to}

    def to_dict(self):
        """Return the project as a dictionary for saving to JSON."""
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild a project and its tasks from a saved dictionary."""
        project = cls(data["title"], data["description"], data["due_date"])
        for item in data["tasks"]:
            project.add_task(Task.from_dict(item))
        return project

    def __str__(self):
        due = self.due_date or "no date"
        return f"{self.title} (due {due}) - {len(self.tasks)} tasks"
