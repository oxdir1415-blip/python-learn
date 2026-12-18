# ЗАДАЧА: отчёт по нескольким файлам
#
# Что надо сделать:
#   Класс StatsReport -- коробка, в которую складывают файлы,
#   а он считает общую сводку и умеет сохранить её в JSON.
#
# Как должно работать:
#   r = StatsReport()
#   r.add("a.txt")
#   r.add("b.txt")
#   print(r.totals())
#   -> {'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
#
#   r.add("nope.txt")            # такого файла нет
#   print(r.totals()["missing"]) -> 1
#   print(r.totals()["files"])   -> 3
#
#   r.save("report.json")        # записать totals() в JSON
#
# Что должно быть в коде:
#   - from textstats import FileStats
#   - class StatsReport
#   - __init__(self): self.files = []
#   - add(self, path): создать FileStats(path) и положить в self.files
#   - totals(self): вернуть словарь
#       files   -- сколько всего файлов в списке
#       missing -- сколько из них с ok == False
#       lines, words, chars -- суммы только по файлам с ok == True
#   - save(self, path="stats.json"): записать totals() в файл через json.dump
#       (ensure_ascii=False, indent=2)
#
# Подсказки:
#   - for f in self.files: у каждого f есть f.ok, f.lines, f.words, f.chars
#   - сумму удобно копить в переменных total_lines = 0 и т.д.
#   - len(self.files) -- сколько всего
#
# Проверка внизу файла -- запусти python stats.py из папки P2.
# Должно напечатать:
#   {'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
#   1
#   3
# и создать report.json


import json

from textstats import FileStats


class StatsReport:
    def __init__(self):
        self.files = []

    def add(self, path):
        f = FileStats(path)
        self.files.append(f)

    def totals(self):
        total_lines = 0
        total_words = 0
        total_chars = 0
        missing = 0
        for f in self.files:
            if not f.ok:
                missing += 1
            else:
                total_lines += f.lines
                total_words += f.words
                total_chars += f.chars
        return {
            'files': len(self.files),
            'missing': missing,
            'lines': total_lines,
            'words': total_words,
            'chars': total_chars
            }

    def save(self, path="stats.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.totals(), f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    r = StatsReport()
    r.add("a.txt")
    r.add("b.txt")
    r.add("nope.txt")
    print(r.totals())
    print(r.totals()["missing"])
    print(r.totals()["files"])
    r.save("report.json")
