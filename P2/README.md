# Статистика файлов (версия на классах)

CLI-утилита: считает строки, слова и символы в текстовых файлах.
Вторая версия проекта — та же логика, но собрана на классах (`FileStats`, `StatsReport`).
Умеет сохранять результат в JSON (`--json`, `--out`).

## Запуск

```bash
python cli.py a.txt b.txt
python cli.py a.txt b.txt --json
python cli.py a.txt nope.txt --json --out result.json
python cli.py --version
```

Пример вывода:

```
{'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
```

## Тесты и линтер

```bash
pytest -q
ruff check .
```

## Стек

Python, argparse, pytest, ruff
