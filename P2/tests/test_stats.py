# ЗАДАЧА: тесты для П2
#
# Тесты проверяют твои классы FileStats (файл textstats.py)
# и StatsReport (файл stats.py). Запускать будешь из папки P2.
#
# Что написать -- 5 функций-проверок:
#
# 1. test_file_stats_counts
#    Создай FileStats("a.txt"). Проверь:
#      - f.ok равно True
#      - в f.lines 4, в f.words 4, в f.chars 28
#    (сравнивай поля, а не весь объект)
#
# 2. test_missing_file
#    Создай FileStats("нет.txt"). Проверь:
#      - f.ok равно False
#      - f.to_dict() == {'lines': 0, 'words': 0, 'chars': 0}
#
# 3. test_report_two_files
#    Создай StatsReport, добавь "a.txt" и "b.txt".
#    Проверь, что totals() ==
#      {'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
#
# 4. test_report_empty
#    Создай пустой StatsReport (ничего не добавляй).
#    Проверь, что totals() ==
#      {'files': 0, 'missing': 0, 'lines': 0, 'words': 0, 'chars': 0}
#
# 5. test_report_missing
#    Создай StatsReport, добавь "a.txt" и "нет.txt".
#    Проверь, что totals() ==
#      {'files': 2, 'missing': 1, 'lines': 4, 'words': 4, 'chars': 28}
#
# Импорты в начале файла:
#   import textstats
#   from stats import StatsReport
#
# Проверка:
#   cd ~/Обучение/PY_learn/P2
#   pytest -q          -> должно быть 5 passed
#   ruff check .       -> All checks passed
#
# Потом специально сломай один тест (поменяй 28 на 27), запусти pytest,
# посмотри FAILED и верни как было.
import textstats
from stats import StatsReport


def test_file_stats_counts():
    f = textstats.FileStats("a.txt")
    assert f.ok
    assert f.lines == 4
    assert f.words == 4
    assert f.chars == 28


def test_missing_file():
    f = textstats.FileStats("нет.txt")
    assert not f.ok
    assert f.to_dict() == {"lines": 0, "words": 0, "chars": 0}


def test_report_two_files():
    r = StatsReport()
    r.add("a.txt")
    r.add("b.txt")
    assert r.totals() == {"files": 2, "missing": 0, "lines": 6, "words": 7, "chars": 41}


def test_report_empty():
    r = StatsReport()
    assert r.totals() == {"files": 0, "missing": 0, "lines": 0, "words": 0, "chars": 0}


def test_report_missing():
    r = StatsReport()
    r.add("a.txt")
    r.add("нет.txt")
    assert r.totals() == {"files": 2, "missing": 1, "lines": 4, "words": 4, "chars": 28}
