# Lab Report

## Topic: Testing with the pytest Library

**Course:** Testing of Software and Computers  
**Teacher:** Buhyl B. A.

### Aim

Learn to write and run functional tests with `pytest`, check exceptions, parameterize cases, and prepare test data with fixtures.

---

### Work completed

1. Created a `Figure` class with allowed figure types, side lengths, and angle values.
2. Wrote function-based tests using plain `assert` statements and `pytest.raises` for exceptions.
3. Used `pytest.mark.parametrize` to check all supported figures, their angles, invalid types, and invalid lengths.
4. Added a fixture for a square with side length 10 and a `scope="module"` fixture used by two tests.
5. Marked two tests with `unit` and registered the marker in `pyproject.toml`.
6. Added an intentionally defective example. Running it with `-x --tb=short` stops at the first failure and displays a shortened traceback.

#### Installation and commands

```bash
python3 -m pip install -r requirements.txt
pytest -v
pytest tests/test_app.py::test_triangle_type -v
pytest -m unit -v
```

To run the intentional failure example:

```bash
cd examples/before_fix
pytest -x --tb=short test_figure_bug.py
```

#### Results

`pytest -v` ran **22 tests; all passed**. `pytest -m unit -v` ran **2 marked tests**, with 20 deselected. The separate failure example stopped after its first test failed: it expected `5`, but the defective implementation returned `6`.

![Complete pytest run: 22 passed](./screenshots/01-pytest-all.png)

![Unit marker run: 2 passed, 20 deselected](./screenshots/02-unit-marker.png)

![Intentional failure example](./screenshots/03-failure-demo.png)

#### unittest and pytest

With `unittest`, tests are commonly methods in classes derived from `unittest.TestCase`, and checks use methods such as `assertEqual`. With `pytest`, tests can be regular functions whose names start with `test_`, and ordinary Python `assert` statements can check results. Pytest also provides parametrization, fixtures, and `pytest.raises` for exception checks.

#### Parametrization and fixture example

```python
@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure_types(figure_type):
    assert Figure(figure_type, 1).type == figure_type


@pytest.fixture
def square_length_ten():
    return Figure("square", 10)
```

The default `function` fixture scope gives each test its own square. The `allowed_figures` fixture uses `scope="module"`, so tests in the same module reuse its immutable tuple.

---

### Conclusion

Created and ran functional tests for `Figure`, including parametrized checks, fixtures with different scopes, and a custom marker. The aim was achieved: the project demonstrates core pytest workflows and the differences between `unittest` and pytest.
