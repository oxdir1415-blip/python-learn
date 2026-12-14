# counter = 0
# for i in range(1, 101):
#     if i**2 % 10 == 4:
#         counter = counter + 1
#
# print(counter)
# maximum = int(input())
# for _ in range(4):
#     num = int(input())
#     if num > maximum:
#         maximum = num
#
# print(maximum * 2)
# prod = 1
# for i in range(-7, -3, 1):
#     if i < -5:
#         prod = prod * i
#
# print(prod)
# total = 0
# for i in range(1, 6):
#     total += i
#     print(total, end='')
# for hours in range(24):
#     for minutes in range(60):
#         for seconds in range(60):
#             print(hours, ':', minutes, ':', seconds)
# for i in range(2):
#     for j in range(3):
#         print('C' * i + '+' * j)
# for i in range(1, 3):
#     for j in range(1, 3):
#         print(i * '1' + j * '2')
#
#     print(i * '3')
# for i in range(2):
#     for j in range(2):
#         print('*', end='#')
#
#     for k in range(3):
#         print('%', end='&')
#
#     print()
# counter = 0
# for i in range(99, 102):
#     temp = i
#     while temp > 0:
#         counter += 1
#         temp //= 10
#
# print(counter)
# total = 0
# for n in range(1, 29):
#     for k in range(1, 30):
#         m = 365 - n - k
#         if 1 <= m <= 30:
#             total += 1
#             print('n =', n, 'k =', k, 'm =', m)
# print('Общее количество натуральных решений =', total)
# for a in range(1, 151):
#     for b in range(a, 151):
#         for c in range(b, 151):
#             for d in range(c, 151):
#                 total = a**5 + b**5 + c**5 + d**5
#                 e = round(total ** 0.2)
#                 if e <= 150 and e**5 == total:
#                     print(a + b + c + d + e)
# s = '01234567891011121314151617'
# for i in range(0, len(s), 5):
#     print(s[i], end='')
# from math import e
#
# a = ord("a")
# b = ord("A")
# c = ord("z")
# d = ord("Z")
# e = ord("6")
# f = ord("7")
# print(a, b, c, d, e, f)
# print(chr(ord('P')))
# print(ord(chr(128013)))
#
# numbers = [1, 3, 0, 2, 4]
#
# for i in numbers:
#     print(numbers[i], end=' ')
# numbers = [5, 3, 0, 1, 4]
#
# for i in numbers:
#     print(numbers[i], end=' ')
# numbers = [2, 10, 1, 3, 4]
#
# total = 1
# for i in numbers:
#     total = total * i
#
# print(total)
# def print_double(num):
#     num *= 2
#     print(num)
#
# num = 10
# print_double(num)
# print(num)
# def count_words(text):
#     words = text.lower().split()
#     counts = {}
#
#     for word in words:
#         counts[word] = counts.get(word, 0) + 1
#
#     return counts
# import json
#
#
# def count_words(text):
#     """Считает, сколько раз встречается каждое слово. Регистр и запятые не важны."""
#     words = text.lower().replace(',', '').split()
#     counts = {}
#     for w in words:
#         counts[w] = counts.get(w, 0) + 1
#     return counts
#
# def top_words(text, n):
#     """Топ-n самых частых слов: [(слово, количество), ...] по убыванию."""
#     counts = count_words(text)
#     sorted_items = sorted(counts.items(), key=lambda item: item[1], reverse=True)
#     return sorted_items[:n]
#
#
# def save_counts(text, path="counts.json"):
#     """Сохраняет счётчики слов в JSON-файл. Ничего не возвращает (None)."""
#     # 1. Считаем слова и КЛАДЁМ результат в переменную.
#     #    Просто count_words(text) без присваивания — посчитал и выбросил.
#     counts = count_words(text)
#
#     # 2. open(...) as f: — открыли файл, а with гарантирует закрытие,
#     #    когда блок закончится (даже если внутри случится ошибка).
#     #    'w'             — писать, файл создаётся заново (старое СТИРАЕТСЯ)
#     #    encoding=utf-8  — кириллица не превращается в кракозябры
#     with open(path, 'w', encoding='utf-8') as f:
#         # json.dump = «записать объект Python в файл как JSON-текст»
#         #   counts              — что пишем (словарь)
#         #   f                   — куда (тот открытый файл)
#         #   ensure_ascii=False  — русские буквы остаются буквами, а не \u043c\u0430
#         #   indent=2            — отступы 2 пробела, чтобы файл читался глазами
#         json.dump(counts, f, ensure_ascii=False, indent=2)
#
# def load_counts(path="counts.json"):
#     """Читает счётчики из JSON-файла и возвращает словарь."""
#     # 'r' — читать (это режим по умолчанию, можно не указывать).
#     # json.load — обратная операция: JSON-текст из файла -> объект Python (dict).
#     # return обязателен, иначе в место вызова вернётся None.
#     with open(path, 'r', encoding='utf-8') as f:
#         return json.load(f)
#
#
# # ---- ниже начинается исполнение ----
# # Строки выше только ОБЪЯВЛЯЮТ функции: до вызова они просто лежат и ждут.
# # Всё, что ниже, выполняется при запуске файла, сверху вниз.
#
# sample = "Мама мыла раму, мама мыла маму"
#
# print("1. Словарь:", count_words(sample))
# print("2. Топ-2:", top_words(sample, 2))
#
# save_counts(sample)                              # записали в counts.json
# print("3. Прочитали из файла:", load_counts())   # прочитали обратно тем же путём

