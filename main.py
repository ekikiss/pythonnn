#!/usr/bin/env python3
"""CLI-утилита для обработки списка ингредиентов (вариант Closure_3)."""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from recipescli.factories import create_slicer, create_marinator, create_heater
from recipescli.analyzers import Recipe
from recipescli.pipeline import CookingPipeline

def write_log(message: str, level: str = "INFO") -> None:
    """Пишет строку в data/app.log с временной меткой."""
    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log_path.open("a", encoding="utf-8") as f:
        f.write(f"[{ts}] [{level}] {message}\n")

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Обработка списка ингредиентов: нарезка, маринование, нагревание."
    )
    parser.add_argument("-i", "--input", required=True, help="Путь к входному файлу (.txt или .json)")
    parser.add_argument("-o", "--output", default="data/output.txt", help="Путь к выходному файлу")
    parser.add_argument(
        "-m", "--mode", choices=["process", "analyze", "stats"], default="process",
        help="Режим: process / analyze / stats"
    )
    parser.add_argument("--thickness", type=float, default=None, help="Толщина нарезки (мм)")
    parser.add_argument("--sauce", type=str, default=None, help="Соус для маринования")
    parser.add_argument("--temperature", type=int, default=None, help="Температура нагрева (°C)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    return parser.parse_args(argv)

def load_data(path: Path):
    if not path.exists():
        msg = f"Файл не найден: {path}"
        print(f"Ошибка: {msg}", file=sys.stderr)
        write_log(msg, "ERROR")
        return None, 1
    if path.is_dir():
        msg = f"Путь указывает на папку, а не на файл: {path}"
        print(f"Ошибка: {msg}", file=sys.stderr)
        write_log(msg, "ERROR")
        return None, 1
    try:
        text = path.read_text(encoding="utf-8").strip()
    except PermissionError:
        msg = f"Нет прав на чтение: {path}"
        print(f"Ошибка: {msg}", file=sys.stderr)
        write_log(msg, "ERROR")
        return None, 1
    if not text:
        msg = f"Файл пустой: {path}"
        print(f"Предупреждение: {msg}", file=sys.stderr)
        write_log(msg, "WARNING")
        return [], 0
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(text)
            if not isinstance(data, list):
                raise ValueError("Ожидается список")
            write_log(f"Загружен файл: {path} ({len(data)} элементов)")
            return [str(x) for x in data], 0
        except (json.JSONDecodeError, ValueError) as e:
            msg = f"Ошибка формата JSON: {e}"
            print(f"Ошибка: {msg}", file=sys.stderr)
            write_log(msg, "ERROR")
            return None, 3
    data = [line.strip() for line in text.splitlines() if line.strip()]
    write_log(f"Загружен файл: {path} ({len(data)} элементов)")
    return data, 0

def save_data(path: Path, data):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(data) + "\n", encoding="utf-8")
        write_log(f"Результат сохранён: {path}")
        return 0
    except PermissionError:
        msg = f"Нет прав на запись в {path}"
        print(f"Ошибка: {msg}", file=sys.stderr)
        write_log(msg, "ERROR")
        return 2
    except OSError as e:
        msg = f"Ошибка записи: {e}"
        print(f"Ошибка: {msg}", file=sys.stderr)
        write_log(msg, "ERROR")
        return 2

def build_operations(args):
    ops = []
    if args.thickness is not None:
        ops.append(create_slicer(args.thickness))
    if args.sauce is not None:
        ops.append(create_marinator(args.sauce))
    if args.temperature is not None:
        ops.append(create_heater(args.temperature))
    return ops


def mode_process(data, args):
    ops = build_operations(args)
    if not ops:
        print("Фильтры не заданы — возвращаю исходные данные")
        write_log("Фильтры не заданы — данные без изменений", "WARNING")
        return data
    pipeline = CookingPipeline(ops)
    result = pipeline.process(data)
    for op in ops:
        op_name = getattr(op, "name", getattr(op, "__name__", str(op)))
        write_log(f"Применён фильтр: {op_name}, элементов после: {len(result)}")
    return result

def mode_analyze(data, args):
    recipe = Recipe(data)
    ops = build_operations(args)
    for op in ops:
        recipe(op)
        op_name = getattr(op, "name", getattr(op, "__name__", str(op)))
        write_log(f"Анализатор: применена операция {op_name}, размер: {len(recipe)}")
    print(f"Размер: {len(recipe)}")
    print(f"История: {recipe.history()}")
    print(str(recipe))
    return recipe._ingredients

def mode_stats(data, args):
    print(f"Количество: {len(data)}")
    print(f"Уникальные: {len(set(data))}")
    if data:
        print(f"Первый: {data[0]}")
        print(f"Последний: {data[-1]}")
    write_log(f"Статистика: элементов={len(data)}, уникальных={len(set(data))}")
    return data

def main(argv=None):
    args = parse_args(argv)
    write_log(f"Запуск. Режим: {args.mode}")
    write_log(f"Аргументы: {args}")
    data, code = load_data(Path(args.input))
    if code != 0:
        return code
    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)
    if args.mode != "stats":
        code = save_data(Path(args.output), result)
        if code != 0:
            return code
    write_log(f"Завершено. Элементов: {len(result)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())