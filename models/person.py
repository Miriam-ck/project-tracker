class Person:
    """Base class for anyone with a name and an email."""

    def __init__(self, name, email=None):
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if value and "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value