# import json
#
# with open("example.json", "r") as json_file:
#     a = json.load(json_file)
# print(a.keys())

# def file_stats(path):
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             text = f.read()
#             count1 = len(text.splitlines())
#             count2 = len(text.split())
#             count3 = len(text)
#             return {"lines": count1, "words": count2, "chars": count3}
#     except FileNotFoundError:
#         return None
# # print(file_stats("a.txt"))
# # print(file_stats("нет_такого.txt"))
#
# # ---------- ЗАДАЧА: stats_to_json ----------
# #
# # Функция берёт текстовый файл, считает в нём строки, слова и символы
# # и сохраняет эти три числа в JSON-файл.
# #
# # Пример:
# #   stats_to_json("a.txt")
# #       печатает  {'lines': 4, 'words': 4, 'chars': 28}
# #       создаёт   stats.json с теми же числами
# #
# #   stats_to_json("нет_такого.txt")
# #       печатает  файл не найден
# #       stats.json НЕ создаёт
# #
# # Шаги:
# #   1. взять статистику из file_stats(path)
# #   2. если пришло None -- напечатать "файл не найден" и закончить
# #   3. если словарь -- записать его в файл out (по умолчанию "stats.json")
# #   4. напечатать словарь
# #
# # Понадобится: import json, json.dump(..., ensure_ascii=False, indent=2)
# #
# import json
#
#
# def stats_to_json(path, out="stats.json"):
#     stats = file_stats(path)
#     if stats is None:
#         print("Файл не найден")
#         return
#     with open(out, "w", encoding="utf-8") as f:
#         json.dump(stats, f, ensure_ascii=False, indent=2)
#     print(stats)
#
# # stats_to_json("a.txt")
# # stats_to_json("нет_такого.txt")
#
# # ---------- ЗАДАЧА: letter_counts ----------
# # (версия 2 -- если видишь эту строку, редактор читает файл с диска)
# #
# # ВХОД:  имя текстового файла
# # ВЫХОД: словарь {буква: сколько раз встречается}
# #        - буквы только строчные
# #        - пробелы, переводы строк, знаки препинания НЕ считаем
# #        - файла нет -> None
# #
# # В a.txt сейчас лежит:
# #   бурмалда
# #   анчоус
# #   полина
# #   женя
# #
# # Пример работы:
# #   print(sorted(letter_counts("a.txt").items()))
# #   [('а', 4), ('б', 1), ('д', 1), ('е', 1), ('ж', 1), ('и', 1), ('л', 2),
# #    ('м', 1), ('н', 3), ('о', 2), ('п', 1), ('р', 1), ('с', 1), ('у', 2),
# #    ('ч', 1), ('я', 1)]
# #
# #   print(letter_counts("нет.txt"))
# #   None
# #
# # Порядок ключей в словаре не важен, поэтому сверяем через sorted(...items()).
# #
# # Шаги:
# #   1. открыть файл и прочитать текст (как в file_stats)
# #   2. сделать все буквы строчными
# #   3. для каждой уникальной буквы записать в словарь: буква -> сколько раз
# #   4. вернуть словарь
# #
# # Что пригодится (бери только нужное, не обязательно всё):
# #   text.lower()           все буквы строчные
# #   set(text)              уникальные символы, каждый по разу
# #   ch.isalpha()           True, если ch -- буква, а не пробел/знак
# #   text.count(ch)         сколько раз ch встречается в text
# #   { ... for ... in ... } dict comprehension, см. notes/conspect.md раздел 6
# #
# # Можно сначала обычным циклом -- главное, чтобы результат сошёлся с примером.
#
# def letter_counts(path):
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             text = f.read()
#             text = text.lower()
#             return {ch: text.count(ch) for ch in text if ch.isalpha()}
#     except FileNotFoundError:
#         return None
#
# # print(sorted(letter_counts("a.txt").items()))
# # print(letter_counts("нет.txt"))
#
# # ---------- ЗАДАЧА: merge_stats ----------
# # (версия 1)
# #
# # ВХОД:  сколько угодно имён файлов: merge_stats("a.txt", "b.txt", ...)
# # ВЫХОД: словарь с суммарной статистикой:
# #        {"files": ?, "missing": ?, "lines": ?, "words": ?, "chars": ?}
# #        - files   -- сколько файлов реально прочитано
# #        - missing -- сколько файлов не нашлось
# #        - lines / words / chars -- суммы только по прочитанным
# #        - если ни один не найден: files=0, missing=сколько_передали, суммы 0
# #
# # Файлы, которые сейчас лежат рядом:
# #   a.txt -- 4 строки, 4 слова, 28 символов
# #   b.txt -- 2 строки, 3 слова, 13 символов
# #
# # Пример работы:
# #   print(merge_stats("a.txt", "b.txt"))
# #   {'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
# #
# #   print(merge_stats("a.txt", "нет.txt"))
# #   {'files': 1, 'missing': 1, 'lines': 4, 'words': 4, 'chars': 28}
# #
# #   print(merge_stats())
# #   {'files': 0, 'missing': 0, 'lines': 0, 'words': 0, 'chars': 0}
# #
# # Шаги:
# #   1. def merge_stats(*paths)
# #   2. завести счётчики: files, missing, lines, words, chars -- с нуля
# #   3. перебрать paths, для каждого вызвать уже готовую file_stats(path)
# #   4. file_stats вернула None -> missing +1
# #      вернула словарь        -> files +1 и прибавить её числа к счётчикам
# #   5. вернуть итоговый словарь (ключи как в примере)
# #
# # Что пригодится:
# #   for p in paths:        перебор кортежа
# #   stats is None          "файл не нашли"
# #   stats["lines"]         достать число из словаря
# #   +=                     прибавить к счётчику
#
# def merge_stats(*paths):
#     files = 0
#     missing = 0
#     lines = 0
#     words = 0
#     chars = 0
#     for n in paths:
#         stats = file_stats(n)
#         if stats is None:
#             missing+=1
#         else:
#             files+=1
#             lines += stats["lines"]
#             words += stats["words"]
#             chars += stats["chars"]
#     return {"files": files, "missing": missing, "lines": lines, "words": words, "chars": chars }
#
#
# print(merge_stats("a.txt", "b.txt"))
# print(merge_stats("a.txt", "нет.txt"))
# print(merge_stats())

