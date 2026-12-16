# ЗАДАЧА: животные с общим поведением
#
# Бывает, что несколько классов очень похожи: у всех есть имя и метод speak,
# но speak звучит по-разному. Общий код не хочется копировать.
# Для этого один класс делают "родителем", а другие -- "детьми".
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
#   class Dog(Animal):          # Dog -- наследник Animal, всё её получает
#       def speak(self):
#           return f"{self.name}: гав"    # переопределяет speak
#
#   class Cat(Animal):
#       def speak(self):
#           return f"{self.name}: мяу"
#
#   class Puppy(Dog):           # наследник Dog, значит и Animal
#       ...                     # speak наследуется от Dog, ничего писать не надо
#
# Проверка внизу файла:
#   a = Animal("Зверь")
#   print(a.speak())      -> ...
#   d = Dog("Шарик")
#   print(d.speak())      -> Шарик: гав
#   c = Cat("Мурка")
#   print(c.speak())      -> Мурка: мяу
#   p = Puppy("Тузик")
#   print(p.speak())      -> Тузик: гав
#   print(isinstance(p, Animal))  -> True
#
# Что знать:
#   - class Dog(Animal): -- в скобках родитель; Dog получает все его методы и __init__
#   - если у Dog свой __init__ не написан, берётся __init__ родителя
#     (поэтому d = Dog("Шарик") работает и сохраняет self.name)
#   - метод с тем же именем в ребёнке заменяет родительский (переопределение)
#   - isinstance(объект, Класс) -- True, если объект этого класса или его наследник
#
# Проверка внизу файла -- запусти python 06-animals.py


class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return f"{self.name}: гав"


class Cat(Animal):
    def speak(self):
        return f"{self.name}: мяу"


class Puppy(Dog):
    pass


a = Animal("Зверь")
print(a.speak())
d = Dog("Шарик")
print(d.speak())
c = Cat("Мурка")
print(c.speak())
p = Puppy("Тузик")
print(p.speak())
print(isinstance(p, Animal))
