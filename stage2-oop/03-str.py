# ЗАДАЧА: красивый вывод объекта
#
# Сейчас если написать:
#     a = Account("Женя", 70)
#     print(a)
# то напечатается что-то вроде <__main__.Account object at 0x7f...>.
# Это бесполезно.
#
# Что надо сделать:
#   Добавить в класс метод __str__, который возвращает строку вида:
#       "Женя: 70"
#   Тогда print(a) напечатает именно её.
#
# Как проверить:
#   a = Account("Женя", 70)
#   print(a)            -> Женя: 70
#   print(str(a))       -> Женя: 70
#
# Что знать:
#   - __str__ вызывается сам, когда объект печатают через print()
#   - он ОБЯЗАН вернуть строку через return (print внутри не подходит)
#   - строку удобно собирать через f-строку: f"{self.owner}: {self.balance}"
#
# Возьми класс Account отсюда же (скопируй из 02-bank.py) и допиши __str__.
# Внизу -- проверка.


class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if self.balance<amount:
            print('недостаточно средств')
        else:
            self.balance -= amount
    def __str__(self):
        return f'{self.owner}: {self.balance}'

a = Account("Женя", 70)
print(a)
print(str(a))
