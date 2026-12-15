# ЗАДАЧА: счётчик

# Что надо сделать:
#   Написать счётчик. У него внутри лежит число, и с ним можно делать три вещи:
#
#   1. Создать новый счётчик — число внутри равно 0.
#   2. Прибавить к числу сколько-нибудь (add).
#   3. Сбросить число обратно на 0 (reset).
#   4. Посмотреть, какое сейчас число (c.value).
#
# Как это должно работать:
#   c = Counter()
#   c.add(5)
#   print(c.value)   -> 5
#   c.add(3)
#   print(c.value)   -> 8
#   c.reset()
#   print(c.value)   -> 0
#
# Что должно быть в коде:
#   - класс Counter
#   - внутри него три функции: __init__, add, reset
#   - в каждой первым стоит self, сам self в вызове не пишется
#   - число храни в self.value
#
# Проверка внизу файла уже написана — запусти python 01-counter.py,
# должно напечатать 8 и 0.


class Counter:
    def __init__(self):
        self.value = 0

    def add(self, n):
        self.value += n

    def reset(self):
        self.value = 0

c = Counter()
c.add(5)
c.add(3)
print(c.value)
c.reset()
print(c.value)
