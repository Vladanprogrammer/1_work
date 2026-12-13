# Testing with the pytest Library

This project contains a `Figure` example and functional tests demonstrating pytest assertions, parametrization, fixtures, markers, and failure reporting.

## Set up the environment

From the project root, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the tests

Run the complete suite:

```bash
pytest -v
```

Run one test:

```bash
pytest tests/test_app.py::test_triangle_type -v
```

Run only tests marked `unit`:

```bash
pytest -m unit -v
```

To see the intentionally failing example, activate the virtual environment, then run:

```bash
cd examples/before_fix
pytest -x --tb=short test_figure_bug.py
```

The `examples/before_fix` folder contains an intentionally defective demonstration and is excluded from the normal test run.
