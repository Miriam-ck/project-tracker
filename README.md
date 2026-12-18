# Project Tracker CLI

A command-line tool for managing users, projects and tasks. Data is saved to a local JSON file.

## Setup

Requires Python 3.10+ and [pipenv](https://pipenv.pypa.io/).

```bash
git clone <your-repo-url>
cd project-tracker
pipenv install --dev
```

## Usage

```bash
pipenv run python main.py add-user --name "Alex" --email "alex@mail.com"
pipenv run python main.py add-project --user "Alex" --title "CLI Tool" --due 2026-12-31
pipenv run python main.py add-task --project "CLI Tool" --title "Implement add-task" --assign "Alex"
pipenv run python main.py assign-task --project "CLI Tool" --title "Implement add-task" --user "Alex"
pipenv run python main.py complete-task --project "CLI Tool" --title "Implement add-task"
pipenv run python main.py list-users
pipenv run python main.py list-projects --user "Alex" --search "cli"
pipenv run python main.py list-tasks --project "CLI Tool"
```

Run `pipenv run python main.py --help` or `<command> --help` for details.

## Features

- Users (a subclass of `Person`) own many projects; projects hold many tasks.
- A project's contributors are the users assigned to its tasks.
- Tables are displayed with the `rich` package.
- Input is validated: empty names, bad emails, bad dates, duplicates and unknown names give a clear error message.
- Data is saved to `data/data.json`; a missing file starts empty and a damaged file gives an error.

## Project structure

- `main.py`: CLI entry point (argparse subcommands)
- `models/`: `Person`, `User`, `Project`, `Task`
- `utils/storage.py`: JSON load and save
- `data/`: saved data
- `tests/`: pytest tests

## Tests

```bash
pipenv run pytest -v
```

## Known issues

- Names are matched by text, so renaming a user is not supported.
- Project titles must be unique across all users.
- There are no commands yet to delete users, projects or tasks.

## Live page

https://miriam-ck.github.io/project-tracker/
