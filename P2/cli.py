# ЗАДАЧА: командная строка для StatsReport
#
# Что надо сделать:
#   Написать файл cli.py -- "пульт" для отчёта. Он принимает файлы из командной
#   строки, считает статистику через StatsReport и печатает итог.
#
# Как должно работать:
#   python cli.py a.txt b.txt
#       -> {'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
#   python cli.py a.txt nope.txt --json --out result.json
#       -> печатает итог (files 2, missing 1) и сохраняет его в result.json
#   python cli.py --version
#       -> stats 2.0
#   python cli.py --help
#       -> справка с описанием
#
# Что должно быть в коде:
#   - import argparse
#   - from stats import StatsReport
#   - parser = argparse.ArgumentParser(...)
#   - пути: "paths", nargs="+"
#   - флаг "--json", action="store_true"
#   - "--out", default="stats.json"
#   - "--version", action="version", version="stats 2.0"
#   - args = parser.parse_args()
#   - report = StatsReport()
#   - цикл по args.paths с report.add(...)
#   - print(report.totals())
#   - если args.json -- report.save(args.out)
#
# Всё это заверни в функцию main() и вызови её под guard:
#   if __name__ == "__main__":
#       main()
#
# Проверка:
#   python cli.py a.txt b.txt
#   python cli.py a.txt nope.txt --json --out result.json
#   python cli.py --version
#   ruff check .

import argparse

from stats import StatsReport


def main():
    parser = argparse.ArgumentParser(prog="stats", description="Статистика файлов")
    parser.add_argument("paths", nargs="+")          # один или больше путей
    parser.add_argument("--json", action="store_true")  # флаг-переключатель
    parser.add_argument("--out", default="stats.json")
    parser.add_argument("--version", action="version", version="stats 2.0")
    args = parser.parse_args()
    report = StatsReport()
    for p in args.paths:
        report.add(p)
    print(report.totals())
    if args.json:
        report.save(args.out)


if __name__ == "__main__":
    main()
