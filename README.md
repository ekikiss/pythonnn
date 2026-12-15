# recipes-cli

![Python](https://img.shields.io/badge/python-3.11+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Version](https://img.shields.io/badge/version-1.0.0-orange)

Консольная утилита для обработки списка ингредиентов: нарезка, маринование, нагревание, анализ рецепта и статистика. Построена на коде лабораторной работы № 8 (замыкания, декораторы, классы-анализатор и конвейер).

Репозиторий: https://github.com/ekikiss/recipes-cli

## 1. Название и описание

**recipes-cli** - CLI-утилита на `argparse`. Читает список ингредиентов из `.txt` (по одному на строку) или `.json`, пропускает его через конвейер фильтров и сохраняет результат. Ведёт журнал работы в `data/app.log`.

## 2. Вариант ЛР 8 и предметная область

- **Вариант:** 13 - Closure_3
- **Предметная область:** «Ингредиенты / рецепты»
- **Сущности:** ингредиент (`str`), список ингредиентов, операции: нарезка, маринование, нагревание
- **Тип данных на входе:** `list[str]`

## 3. Формат входных данных

Формат `.txt` (по одному ингредиенту на строку) или `.json`. Выбран `.txt`, потому что данные - плоский список строк; `.json` поддерживается как альтернатива.

Пример `data/input.txt`:
помидорки
курица
картошка
морковка

## 4. Структура проекта

recipes-cli/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── main.py
├── data/
│   ├── input.txt
│   ├── output.txt        (в .gitignore)
│   └── app.log           (в .gitignore)
├── examples/
│   └── demo_usage.sh
├── src/
│   └── recipescli/
│       ├── __init__.py
│       ├── factories/    (Задание 1 ЛР8: create_slicer, create_marinator, create_heater, create_pipeline)
│       ├── decorators/   (Задание 2 ЛР8: count_calls, log_calls, retry)
│       ├── analyzers/    (Задание 3 ЛР8: класс Recipe)
│       └── pipeline/     (Задание 4 ЛР8: класс CookingPipeline)
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_decorators.py
    ├── test_analyzers.py
    └── test_pipeline.py

## 5. Установка и требования

- Python 3.11+
- Внешних зависимостей нет (только стандартная библиотека)

git clone https://github.com/ekikiss/recipes-cli.git
cd recipes-cli

Проверка импорта пакета из корня проекта:

PYTHONPATH=src python3 -c "from recipescli.factories import create_slicer; print('OK')"

## 6. Примеры запуска

# Справка
PYTHONPATH=src python3 main.py --help

# Режим process: только нарезка
PYTHONPATH=src python3 main.py -i data/input.txt -m process --thickness 5 -v

# Режим process: нарезка + маринад + нагрев
PYTHONPATH=src python3 main.py -i data/input.txt -o data/output.txt \
    -m process --thickness 5 --sauce "соевый соус" --temperature 180 -v

# Режим analyze
PYTHONPATH=src python3 main.py -i data/input.txt -m analyze --thickness 5

# Режим stats
PYTHONPATH=src python3 main.py -i data/input.txt -m stats

### Режимы

| Режим | Что делает |
|-------|------------|
| process | Пропускает ингредиенты через конвейер CookingPipeline, результат сохраняет в --output |
| analyze | Применяет фильтры через Recipe, выводит историю операций и размер |
| stats | Выводит количество, уникальные значения, первый и последний элемент |

### Коды выхода

| Код | Ситуация |
|-----|----------|
| 0 | Успех (в том числе пустой входной файл — с предупреждением) |
| 1 | Файл не найден, путь указывает на папку, нет прав на чтение |
| 2 | Нет прав на запись выходного файла |
| 3 | Битый JSON или неверная структура данных |

## 7. Аргументы CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию |
|----------|----------|-----|--------------|--------------|
| --input | -i | str | да | — |
| --output | -o | str | нет | data/output.txt |
| --mode | -m | str (process / analyze / stats) | нет | process |
| --verbose | -v | флаг | нет | False |
| --thickness | — | float | нет | None |
| --sauce | — | str | нет | None |
| --temperature | — | int | нет | None |
| --help | -h | — | — | — |

Фильтры --thickness, --sauce, --temperature работают в режимах process и analyze. Если не задан ни один фильтр, выводится предупреждение и данные возвращаются без изменений.

## 8. Запуск
тестов

PYTHONPATH=src python3 -m unittest discover tests -v

## 9. Автор

Selyanina Ekaterina, вариант 13 (Closure_3)

## 10. Логирование

В проекте используется модуль logging (файл src/recipescli/logger.py, функция setup_logging).
Логи пишутся одновременно в консоль и в файл data/app.log (режим дозаписи a).

Уровни:
- DEBUG — подробные шаги конвейера, аргументы, вызовы декораторов (видны только с -v)
- INFO — запуск, загрузка файла, сохранение, завершение
- WARNING — пустой файл, отсутствие фильтров
- ERROR — ошибки чтения/записи/формата

Флаг --verbose (-v) включает уровень DEBUG в консоли; без него в консоли видны только INFO, WARNING, ERROR. В файл data/app.log пишется всё независимо от -v.

## 11. Отладка

Багнутый скрипт для отладки: examples/buggy_recipes.py
Исправленный: examples/buggy_recipes_fixed.py
Отчёт об отладке (таблица по 7 багам): REPORT.md

Как запустить отладчик:
- В PyCharm: поставить точку останова (клик слева от номера строки), запустить Shift+F9 (Debug), шагать F8 (Step Over) / F7 (Step Into), смотреть переменные в окне Variables.
- Через pdb: python3 -m pdb examples/buggy_recipes.py, команды b <строка>, n, s, p <переменная>, c, q.

## 12. Профилирование

Профилирование через cProfile:
python3 examples/profile_run.py | tee examples/profile_cprofile.txt

Профилирование через timeit:
python3 examples/profile_timeit.py | tee examples/profile_timeit.txt

Результаты и рекомендации по оптимизации — в REPORT.md (раздел «Этап 3»).
