import json
import sqlite3

import pytest

from src.app import create_app, export_tasks


@pytest.fixture
def app(tmp_path):
    """Use a fresh temporary database and export file for every test."""
    database_path = tmp_path / "data" / "test_tasks.sqlite3"
    export_path = tmp_path / "exports" / "tasks.json"
    return create_app(
        {
            "TESTING": True,
            "DATABASE": database_path,
            "EXPORT_PATH": export_path,
        }
    )


@pytest.fixture
def client(app):
    return app.test_client()


def test_app_initializes_tasks_table(app):
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        table = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='tasks'"
        ).fetchone()

    assert table == ("tasks",)


def test_get_tasks_returns_empty_list_and_exports_json(client, app):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == {"tasks": [], "count": 0}
    assert json.loads(app.config["EXPORT_PATH"].read_text(encoding="utf-8")) == []


def test_post_persists_task_in_sqlite_and_json(client, app):
    response = client.post("/tasks", json={"title": "Learn integration testing"})

    assert response.status_code == 201
    assert response.get_json()["task"] == {
        "id": 1,
        "title": "Learn integration testing",
    }
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        row = connection.execute("SELECT id, title FROM tasks").fetchone()
    assert row == (1, "Learn integration testing")
    assert json.loads(app.config["EXPORT_PATH"].read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Learn integration testing"}
    ]


def test_post_without_title_returns_400_and_does_not_write_task(client, app):
    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert response.get_json() == {"error": "A non-empty title is required."}
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        count = connection.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    assert count == 0


@pytest.mark.parametrize("title", ["", "   "])
def test_post_rejects_empty_or_whitespace_title(client, title):
    response = client.post("/tasks", json={"title": title})

    assert response.status_code == 400


def test_post_rejects_non_object_json(client):
    response = client.post("/tasks", json=["not", "an", "object"])

    assert response.status_code == 400


def test_export_writes_an_empty_task_list(tmp_path):
    destination = tmp_path / "nested" / "tasks.json"

    export_tasks([], destination)

    assert json.loads(destination.read_text(encoding="utf-8")) == []


def test_export_replaces_a_corrupted_json_file(tmp_path):
    destination = tmp_path / "tasks.json"
    destination.write_text("{ invalid JSON", encoding="utf-8")

    expected = [{"id": 1, "title": "Recovered export"}]
    export_tasks(expected, destination)

    assert json.loads(destination.read_text(encoding="utf-8")) == expected


def test_two_tasks_keep_creation_order_in_database_and_export(client, app):
    client.post("/tasks", json={"title": "First task"})
    client.post("/tasks", json={"title": "Second task"})

    with sqlite3.connect(app.config["DATABASE"]) as connection:
        rows = connection.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()
    exported = json.loads(app.config["EXPORT_PATH"].read_text(encoding="utf-8"))

    assert rows == [(1, "First task"), (2, "Second task")]
    assert [task["title"] for task in exported] == ["First task", "Second task"]


def test_delete_removes_task_from_database_and_json(client, app):
    created = client.post("/tasks", json={"title": "Remove this task"}).get_json()
    task_id = created["task"]["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.get_json() == {"deleted": task_id, "tasks": []}
    with sqlite3.connect(app.config["DATABASE"]) as connection:
        row = connection.execute(
            "SELECT id, title FROM tasks WHERE id = ?", (task_id,)
        ).fetchone()
    assert row is None
    assert json.loads(app.config["EXPORT_PATH"].read_text(encoding="utf-8")) == []


def test_delete_unknown_task_returns_404(client):
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Task not found."}
