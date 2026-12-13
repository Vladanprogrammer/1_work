# Тестування з використанням бібліотеки pytest

Проєкт містить приклад класу `Figure` і функціональні тести, які демонструють твердження `pytest`, параметризацію, фікстури, маркери та звіт про помилки.

## Підготовка середовища

Із кореневої папки проєкту виконайте:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Запуск тестів

Запуск усіх тестів:

```bash
pytest -v
```

Запуск одного тесту:

```bash
pytest tests/test_app.py::test_triangle_type -v
```

Запуск лише тестів із маркером `unit`:

```bash
pytest -m unit -v
```

Щоб побачити навмисно невдалий приклад, активуйте віртуальне середовище й виконайте:

```bash
cd examples/before_fix
pytest -x --tb=short test_figure_bug.py
```

У папці `examples/before_fix` міститься демонстрація з навмисним дефектом. Її виключено зі звичайного запуску тестів.
