# ЗАДАЧА (П2, шаг 1): класс FileStats -- статистика одного файла
#
# Что надо сделать:
#   Класс FileStats. Создаёшь его с путём к файлу, и он сразу читает файл
#   и считает строки, слова и символы.
#
#   f = FileStats("a.txt")   -- читает a.txt
#
#   У объекта должны быть поля:
#       f.path    -- путь, который передали ("a.txt")
#       f.ok      -- True, если файл прочитался, False, если файла нет
#       f.lines   -- сколько строк
#       f.words   -- сколько слов
#       f.chars   -- сколько символов
#
#   Если файла нет:
#       f.ok = False, а lines, words, chars = 0
#       (try/except FileNotFoundError -- ты так уже делал в П1)
#
#   Метод to_dict(self):
#       возвращает словарь {"lines": ..., "words": ..., "chars": ...}
#
#   Метод __str__(self):
#       возвращает строку вида "a.txt: 4 строк, 4 слов, 28 символов"
#
# Как посчитать строки/слова/символы -- смотри P1/textstats.py, функция file_stats.
# Там же help, но код не копируй вслепую: перепиши так, чтобы числа лежали
# в self.lines, self.words, self.chars.
#
# Как проверить (запусти python textstats.py):
#   f = FileStats("a.txt")
#   print(f.ok)          -> True
#   print(f.to_dict())   -> {'lines': 4, 'words': 4, 'chars': 28}
#   print(f)             -> a.txt: 4 строк, 4 слов, 28 символов
#   m = FileStats("нет.txt")
#   print(m.ok)          -> False
#   print(m.to_dict())   -> {'lines': 0, 'words': 0, 'chars': 0}


class FileStats:
    ...твой код...


f = FileStats("a.txt")
print(f.ok)
print(f.to_dict())
print(f)
m = FileStats("нет.txt")
print(m.ok)
print(m.to_dict())
