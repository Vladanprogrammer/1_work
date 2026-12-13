# Покриття коду

У цій роботі я виміряв покриття операторів і гілок для невеликого модуля `Figure`. Я додав набори тестів `pytest` і `unittest`, приклад тесту без перевірки результату, звіти в терміналі та форматах HTML/XML, а також налаштував у GitHub Actions поріг покриття.

## Підготовка середовища

Для підготовки середовища я виконав такі команди:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Окремий запуск наборів тестів

Для вимірювання покриття тестів `unittest` я виконав:

```bash
coverage erase
coverage run -m unittest discover -s tests -p 'test_unittest.py'
coverage report -m
```

Для вимірювання покриття тестів `pytest` я виконав:

```bash
coverage erase
coverage run -m pytest tests/test_app.py -v
coverage report -m
```

Для спільного запуску `pytest` із вимірюванням гілок і порогом не нижче 90% я використав:

```bash
pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=90 -v
```

Щоб створити звіти HTML та XML, я виконав:

```bash
coverage html
coverage xml
```

Файл `htmlcov/index.html` я використовую для перегляду звіту у браузері. Файл `coverage.xml` містить дані для CI та сервісів аналізу покриття. У GitHub Actions я налаштував ту саму команду з порогом 90%: процес завершується помилкою, якщо загальне покриття нижче за цей поріг.

## Порівняння тесту без перевірки з тестом із твердженням

Я порівняв два запуски, які проходять той самий шлях у вихідному коді. Показник покриття очікувано однаковий, бо він фіксує виконані рядки, а не те, чи перевірив тест результат:

```bash
coverage erase
coverage run -m pytest examples/weak_coverage/test_without_assert.py
coverage report -m

coverage erase
coverage run -m pytest tests/test_app.py::test_figure_angles -k triangle -v
coverage report -m
```

У другому тесті я перевірив отримані кути. Він підтверджує правильність поведінки, навіть якщо виміряне покриття збігається з першим запуском.

## Навмисно виключена точка входу

У `src/app.py` я позначив `# pragma: no cover` лише для блока запуску `if __name__ == "__main__"`. Логіка програми й далі враховується під час вимірювання покриття; позначка виключає тільки командний блок запуску.
