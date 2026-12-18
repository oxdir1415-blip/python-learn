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


from textstats import FileStats


class StatsReport:
    ...твой код...


r = StatsReport()
r.add("a.txt")
r.add("b.txt")
print(r.totals())
r.add("nope.txt")
print(r.totals()["missing"])
print(r.totals()["files"])
r.save("report.json")
