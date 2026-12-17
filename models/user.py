from models.person import Person
from models.project import Project


class User(Person):
    """A user who owns many projects."""

    _next_id = 1  # class attribute shared by all users

    def __init__(self, name, email=None, user_id=None):
        super().__init__(name, email)
        self.id = user_id if user_id is not None else User._next_id
        User._next_id = max(User._next_id, self.id + 1)
        self.projects = []

    def add_project(self, project):
        """Add a project, rejecting duplicate titles."""
        if any(p.title.lower() == project.title.lower() for p in self.projects):
            raise ValueError(f"Project '{project.title}' already exists.")
        self.projects.append(project)

    def to_dict(self):
        """Return the user as a dictionary for saving to JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild a user and their projects from a saved dictionary."""
        user = cls(data["name"], data["email"], data["id"])
        for item in data["projects"]:
            user.add_project(Project.from_dict(item))
        return user

    def __str__(self):
        return f"[{self.id}] {self.name} ({self.email or 'no email'})"
