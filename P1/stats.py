import argparse

import textstats


def main() -> None:
    parser = argparse.ArgumentParser(description="Статистика файлов")
    parser.add_argument("paths", nargs="+", help="файлы для подсчёта")
    parser.add_argument("--json", action="store_true", help="сохранить в JSON")
    parser.add_argument("--out", default="stats.json", help="имя JSON-файла")
    parser.add_argument("--version", action="version",version="stats 1.0")
    args = parser.parse_args()

    result = textstats.merge_stats(*args.paths)
    print(result)

    if args.json:
        textstats.save_json(result, args.out)


if __name__ == "__main__":
    main()
