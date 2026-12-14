# Задача: первый класс

Класс — это чертёж объекта. Объект — то, что по нему сделали.
Внутри класса: атрибуты (данные) и методы (функции).

## Что надо

Написать класс `Counter` — счётчик.

```
c = Counter()      # новый счётчик, значение 0
c.add(5)
c.add(3)
print(c.value)     # 8
c.reset()
print(c.value)     # 0
```

## Структура

```python
class Counter:
    def __init__(self):
        ...          # здесь создаётся начальное значение

    def add(self, n):
        ...          # прибавить n

    def reset(self):
        ...          # вернуть к 0
```

## Что знать

- `__init__` — вызывается сам при `Counter()`, это конструктор.
- `self` — ссылка на сам объект; через `self.value` достаёшь его данные.
- `c.value` — атрибут, который заводится в `__init__` через `self.value = 0`.

## Проверка (внизу файла)

```python
c = Counter()
c.add(5)
c.add(3)
print(c.value)     # 8
c.reset()
print(c.value)     # 0
```

Потом: `python 01-counter.py` и `ruff check .`
