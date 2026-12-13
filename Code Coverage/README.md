# Code Coverage

This project measures statement and branch coverage for a small `Figure` module. It includes pytest and unittest suites, a weak test without an assertion, terminal and HTML/XML coverage reports, and a GitHub Actions threshold check.

## Set up

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run each test suite separately

Unittest coverage:

```bash
coverage erase
coverage run -m unittest discover -s tests -p 'test_unittest.py'
coverage report -m
```

Pytest coverage:

```bash
coverage erase
coverage run -m pytest tests/test_app.py -v
coverage report -m
```

Combined pytest coverage with branch details:

```bash
pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=90 -v
```

Generate HTML and XML reports:

```bash
coverage html
coverage xml
```

`htmlcov/index.html` is for interactive review by people. `coverage.xml` is a machine-readable report for CI and coverage services.

The repository's GitHub Actions workflow runs the same coverage command and fails if the total is below 90%.

## Compare a weak test with an assertion

The following two runs exercise the same source path. Coverage is expected to be the same because coverage records executed code, not whether the result was asserted:

```bash
coverage erase
coverage run -m pytest examples/weak_coverage/test_without_assert.py
coverage report -m

coverage erase
coverage run -m pytest tests/test_app.py::test_figure_angles -k triangle -v
coverage report -m
```

The second test checks the returned angles, so it verifies behavior even though the measured source coverage may match the first run.

## Intentionally skipped entry point

`src/app.py` marks only the `if __name__ == "__main__"` entry point with `# pragma: no cover`. The application behavior remains included in coverage; the mark only excludes the command-line guard.
