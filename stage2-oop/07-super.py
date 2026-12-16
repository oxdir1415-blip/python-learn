# ЗАДАЧА: свой __init__ у ребёнка
#
# Нужен класс Dog, у которого кроме имени есть порода.
# Имя должно сохраняться родителем, порода -- самим Dog.
#
# Что надо сделать:
#
#   class Animal:
#       def __init__(self, name):
#           self.name = name
#
#       def speak(self):
#           return "..."
#
#   class Dog(Animal):
#       def __init__(self, name, breed):
#           ...                  # 1) пусть родитель сохранит name
#                                # 2) сохрани self.breed = breed
#
#       def speak(self):
#           ...                  # верни "Шарик (овчарка): гав"
#                                # f-строка: имя, в скобках порода, ": гав"
#
# Проверка внизу:
#   d = Dog("Шарик", "овчарка")
#   print(d.name)        -> Шарик
#   print(d.breed)       -> овчарка
#   print(d.speak())     -> Шарик (овчарка): гав
#   print(isinstance(d, Animal))  -> True
#
# Что знать:
#   - в ребёнке свой __init__ отменяет автоматический вызов родительского
#   - super().__init__(name) -- вызвать родительский __init__
#   - после этого добавляешь свои поля через self.что_угодно
#
# Проверка внизу файла -- запусти python 07-super.py


class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return '...'
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
    def speak(self):
        return f"{self.name} ({self.breed}): гав"

d = Dog("Шарик", "овчарка")
print(d.name)
print(d.breed)
print(d.speak())
print(isinstance(d, Animal))
