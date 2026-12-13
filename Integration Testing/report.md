# Lab Report

## Topic: Integration Testing

**Course:** Testing of Software and Computers  
**Teacher:** Buhyl B. A.

### Aim

Practice integration testing by checking how a Flask HTTP application, an SQLite database, and a JSON export work together. Use temporary resources so tests do not modify a working database or leave test files behind.

---

### Work completed

1. Created a Flask task service with `GET /tasks`, `POST /tasks`, and `DELETE /tasks/<task_id>` routes.
2. Added SQLite initialization and persistence. Tests inspect the actual test database and verify rows and creation order.
3. Added a JSON export of the current task list. The export is written to a temporary file and replaces the previous export atomically.
4. Used Flask's test client to exercise HTTP requests without starting a live server.
5. Used pytest's `tmp_path` fixture for a fresh SQLite database and JSON file. No database or filesystem mocks are used.
6. Added checks for an empty task list, a malformed pre-existing JSON export, a missing or invalid title, two tasks in creation order, and task deletion from both SQLite and the JSON export.

#### Setup and test commands

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
```

To run a single persistence integration test:

```bash
python -m pytest tests/test_app.py::test_post_persists_task_in_sqlite_and_json -v
```

#### Test results

The test suite contains **12 test cases**, including both parameterized title inputs. The final run passed **12 tests**. The cases verify the SQLite table, HTTP responses, database writes and ordering, JSON contents, empty exports, recovery from a malformed export by replacing it, and deletion across the database and file.

#### Interaction checked by the tests

| Scenario | HTTP layer | SQLite | JSON file |
| --- | --- | --- | --- |
| List tasks in an empty database | `GET /tasks` returns `200` and count `0` | Confirms no tasks are present | Writes `[]` |
| Create a task | `POST /tasks` returns `201` and the task | Confirms the inserted ID and title | Confirms the exported task |
| Submit an invalid title | `POST /tasks` returns `400` | Confirms no row was inserted | No successful task export is produced by that request |
| Create two tasks | Two `POST` requests return success | Confirms creation order | Confirms the same order in the export |
| Delete a task | `DELETE /tasks/<id>` returns `200` | Confirms that row is gone | Confirms the task is gone from the export |
| Delete an unknown ID | `DELETE /tasks/<id>` returns `404` | The database remains unchanged | No export update is needed |

The malformed-file test starts with invalid JSON and calls the export function. The export replaces the entire file with a valid JSON snapshot; it does not attempt to parse or import damaged content.

#### Screenshots

The report needs two genuine screenshots from the local run:

1. `screenshots/01-pytest-suite.png` — the full pytest output ending in `12 passed`.
2. `screenshots/02-integration-checks.png` — the persistence test showing its HTTP response, SQLite row, and JSON export assertions.

These images will be embedded here after the screenshots are supplied.

### Conclusion

Built and tested the complete interaction between Flask routes, SQLite persistence, and JSON file export. The 12 passing test cases cover successful requests, invalid input, empty data, malformed export replacement, ordering, and deletion. Temporary paths keep the tests isolated from working data.
