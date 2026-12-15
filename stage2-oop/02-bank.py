# ЗАДАЧА: банковский счёт
#
# Что надо сделать:
#   Класс Account -- счёт человека. У него есть владелец и деньги.
#
#   a = Account("Женя")          # владелец "Женя", денег 0
#   a.deposit(100)               # положить 100 -> стало 100
#   a.withdraw(30)               # снять 30  -> стало 70
#   print(a.balance)             # 70
#   a.withdraw(500)              # снять нельзя, денег не хватает
#                                # напечатать "недостаточно средств", баланс не меняется
#
#   b = Account("Мама", 1000)    # начальный баланс можно задать сразу
#   print(b.balance)             # 1000
#
# Что должно быть в коде:
#   - class Account
#   - __init__(self, owner, balance=0)  сохраняет self.owner и self.balance
#   - deposit(self, amount)
#   - withdraw(self, amount): если денег меньше, чем amount -- печатает
#     "недостаточно средств" и ничего не меняет
#
# Проверка внизу файла -- запусти python 02-bank.py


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

a = Account("Женя")
a.deposit(100)
a.withdraw(30)
print(a.balance)
a.withdraw(500)
b = Account("Мама", 1000)
print(b.balance)