# ---------- ЗАДАЧА: разбить на модули ----------
#
# Сейчас все функции лежат в одном main.py. Надо разделить на два файла.
#
# Шаги:
#   1. Создать рядом файл textstats.py
#   2. Перенести туда file_stats, merge_stats, stats_to_json
#      (import json тоже нужен там -- он нужен stats_to_json)
#      В main.py этих def больше быть не должно.
#   3. В main.py написать import textstats
#      и вызывать через точку:  textstats.merge_stats("a.txt", "b.txt")
#   4. Запустить python main.py -- вывод должен быть РОВНО такой же:
#        {'files': 2, 'missing': 0, 'lines': 6, 'words': 7, 'chars': 41}
#        {'files': 1, 'missing': 1, 'lines': 4, 'words': 4, 'chars': 28}
#        {'files': 0, 'missing': 0, 'lines': 0, 'words': 0, 'chars': 0}
#
# Проверка, что модуль собрался:
#   python -c "import textstats; print(textstats.merge_stats('a.txt'))"
#
# Теория: notes/conspect.md, раздел 10.
import textstats

if __name__ == "__main__":
    print(textstats.merge_stats("a.txt", "b.txt"))
    print(textstats.merge_stats("a.txt", "нет.txt"))
    print(textstats.merge_stats())

