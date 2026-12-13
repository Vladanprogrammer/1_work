# Автоматизація за допомогою GitHub Actions

[Відкрити звіт із шістьма скриншотами](./report.md) · [Переглянути запуски на GitHub](https://github.com/Vladanprogrammer/1_work/actions)

Я створив два процеси у GitHub Actions. Перший перевіряє Python-застосунок, а другий дає змогу порівняти виконання кроків із різними вхідними даними.

## Перевірка Python-застосунку

У [файлі перевірки](./workflows/python-application.yml) я налаштував запуск прикладу з попередньої роботи, встановлення залежностей і виконання 12 інтеграційних тестів. Процес реагує на зміни у відповідних папках і власному файлі налаштувань. Його також можна [запустити вручну](https://github.com/Vladanprogrammer/1_work/actions/workflows/python-application.yml).

Для локальної перевірки я відкриваю корінь репозиторію з активованим середовищем Python і виконую команди в папці проєкту.

```bash
cd "Integration Testing"
python -m pip install -r requirements.txt
python -m pytest -v
```

## Ручний запуск і перевірка умови

У [процесі з параметром і розкладом](https://github.com/Vladanprogrammer/1_work/actions/workflows/automation-demo.yml) я вибрав **Run workflow**, гілку `main` і двічі запустив процес із різними значеннями поля `name`.

- У [першому запуску](https://github.com/Vladanprogrammer/1_work/actions/runs/49066381315/job/150929575141) я залишив `Executer`. GitHub пропустив привітання та виконав крок із поясненням.
- У [другому запуску](https://github.com/Vladanprogrammer/1_work/actions/runs/49066405290/job/150929653154) я ввів `Vladan`. GitHub виконав привітання та пропустив пояснення.

В обох випадках друге завдання успішно виконалося після першого. На початку [головного README](https://github.com/Vladanprogrammer/1_work#readme) я розмістив значки стану обох процесів.

## Запуск за розкладом

У [копії налаштувань для звіту](./workflows/automation-demo.yml) я зберіг розклад на понеділок о 09:30 за київським часом. Для перевірки в [робочому файлі гілки `main`](https://github.com/Vladanprogrammer/1_work/blob/main/.github/workflows/automation-demo.yml#L12-L14) я тимчасово встановив інтервал у п’ять хвилин.

На момент оформлення звіту я ще не побачив запуску за [фільтром `event:schedule`](https://github.com/Vladanprogrammer/1_work/actions/workflows/automation-demo.yml?query=event%3Aschedule). Після першого такого запуску я маю вимкнути процес у меню **Actions → Ручний і запланований запуск → … → Disable workflow**, щоб уникнути повторних запусків.

## Матеріали роботи

У [звіті](./report.md) я зібрав результати перевірок і посилання на конкретні запуски. Знімки зберігаю в папці [screenshots](./screenshots/), а копії файлів налаштувань — у [workflows](./workflows/). Додаткову інтеграцію з Codecov у цій роботі я не налаштовував.
