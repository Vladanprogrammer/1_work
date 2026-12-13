# Тестування з використанням бібліотеки pytest

Я створив приклад класу `Figure` і функціональні тести, у яких показав твердження `pytest`, параметризацію, фікстури, маркери та звіт про помилки.

## Підготовка середовища

Для підготовки середовища я виконав такі команди:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Запуск тестів

Усі тести я запускаю так:

```bash
pytest -v
```

Один тест я запускаю так:

```bash
pytest tests/test_app.py::test_triangle_type -v
```

Щоб запустити лише тести з маркером `unit`, я використовую:

```bash
pytest -m unit -v
```

Щоб побачити навмисно невдалий приклад, я активую віртуальне середовище й виконую:

```bash
cd examples/before_fix
pytest -x --tb=short test_figure_bug.py
```

У папці `examples/before_fix` я залишив приклад із навмисним дефектом і виключив його зі звичайного запуску тестів.
