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
def top_words(text, n):
    counts = count_words(text)
    sorted_items = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return sorted_items[:n]
