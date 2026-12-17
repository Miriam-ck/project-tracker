import json
from pathlib import Path

from models.user import User

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"


def load_users(path=DATA_FILE):
    """Load users from JSON. A missing file means there are no users yet."""
    try:
        with open(path) as file:
            return [User.from_dict(item) for item in json.load(file)]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError) as error:
        raise ValueError(f"Data file {path} is damaged: {error}")


def save_users(users, path=DATA_FILE):
    """Save all users to the JSON file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as file:
        json.dump([u.to_dict() for u in users], file, indent=2)