# ---------- ЗАДАЧА: точка входа ----------
#
# Сейчас main.py при импорте из другого файла сразу печатает результаты.
# Надо сделать так, чтобы программа запускалась только при прямом запуске.
#
# 1. Обернуть все вызовы внизу файла в блок:
#        if __name__ == "__main__":
#            ...
#    (внутри -- с отступом 4, сами вызовы ещё +4)
#
# 2. Проверить, что программа всё ещё работает:
#        python main.py
#      -- три строки, как раньше.
#
# 3. Проверить, что при импорте ничего не печатается:
#        python -c "import main"
#      -- пусто. Ни одной строки.
#
# Теория: notes/conspect.md, раздел 10, конец.

# ---------- ЗАДАЧА: ruff ----------
#
# ruff -- линтер: находит ошибки, мёртвый код и плохой стиль.
# Он же умеет форматировать код (как чёрный ящик, который всё выравнивает).
#
# Шаги в терминале (fish):
#   1. Активировать venv:
#        source .venv/bin/activate.fish
#      (в приглашении появится "(.venv)")
#
#   2. Поставить ruff внутрь venv:
#        python -m pip install ruff
#
#   3. Посмотреть, на что он ругается:
#        ruff check .
#      Ожидаемо: E501 (длинные строки), E302 (пустые строки между def),
#      F401 (импорт, который не используется).
#
#   4. Дать ему исправить то, что можно автоматически:
#        ruff check --fix .
#      Потом ещё раз ruff check . -- должно стать меньше.
#
#   5. Отформатировать:
#        ruff format .
#
#   6. Проверить, что программа не сломалась:
#        python main.py
#      -- те же три строки эталона.
#
# В конце: git add -A && git commit -m "Add ruff"
# И дописать в notes/conspect.md короткий раздел 11 про ruff.

# ---------- ЗАДАЧА: pytest ----------
#
# pytest -- фреймворк для автотестов. Ты пишешь функции-проверки,
# а он сам их находит и запускает.
#
# Идея: тест -- это обычная функция, которая вызывает твой код
# и сравнивает результат с ожидаемым через assert.
#
#   def test_something():
#       assert 2 + 2 == 4          # если True -- тест прошёл
#                                   # если False -- упал с AssertionError
#
# ШАГИ:
#   1. Поставить pytest в venv:
#        source .venv/bin/activate.fish
#        python -m pip install pytest
#
#   2. Создать папку tests и в ней файл test_textstats.py
#      (pytest сам находит файлы, чьё имя начинается с test_)
#
#   3. Написать в нём 4 теста:
#
#      test_file_stats_counts  -- file_stats("a.txt") возвращает
#                                 lines=4, words=4, chars=28
#                                 (сверять по ключам, не целиком)
#
#      test_missing_file       -- file_stats("нет.txt") is None
#
#      test_merge_two_files    -- merge_stats("a.txt", "b.txt") ==
#                                 {"files": 2, "missing": 0,
#                                  "lines": 6, "words": 7, "chars": 41}
#
#      test_merge_empty        -- merge_stats() == все нули
#
#      ВАЖНО: в тестах импорт такой:
#          import textstats
#      а вызовы -- textstats.merge_stats(...)
#
#   4. Запустить из папки проекта:
#        pytest -v
#      Ожидаемо: 4 passed.
#
#   5. Специально сломать один тест (поменять 28 на 27),
#      убедиться, что pytest показал FAILED и объяснил, что не сошлось.
#      Потом вернуть как было.
#
#   6. git add -A && git commit -m "Add tests"

