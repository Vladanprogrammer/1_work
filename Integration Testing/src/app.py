"""Small Flask task service backed by SQLite and a JSON export."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, request


def init_db(database_path: str | Path) -> None:
    """Create the tasks table if it does not exist yet."""
    path = Path(database_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
            """
        )


def get_tasks(database_path: str | Path) -> list[dict[str, Any]]:
    """Return stored tasks in their creation order."""
    with sqlite3.connect(database_path) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            "SELECT id, title FROM tasks ORDER BY id ASC"
        ).fetchall()
    return [dict(row) for row in rows]


def export_tasks(tasks: list[dict[str, Any]], destination: str | Path) -> None:
    """Write a complete JSON snapshot, replacing any previous file contents."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_name(f"{path.name}.tmp")
    temporary_path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary_path.replace(path)


def create_app(test_config: dict[str, Any] | None = None) -> Flask:
    """Create the Flask application and initialize its configured database."""
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE=Path(app.instance_path) / "tasks.sqlite3",
        EXPORT_PATH=Path(app.instance_path) / "tasks.json",
    )
    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])

    @app.get("/tasks")
    def list_tasks():
        tasks = get_tasks(app.config["DATABASE"])
        export_tasks(tasks, app.config["EXPORT_PATH"])
        return jsonify(tasks=tasks, count=len(tasks)), 200

    @app.post("/tasks")
    def create_task():
        payload = request.get_json(silent=True)
        title = payload.get("title") if isinstance(payload, dict) else None
        if not isinstance(title, str) or not title.strip():
            return jsonify(error="A non-empty title is required."), 400

        clean_title = title.strip()
        with sqlite3.connect(app.config["DATABASE"]) as connection:
            cursor = connection.execute(
                "INSERT INTO tasks (title) VALUES (?)", (clean_title,)
            )
            task_id = cursor.lastrowid

        tasks = get_tasks(app.config["DATABASE"])
        export_tasks(tasks, app.config["EXPORT_PATH"])
        task = next(item for item in tasks if item["id"] == task_id)
        return jsonify(task=task, tasks=tasks), 201

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        with sqlite3.connect(app.config["DATABASE"]) as connection:
            cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            deleted = cursor.rowcount
        if deleted == 0:
            return jsonify(error="Task not found."), 404

        tasks = get_tasks(app.config["DATABASE"])
        export_tasks(tasks, app.config["EXPORT_PATH"])
        return jsonify(deleted=task_id, tasks=tasks), 200

    return app
