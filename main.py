"""Command-line entry point for the project tracker."""
import argparse
from datetime import date

from rich.console import Console
from rich.markup import escape
from rich.table import Table

from models.project import Project
from models.task import Task
from models.user import User
from utils.storage import DATA_FILE, load_users, save_users


def find_user(users, name):
    """Return the user with this name, or raise an error."""
    for user in users:
        if user.name.lower() == name.lower():
            return user
    raise ValueError(f"User '{name}' not found.")


def find_project(users, title):
    """Return the project with this title, or raise an error."""
    for user in users:
        for project in user.projects:
            if project.title.lower() == title.lower():
                return project
    raise ValueError(f"Project '{title}' not found.")


def find_task(project, title):
    """Return the task with this title, or raise an error."""
    task = project.find_task(title)
    if task is None:
        raise ValueError(f"Task '{title}' not found.")
    return task


def show_table(headings, rows):
    """Print rows as a table."""
    table = Table(*headings)
    for row in rows:
        table.add_row(*[escape(str(value or "-")) for value in row])
    Console().print(table)


def add_user(users, args):
    if any(u.name.lower() == args.name.strip().lower() for u in users):
        raise ValueError(f"User '{args.name}' already exists.")
    users.append(User(args.name, args.email))
    print(f"Added user {args.name}.")


def list_users(users, args):
    show_table(["ID", "Name", "Email"], [(u.id, u.name, u.email) for u in users])


def add_project(users, args):
    user = find_user(users, args.user)
    if any(p.title.lower() == args.title.lower() for u in users for p in u.projects):
        raise ValueError(f"Project '{args.title}' already exists.")
    if args.due:
        date.fromisoformat(args.due)  # rejects badly formatted dates
    user.add_project(Project(args.title, args.description, args.due))
    print(f"Added project {args.title} for {user.name}.")


def list_projects(users, args):
    if args.user:
        users = [find_user(users, args.user)]
    rows = [
        (p.title, u.name, p.due_date, len(p.tasks), ", ".join(sorted(p.contributors())))
        for u in users
        for p in u.projects
        if args.search.lower() in p.title.lower()
    ]
    show_table(["Project", "Owner", "Due", "Tasks", "Contributors"], rows)


def add_task(users, args):
    project = find_project(users, args.project)
    if project.find_task(args.title):
        raise ValueError(f"Task '{args.title}' already exists.")
    assignee = find_user(users, args.assign).name if args.assign else None
    project.add_task(Task(args.title, assigned_to=assignee))
    print(f"Added task {args.title}.")


def list_tasks(users, args):
    project = find_project(users, args.project)
    rows = [(t.title, t.status, t.assigned_to) for t in project.tasks]
    show_table(["Task", "Status", "Assigned to"], rows)


def complete_task(users, args):
    find_task(find_project(users, args.project), args.title).complete()
    print(f"Completed task {args.title}.")


def assign_task(users, args):
    task = find_task(find_project(users, args.project), args.title)
    task.assigned_to = find_user(users, args.user).name
    print(f"Assigned {task.title} to {task.assigned_to}.")


def build_parser():
    """Define every command and its options."""
    parser = argparse.ArgumentParser(description="Project tracker CLI")
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name, func, help_text):
        sub = commands.add_parser(name, help=help_text)
        sub.set_defaults(func=func)
        return sub

    p = command("add-user", add_user, "Create a user")
    p.add_argument("--name", required=True)
    p.add_argument("--email")

    command("list-users", list_users, "Show all users")

    p = command("add-project", add_project, "Add a project to a user")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--due", help="YYYY-MM-DD")

    p = command("list-projects", list_projects, "Show or search projects")
    p.add_argument("--user")
    p.add_argument("--search", default="")

    p = command("add-task", add_task, "Add a task to a project")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--assign")

    p = command("list-tasks", list_tasks, "Show a project's tasks")
    p.add_argument("--project", required=True)

    p = command("complete-task", complete_task, "Mark a task complete")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)

    p = command("assign-task", assign_task, "Assign a task to a user")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--user", required=True)

    return parser


def main(argv=None, data_file=DATA_FILE):
    """Run one command and save the result."""
    args = build_parser().parse_args(argv)
    try:
        users = load_users(data_file)
        args.func(users, args)
        save_users(users, data_file)
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
