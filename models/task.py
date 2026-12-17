class Task:
    """A single task within a project."""

    def __init__(self, title, status="pending", assigned_to=None):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    def complete(self):
        """Mark the task as complete."""
        self.status = "complete"

    def to_dict(self):
        """Return the task as a dictionary for saving to JSON."""
        return {
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild a task from a saved dictionary."""
        return cls(data["title"], data["status"], data["assigned_to"])

    def __str__(self):
        return f"{self.title} [{self.status}] - {self.assigned_to or 'unassigned'}"
