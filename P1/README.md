# Статистика файлов

CLI-утилита: считает строки, слова и символы в текстовых файлах.
Умеет сохранять результат в JSON (`--json`, `--out`).

## Запуск

```bash
python stats.py a.txt b.txt
python stats.py a.txt b.txt --json
python stats.py a.txt b.txt --json --out result.json
python stats.py --version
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
