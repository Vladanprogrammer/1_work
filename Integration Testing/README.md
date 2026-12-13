# Integration Testing with Flask, SQLite, and JSON

This project demonstrates an integration-tested task service. A Flask HTTP endpoint stores tasks in SQLite and writes the current task list to a JSON export. Tests use Flask's test client and a separate `tmp_path` database and export file for each test; they do not use mocks for the database or filesystem.

## Requirements

- Python 3.10 or newer
- `pip`

## Setup and test commands

From this directory, create and activate a virtual environment, install dependencies, and run the suite:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
```

To run one integration test:

```bash
python -m pytest tests/test_app.py::test_post_persists_task_in_sqlite_and_json -v
```

To run the development server manually:

```bash
flask --app 'src.app:create_app' run --debug
```

The development server uses an `instance/` SQLite database and JSON export. The automated tests always use temporary locations instead.

## Routes

| Method | Route | Behavior |
| --- | --- | --- |
| `GET` | `/tasks` | Returns all tasks and refreshes the JSON export; an empty database returns `200` with an empty list. |
| `POST` | `/tasks` | Creates a task from a non-empty `title`; returns `201`, or `400` when the title is missing or invalid. |
| `DELETE` | `/tasks/<task_id>` | Removes a task and refreshes the JSON export; returns `404` when the ID does not exist. |

## Integration coverage

The tests check HTTP status codes and JSON bodies, the SQLite schema and stored rows, task ordering, JSON export contents, empty exports, and replacement of a malformed export file. The deletion test checks the HTTP response and verifies that the same task is absent from both SQLite and JSON.
