# Lab Report

## Topic: Code Coverage

**Course:** Testing of Software and Computers  
**Teacher:** Buhyl B. A.

### Aim

Learn to measure line and branch coverage, compare unittest and pytest runs, inspect missing lines, and generate human-readable and machine-readable coverage reports.

---

### Work completed

1. Added pytest and unittest suites and measured them separately with `coverage run`.
2. Added tests for square, rectangle, and triangle branches and for invalid types and lengths.
3. Configured `source = src`, branch measurement, test-file exclusions, and a 90% minimum threshold.
4. Compared a test that only calls `get_angles` with a test that asserts the expected result. Coverage records executed code, so it does not prove that the result was checked.
5. Generated terminal, HTML, and XML coverage reports. The HTML report is for interactive human review; XML is for CI tools and coverage services.
6. Marked only the `__main__` entry-point guard with `pragma: no cover`; the application logic remains measured.
7. Added a GitHub Actions workflow that fails if branch coverage is below 90%.

#### Commands

```bash
coverage erase
coverage run -m unittest discover -s tests -p 'test_unittest.py'
coverage report -m

coverage erase
coverage run -m pytest tests/test_app.py -v
coverage report -m

pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=90 -v
coverage html
coverage xml
```

#### Results

The unittest-only run executed **2 tests** and reported **69% combined coverage** (`15/21` statements; 3 partially covered branches). The pytest-only run executed **17 tests** and reported **100% coverage** for `src/app.py`. The combined `pytest-cov` run executed **19 tests** and reported **100% coverage**, with all 8 branch outcomes covered.

The triangle-only baseline reported **62% combined coverage** and missed lines `9, 15, 22, 26, 28, 33–34`. The test without an assertion and the test with an assertion followed the same code path, so both still reported 62%. Adding tests for the other figures, invalid inputs, the length property, and `main()` brought the full suite to 100%. The assertion checks the returned value even though it does not increase coverage.

The final XML artifact is [coverage.xml](./coverage.xml). The HTML report is generated locally at `htmlcov/index.html` and is excluded from Git as required by the instructions. The final combined run passed the configured 90% threshold.

![Pytest coverage summary](./screenshots/01-pytest-coverage.png)

![Unittest coverage summary](./screenshots/02-unittest-coverage.png)

![Coverage comparison and branch results](./screenshots/03-coverage-comparison.png)

![HTML and XML reports generated](./screenshots/04-html-xml.png)

#### Line coverage and branch coverage

Line coverage records whether a statement ran at least once. Branch coverage records whether each possible outcome of a conditional was taken. A high percentage does not guarantee that a test checked the correct result; the weak test in this project calls `get_angles` without an assertion to demonstrate that limitation.

#### Excluded files and report formats

The `source` setting points to `src`, so the application file is measured and test files are excluded. The `.coveragerc` and `pyproject.toml` keep the settings with the project. The `.gitignore` excludes `.coverage`, `htmlcov`, `.pytest_cache`, and Python cache files; the XML report is retained as an artifact. The 90% threshold intentionally flags the separate unittest-only and triangle-only runs; the complete run clears it.

---

### Conclusion

Configured coverage measurement and compared separate unittest and pytest runs. Added tests for all figure branches, produced HTML/XML output, and set a 90% CI threshold. The results show that coverage can identify unexecuted code, but an assertion is still needed to verify behavior.
