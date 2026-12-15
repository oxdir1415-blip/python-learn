# ЗАДАЧА: корзина
#
# Объект может содержать внутри другие объекты. Это называется композиция.
# Например, корзина -- это список товаров, и она умеет считать их общую сумму.
#
# Что надо сделать:
#   @dataclass
#   class Item:            (те же поля, что в 04-dataclass)
#       name: str
#       price: float
#       count: int = 1
#       def total(self): ...
#
#   class Cart:
#       def __init__(self):
#           self.items = []          # список товаров
#
#       def add(self, item):
#           ...                      # положить товар в список
#
#       def total(self):
#           ...                      # сумма total() всех товаров
#                                # подсказка: sum(...) и цикл или comprehension
#
# Как проверить:
#   c = Cart()
#   c.add(Item("Хлеб", 1.5, 2))
#   c.add(Item("Молоко", 2.0))
#   print(len(c.items))    -> 2
#   print(c.total())       -> 5.0
#
# Проверка внизу файла.


from dataclasses import dataclass


@dataclass
class Item:
    name: str
    price: float
    count: int=1
    def total(self):
        return self.price*self.count


class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)                  # положить товар в список

    def total(self):
        return sum(item.total() for item in self.items)



c = Cart()
c.add(Item("Хлеб", 1.5, 2))
c.add(Item("Молоко", 2.0))
print(len(c.items))
print(c.total())
