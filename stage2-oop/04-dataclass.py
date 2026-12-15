# ЗАДАЧА: dataclass
#
# В классе обычно много скучного кода: __init__ с присваиванием полей,
# __repr__ для print, __eq__ для сравнения. dataclass пишет это за тебя.
#
# Пример:
#   from dataclasses import dataclass
#
#   @dataclass
#   class Point:
#       x: int
#       y: int
#
#   p = Point(3, 4)        # __init__ уже есть
#   print(p)               # Point(x=3, y=4)  -- __repr__ уже есть
#   print(p == Point(3, 4))  # True            -- __eq__ уже есть
#
# Что надо сделать:
#   Переписать товар через @dataclass:
#
#   @dataclass
#   class Item:
#       name: str
#       price: float
#       count: int = 1
#
#   и добавить метод total(self) -- возвращает price * count.
#
# Проверка внизу:
#   i = Item("Хлеб", 1.5, 2)
#   print(i)             -> Item(name='Хлеб', price=1.5, count=2)
#   print(i.total())     -> 3.0
#   print(i == Item("Хлеб", 1.5, 2))   -> True


from dataclasses import dataclass


@dataclass
class Item:
    name : str
    price : float
    count : int = 1
    def total(self):
        return self.price*self.count


i = Item("Хлеб", 1.5, 2)
print(i)
print(i.total())
print(i == Item("Хлеб", 1.5, 2))
