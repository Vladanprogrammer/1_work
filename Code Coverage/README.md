# Покриття коду

Проєкт вимірює покриття операторів і гілок для невеликого модуля `Figure`. Він містить набори тестів `pytest` і `unittest`, приклад тесту без перевірки результату, звіти в терміналі та форматах HTML/XML, а також поріг перевірки в GitHub Actions.

## Підготовка середовища

Із кореневої папки проєкту виконайте команди:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Окремий запуск наборів тестів

Вимірювання покриття тестів `unittest`:

```bash
coverage erase
coverage run -m unittest discover -s tests -p 'test_unittest.py'
coverage report -m
```

Вимірювання покриття тестів `pytest`:

```bash
coverage erase
coverage run -m pytest tests/test_app.py -v
coverage report -m
```

Спільний запуск `pytest` із вимірюванням гілок і порогом не нижче 90%:

```bash
pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=90 -v
```

Створення звітів HTML та XML:

```bash
coverage html
coverage xml
```

Файл `htmlcov/index.html` призначений для перегляду звіту у браузері. `coverage.xml` — машиночитний звіт для CI та сервісів аналізу покриття.

Процес GitHub Actions запускає ту саму команду й завершується помилкою, якщо загальне покриття нижче за 90%.

## Порівняння тесту без перевірки з тестом із твердженням

Наведені нижче запуски проходять той самий шлях у вихідному коді. Показник покриття очікувано буде однаковим, оскільки він фіксує виконані рядки, а не те, чи перевірив тест результат:

```bash
coverage erase
coverage run -m pytest examples/weak_coverage/test_without_assert.py
coverage report -m

coverage erase
coverage run -m pytest tests/test_app.py::test_figure_angles -k triangle -v
coverage report -m
```

Другий тест перевіряє отримані кути, тому він підтверджує правильність поведінки навіть тоді, коли виміряне покриття коду може збігатися з першим запуском.

## Навмисно виключена точка входу

У `src/app.py` позначено `# pragma: no cover` лише блок запуску `if __name__ == "__main__"`. Логіка програми й надалі враховується під час вимірювання покриття; позначка виключає тільки командний блок запуску.
