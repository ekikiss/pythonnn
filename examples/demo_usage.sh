#!/usr/bin/env bash
# Примеры запуска recipes-cli

PYTHONPATH=src python3 main.py --help
PYTHONPATH=src python3 main.py -i data/input.txt -m process --thickness 5 -v
PYTHONPATH=src python3 main.py -i data/input.txt -o data/output.txt \
    -m process --thickness 5 --sauce "соевый соус" --temperature 180 -v
PYTHONPATH=src python3 main.py -i data/input.txt -m analyze --thickness 5
PYTHONPATH=src python3 main.py -i data/input.txt -m stats
PYTHONPATH=src python3 main.py -i data/input.txt -m process