# ---------- ЗАДАЧА: argparse ----------
#
# argparse -- стандартный модуль для разбора аргументов командной строки.
# Он сам читает sys.argv, проверяет ошибки и печатает --help.
#
#       import argparse
#
#   parser = argparse.ArgumentParser(description="Статистика файлов")
#   parser.add_argument("paths", nargs="+", help="файлы для подсчёта")
#   parser.add_argument("--json", action="store_true", help="сохранить в JSON")
#   parser.add_argument("--out", default="stats.json", help="имя JSON-файла")
#   args = parser.parse_args()
#
#   args.paths  -> список файлов
#   args.json   -> True/False
#   args.out    -> строка
#
# ШАГИ:
#   1. Создать файл stats.py (отдельная точка входа для CLI).
#
#   2. В нём: import argparse, import textstats
#
#   3. Описать парсер как выше (три аргумента).
#
#   4. Вся работа -- внутри if __name__ == "__main__":
#      - вызвать textstats.merge_stats(*args.paths)
#      - напечатать результат
#      - если args.json -- сохранить через textstats.stats_to_json(
#            args.paths[0], args.out)  только для первого файла
#
#   5. Проверить:
#        python stats.py a.txt b.txt
#        python stats.py a.txt b.txt --json
#        python stats.py a.txt b.txt --json --out my.json
#        python stats.py --help
#        python stats.py            # должно быть понятное сообщение об ошибке
#
#   6. Прогнать: ruff check stats.py

# ---------- ПРОЕКТ 1: CLI-утилита ----------
#
# Финал этапа "Инструменты". Надо оформить проект так, чтобы его
# можно было показать человеку, который никогда его не видел.
#
# 1. pyproject.toml в корне проекта, внутри:
#
#      [tool.ruff]
#      line-length = 100
#
#      [tool.ruff.lint]
#      select = ["E", "F", "I"]
#
#      [tool.pytest.ini_options]
#      testpaths = ["tests"]
#
#    После этого ruff начнёт проверять длину строк (E501),
#    порядок импортов (I) и пустые строки (E3).
#    Прогнать: ruff check . --fix  и  ruff format .
#
# 2. README.md в корне проекта. Внутри:
#      - что это (одна фраза)
#      - как запустить (команды)
#      - пример вывода
#      - как запустить тесты
#      - какие технологии (Python, argparse, pytest, ruff)
#
# 3. Добавить в stats.py аргумент --version:
# parser.add_argument("--version", action="version",version="stats 1.0")
#    Проверить: python stats.py --version
#
# 4. Проверить всё вместе:
# python stats.py a.txt b.txt
# python stats.py a.txt b.txt --json
# pytest -q
# ruff check .
#
# 5. git add -A && git commit -m "Project 1: CLI utility"
#    И запушить.

# ---------- ЗАДАЧА: первый класс ----------
#
# Класс -- это чертёж объекта. Объект -- то, что по нему сделали.
# Внутри класса: атрибуты (данные) и методы (функции).
#
# НАДО: написать класс Counter -- счётчик.
#
#   c = Counter()       -> новый счётчик, значение 0
#   c.add(5)            -> прибавить 5
#   c.add(3)            -> прибавить 3
#   print(c.value)      -> 8
#   c.reset()
#   print(c.value)      -> 0
#
# СТРУКТУРА:
#
#   class Counter:
#       def __init__(self):
#           ...           # здесь создаётся начальное значение
#
#       def add(self, n):
#           ...           # прибавить n к значению
#
#       def reset(self):
#           ...           # вернуть значение к 0
#
# ЧТО ЗНАТЬ:
#   __init__  -- вызывается сам при Counter(), это "конструктор"
#   self      -- ссылка на сам объект; через self.value достаёшь его данные
#   c.value   -- атрибут, который ты завёл в __init__ через self.value = 0
#
# ПРОВЕРКА (внизу файла):
#   c = Counter()
#   c.add(5)
#   c.add(3)
#   print(c.value)      # 8
#   c.reset()
#   print(c.value)      # 0
#
# ПОТОМ: python main.py (или отдельный файл) и ruff check .
