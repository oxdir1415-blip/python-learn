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

def file_stats(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
            count1 = len(text.splitlines())
            count2 = len(text.split())
            count3 = len(text)
            return {"lines": count1, "words": count2, "chars": count3}
    except FileNotFoundError:
        return None
print(file_stats("a.txt"))
print(file_stats("нет_такого.txt"))

# ============================================================
# ЗАДАЧА: stats_to_json
# ============================================================
# Вход: путь к текстовому файлу + необязательный путь для результата
#   stats_to_json("a.txt")
#     экран: {'lines': 4, 'words': 4, 'chars': 28}
#     файл stats.json: {"lines": 4, "words": 4, "chars": 28}
#
#   stats_to_json("нет_такого.txt")
#     экран: файл не найден
#     stats.json при этом НЕ создаётся
#
# Что надо сделать:
#   1. вызвать file_stats(path), результат положить в переменную
#   2. если результат None -> напечатать "файл не найден" и выйти (return)
#   3. иначе открыть out на запись и записать словарь через json.dump
#      с ensure_ascii=False и indent=2
#   4. напечатать словарь
#
# Подсказки:
#   - сравнение с пустотой: if stats is None
#   - пустой return внутри if = просто выйти из функции, ничего не вернув
#   - json.dump(что, куда, ensure_ascii=False, indent=2)
#   - нужен import json (вверху файла он у тебя закомментирован)
#
# def stats_to_json(path, out="stats.json"):
#     ...твой код...
#
# stats_to_json("a.txt")
# stats_to_json("нет_такого.txt")
