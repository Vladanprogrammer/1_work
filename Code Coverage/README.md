# Покриття коду тестами

Я виміряв, які оператори та гілки [модуля `Figure`](./src/app.py) виконалися під час тестування. Спочатку я отримав **69% покриття** з двома тестами `unittest`. Після запуску повного набору з 19 тестів отримав **100%**.

## Як я налаштував вимірювання

Я створив окреме середовище й установив залежності проєкту.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

У [налаштуваннях покриття](./pyproject.toml) я вказав папку `src` і ввімкнув облік гілок. Позначку `# pragma: no cover` я додав лише до блока `if __name__ == "__main__"`. Саму функцію `main()` я викликав у тесті та перевірив, що вона вивела `(60, 60, 60)`.

## Що показали окремі запуски

Перед кожним вимірюванням я очищав попередні дані командою `coverage erase`. Так я отримав окремі результати для [двох тестів unittest](./tests/test_unittest.py) та [17 тестів pytest](./tests/test_app.py).

```bash
coverage erase
coverage run -m unittest discover -s tests -p 'test_unittest.py'
coverage report -m

coverage erase
coverage run -m pytest tests/test_app.py -v
coverage report -m
```

| Які тести я виконав | Тестів пройшло | Виконано операторів | Загальне покриття |
| --- | ---: | ---: | ---: |
| [Тільки `unittest`](./screenshots/02-unittest-coverage.png) | 2 | 15 із 21 | 69% |
| Тільки `pytest` із файлу `test_app.py` | 17 | 21 із 21 | 100% |
| [Обидва набори разом](./screenshots/01-pytest-coverage.png) | 19 | 21 із 21 | 100% |

У першому наборі я перевірив лише кути квадрата й трикутника. У другому я додав прямокутник, перевірку довжини, обробку неправильних даних і виведення результату. Повний набір охопив усі 8 гілок.

## Чому я отримав 62% у двох різних тестах

Спочатку я [викликав `get_angles()` без перевірки результату](./examples/weak_coverage/test_without_assert.py). Потім запустив тільки той варіант `test_figure_angles`, у якому я порівнював кути трикутника з `(60, 60, 60)`.

```bash
coverage erase
coverage run -m pytest examples/weak_coverage/test_without_assert.py
coverage report -m

coverage erase
coverage run -m pytest tests/test_app.py::test_figure_angles -k triangle -v
coverage report -m
```

[Обидва запуски дали 62%](./screenshots/03-coverage-comparison.png), бо метод виконав ті самі рядки коду. Якби він повернув неправильні кути без винятку, перший тест усе одно пройшов би. У другому тесті я додав `assert`, який виявив би таку помилку.

## Підсумковий результат

Для спільного запуску я встановив мінімальне покриття 90%. Такий самий поріг я задав у GitHub Actions. За нижчого результату перевірка завершується помилкою.

```bash
python -m pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=90 -v
coverage html
coverage xml
```

Я отримав `19 passed` і `100.00%` покриття. Після цього [сформував два звіти](./screenshots/04-html-xml.png). У `htmlcov/index.html` я переглянув покриття в браузері, а [coverage.xml](./coverage.xml) зберіг для автоматичного аналізу.

Детальні результати я навів у [звіті до роботи](./report.md).
