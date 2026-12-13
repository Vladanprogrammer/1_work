# Автоматизація за допомогою GitHub Actions

Я налаштував [два процеси в GitHub Actions](./screenshots/02-workflows-list.png). В одному я автоматизував запуск програми й інтеграційних тестів, а в другому перевірив, як введене ім’я змінює послідовність виконаних кроків.

## Як я автоматизував перевірку програми

У [файлі перевірки Python-застосунку](./workflows/python-application.yml) я вказав Python 3.12 і додав запуск прикладу з попередньої роботи. Далі процес встановлює залежності й запускає тести в папці `Integration Testing`. Я обмежив автоматичний запуск змінами у двох папках із кодом і в самому файлі налаштувань. Також я додав можливість [запустити перевірку вручну](https://github.com/Vladanprogrammer/1_work/actions/workflows/python-application.yml).

Спочатку я перевірив застосунок локально. Усі **12 інтеграційних тестів** пройшли успішно.

```bash
cd "Integration Testing"
python -m pip install -r requirements.txt
python -m pytest -v
```

Після надсилання змін до `main` я відкрив [перший автоматичний запуск](https://github.com/Vladanprogrammer/1_work/actions/runs/49065792984/job/150927680972). Я переконався, що програма й тести завершилися успішно. Уся перевірка тривала [20 секунд](./screenshots/03-python-workflow.png).

## Що змінилося, коли я ввів інше ім’я

У [другому процесі](https://github.com/Vladanprogrammer/1_work/actions/workflows/automation-demo.yml) я додав текстовий параметр `name` і двічі запустив процес із гілки `main` через **Run workflow**.

- У [запуску №1](https://github.com/Vladanprogrammer/1_work/actions/runs/49066381315/job/150929575141) я залишив стандартне значення `Executer`. У [списку кроків](./screenshots/04-default-input.png) я побачив, що GitHub пропустив привітання й виконав крок із поясненням.
- У [запуску №2](https://github.com/Vladanprogrammer/1_work/actions/runs/49066405290/job/150929653154) я ввів `Vladan`. Цього разу GitHub виконав привітання та пропустив пояснення.

За допомогою `needs: greeting` я пов’язав два завдання. На [схемі запуску](./screenshots/05-custom-input.png) я побачив, що друге завдання почалося після успішного завершення першого. В обох випадках пропуск одного кроку за умовою не завадив виконати обидва завдання.

## Як я перевірив розклад і статуси

У [початковій версії налаштувань](./workflows/automation-demo.yml) я задав запуск на понеділок о 09:30 за київським часом. Для перевірки я [тимчасово змінив інтервал на п’ять хвилин](https://github.com/Vladanprogrammer/1_work/blob/d5dfdc0c284b74f40eb7ba61e9e19a10e1757e44/.github/workflows/automation-demo.yml#L12-L14).

На початку [головного README](https://github.com/Vladanprogrammer/1_work#readme) я розмістив [два значки стану](./screenshots/01-badges.png). Обидва показували `passing`. Щоб з’ясувати, чи спрацював розклад, я окремо перевірив тип події в історії запусків. На момент оформлення звіту 13 грудня [за фільтром `event:schedule`](https://github.com/Vladanprogrammer/1_work/actions/workflows/automation-demo.yml?query=event%3Aschedule) я не знайшов жодного запуску. На [шостому скриншоті](./screenshots/06-weekly-schedule.png) я зафіксував початковий розклад. Його виконання залишилося непідтвердженим.

У [звіті](./report.md) я зібрав шість [знімків екрана](./screenshots/) і посилання на конкретні запуски. Копії налаштувань я зберіг у папці [workflows](./workflows/). Додаткову інтеграцію з Codecov я не налаштовував.
