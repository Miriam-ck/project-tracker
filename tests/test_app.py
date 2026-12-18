import pytest

from main import main
from models.person import Person
from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import load_users, save_users


def test_task_complete_and_round_trip():
    task = Task("Write tests", assigned_to="Alex")
    task.complete()
    assert task.status == "complete"
    assert Task.from_dict(task.to_dict()).to_dict() == task.to_dict()


def test_project_contributors_and_find_task():
    project = Project("CLI Tool")
    project.add_task(Task("A", assigned_to="Alex"))
    project.add_task(Task("B"))
    assert project.contributors() == {"Alex"}
    assert project.find_task("a").title == "A"
    assert project.find_task("missing") is None


def test_person_validation():
    with pytest.raises(ValueError):
        Person("   ")
    with pytest.raises(ValueError):
        Person("Alex", "not-an-email")


def test_user_rejects_duplicate_project():
    user = User("Alex")
    user.add_project(Project("CLI Tool"))
    with pytest.raises(ValueError):
        user.add_project(Project("cli tool"))


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "data.json"
    user = User("Alex", "alex@mail.com")
    project = Project("CLI Tool")
    project.add_task(Task("A", assigned_to="Alex"))
    user.add_project(project)
    save_users([user], path)
    loaded = load_users(path)
    assert loaded[0].name == "Alex"
    assert loaded[0].projects[0].tasks[0].assigned_to == "Alex"


def test_load_missing_file_returns_empty(tmp_path):
    assert load_users(tmp_path / "nothing.json") == []


def test_load_damaged_file_raises(tmp_path):
    path = tmp_path / "data.json"
    path.write_text("{ not json")
    with pytest.raises(ValueError):
        load_users(path)


def test_cli_flow(tmp_path, capsys):
    data = tmp_path / "data.json"
    assert main(["add-user", "--name", "Alex"], data) == 0
    assert main(["add-project", "--user", "Alex", "--title", "CLI Tool"], data) == 0
    assert main(["add-task", "--project", "CLI Tool", "--title", "A"], data) == 0
    assert main(["complete-task", "--project", "CLI Tool", "--title", "A"], data) == 0
    assert load_users(data)[0].projects[0].tasks[0].status == "complete"


def test_cli_reports_errors(tmp_path, capsys):
    data = tmp_path / "data.json"
    assert main(["add-project", "--user", "Nobody", "--title", "X"], data) == 1
    assert "not found" in capsys.readouterr().out
