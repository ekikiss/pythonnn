#!/usr/bin/env python3
"""CLI-утилита для обработки списка ингредиентов (вариант Closure_3)."""
import argparse
import json
import sys
from pathlib import Path
from recipescli import setup_logging
from recipescli.factories import create_slicer, create_marinator, create_heater
from recipescli.analyzers import Recipe
from recipescli.pipeline import CookingPipeline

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
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод (DEBUG)")
    return parser.parse_args(argv)

def load_data(path: Path, logger):
    if not path.exists():
        logger.error(f"Файл не найден: {path}")
        return None, 1
    if path.is_dir():
        logger.error(f"Путь указывает на папку: {path}")
        return None, 1
    try:
        text = path.read_text(encoding="utf-8").strip()
    except PermissionError:
        logger.error(f"Нет прав на чтение: {path}")
        return None, 1
    if not text:
        logger.warning(f"Файл пустой: {path}")
        return [], 0
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(text)
            if not isinstance(data, list):
                raise ValueError("Ожидается список")
            logger.info(f"Загружен файл: {path} ({len(data)} элементов)")
            return [str(x) for x in data], 0
        except (json.JSONDecodeError, ValueError) as e:
            logger.error(f"Ошибка формата JSON: {e}")
            return None, 3
    data = [line.strip() for line in text.splitlines() if line.strip()]
    logger.info(f"Загружен файл: {path} ({len(data)} элементов)")
    return data, 0

def save_data(path: Path, data, logger):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(data) + "\n", encoding="utf-8")
        logger.info(f"Результат сохранён: {path}")
        return 0
    except PermissionError:
        logger.error(f"Нет прав на запись: {path}")
        return 2
    except OSError as e:
        logger.error(f"Ошибка записи: {e}")
        return 2

def build_operations(args, logger):
    ops = []
    if args.thickness is not None:
        ops.append(create_slicer(args.thickness))
    if args.sauce is not None:
        ops.append(create_marinator(args.sauce))
    if args.temperature is not None:
        ops.append(create_heater(args.temperature))
    return ops

def mode_process(data, args, logger):
    ops = build_operations(args, logger)
    if not ops:
        logger.warning("Фильтры не заданы - данные без изменений")
        return data
    pipeline = CookingPipeline(ops)
    result = pipeline.process(data)
    for op in ops:
        op_name = getattr(op, "name", getattr(op, "__name__", str(op)))
        logger.debug(f"Применён фильтр: {op_name}, элементов: {len(result)}")
    return result

def mode_analyze(data, args, logger):
    recipe = Recipe(data)
    for op in build_operations(args, logger):
        recipe(op)
        op_name = getattr(op, "name", getattr(op, "__name__", str(op)))
        logger.debug(f"Анализатор: операция {op_name}, размер: {len(recipe)}")
    logger.info(f"Размер: {len(recipe)}")
    logger.info(f"История: {recipe.history()}")
    logger.info(str(recipe))
    return recipe._ingredients

def mode_stats(data, args, logger):
    logger.info(f"Количество:{len(data)}")
    logger.info(f"Уникальные: {len(set(data))}")
    if data:
        logger.info(f"Первый: {data[0]}")
        logger.info(f"Последний: {data[-1]}")
    return data

def main(argv=None):
    args = parse_args(argv)
    logger = setup_logging(Path("data/app.log"), verbose=args.verbose)
    logger.info("Запуск. Режим: %s", args.mode)
    logger.debug("Аргументы: %s", args)
    data, code = load_data(Path(args.input), logger)
    if code != 0:
        return code
    if args.mode == "process":
        result = mode_process(data, args, logger)
    elif args.mode == "analyze":
        result = mode_analyze(data, args, logger)
    else:
        result = mode_stats(data, args, logger)
    if args.mode != "stats":
        code = save_data(Path(args.output), result, logger)
        if code != 0:
            return code
    logger.info(f"Завершено. Элементов: {len(result)}")
    return 0
if __name__ == "__main__":
    sys.exit(main())
