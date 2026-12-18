# Конспект по Python

Живой файл. После каждой пройденной темы сюда дописывается новый раздел —
коротко, только то, что реально нужно вспомнить. Сверху вниз = от простого к сложному.

Оглавление:
1. Функции
2. Словари
3. Файлы и `with`
4. Исключения `try/except`
5. JSON
6. Comprehension
7. Git и GitHub
8. Виртуальное окружение (venv) и fish

---

## 1. Функции

```python
def имя(параметр, другой=значение_по_умолчанию):
    """Строка документации — что делает функция."""
    return результат
```

- `def` — **объявление**. Пока функцию не вызвали, тело не выполняется.
- Просто `имя(args)` без `def` — это **вызов**. Если функции нет → `NameError`.
- `return` выходит из функции **сразу**. Код после него не выполняется,
  а `return` внутри цикла прерывает цикл на первой же итерации.
- `print` печатает, `return` отдаёт значение в место вызова. Это разные вещи.
- Функция без `return` возвращает `None`.
- Порядок как в математике: `f(x)` — `x` это **аргумент** (то, что передали),
  параметр — это имя внутри `def`.
- Переменные внутри функции — локальные, снаружи их не видно.

### Значение по умолчанию — ловушка

```python
def add_item(item, basket=[]):  # ПЛОХО
    basket.append(item)
    return basket
```

Значение по умолчанию создаётся **один раз**, при объявлении функции,
и живёт всё время работы программы. Поэтому `basket` будет накапливать
элементы между вызовами. Посмотреть, что там лежит: `add_item.__defaults__`.

Правильно:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

Почему работает: `None` — неизменяемый, а новый список создаётся
**при каждом вызове**, внутри тела.

---

## 2. Словари

```python
d = {"кот": 2, "пёс": 1}  # создание
d["мышь"] = 5  # добавить / перезаписать
d["кот"]  # 2; если ключа нет -> KeyError
d.get("кот")  # 2; если ключа нет -> None (без ошибки)
d.get("слон", 0)  # 0; свой дефолт вместо None
"кот" in d  # True
len(d)  # сколько пар
d.keys() / d.values() / d.items()  # ключи / значения / пары (ключ, значение)
del d["кот"]  # удалить пару
d.pop("кот", None)  # удалить и вернуть значение
```

Основные операции: ключ → значение, поиск по ключу быстрый
(словарь внутри устроен как хеш-таблица).

### Счётчик — самый частый паттерн

```python
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
```

Читается: «достань текущее значение, а если его нет — считай нулём, прибавь 1, положи обратно».

### Сортировка словаря

```python
sorted(d.items(), key=lambda item: item[1], reverse=True)
```

- `d.items()` даёт пары `(ключ, значение)`.
- `key=` — по какому признаку сравнивать. `item` — одна пара, `item[0]` ключ, `item[1]` значение.
- `reverse=True` — по убыванию.
- Результат — **список кортежей**: `[('мама', 2), ('мыла', 2)]`.
- `[:n]` — срез, взять первые n.

`lambda` — безымянная функция в одну строку: `lambda item: item[1]`
то же самое, что `def f(item): return item[1]`.

---

## 3. Файлы и `with`

```python
with open(path, "r", encoding="utf-8") as f:
    text = f.read()
```

- `open(path, режим, encoding=...)` открывает файл и возвращает файловый объект.
- **`as f` обязателен**, если дальше используешь `f`. Без него `NameError: name 'f' is not defined`.
- `with` = «открой и гарантированно закрой», даже если внутри случится ошибка.
  Руками `f.close()` писать не надо.
- `encoding="utf-8"` — чтобы русские буквы не превращались в кракозябры.
  В названии **дефис**: `utf-8`. Напишешь `utf=8` → `LookupError: unknown encoding`.

### Режимы

| режим | что делает |
|-------|------------|
| `"r"` | читать (по умолчанию) |
| `"w"` | писать, файл **обнуляется** при каждом открытии |
| `"a"` | дописывать в конец |

`"w"` дважды подряд = останется только то, что записали последним.

### Методы чтения

```python
f.read()            # весь файл одной строкой
f.readline()        # одна строка
f.readlines()       # список строк
for line in f:      # построчно, без загрузки всего файла
```

### Подсчёт статистики текста

| что считаем | как |
|-------------|-----|
| строки | `len(text.splitlines())` — режет по `\n` |
| слова | `len(text.split())` — режет по любым пробелам/переносам |
| символы | `len(text)` — вообще все символы, включая `\n` |

`len()` считает элементы того, что ему дали: у строки — символы, у списка — элементы.

---

## 4. Исключения `try/except`

```python
try:
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    return None
```

Читается: «попробуй сделать это, а если файла нет — не падай, сделай вот так».

- `try:` и `except ...:` пишутся на одном уровне, тело каждого — с отступом +4.
- Ловить лучше конкретную ошибку (`FileNotFoundError`), а не всё подряд.
- Важно: если файл **существует, но пустой**, `except` НЕ сработает —
  ошибки нет, просто пустая строка. Пустой файл → нули, а не `None`.

Частые ошибки: `FileNotFoundError`, `KeyError`, `ValueError`, `IndexError`, `NameError`.

---

## 5. JSON

Текстовый формат для хранения данных. Это **не** Python, а отдельный язык,
поэтому типы переводятся туда и обратно.

| Python | JSON |
|--------|------|
| `dict` | `{...}` |
| `list` / `tuple` | `[...]` |
| `str` | `"..."` (только двойные кавычки) |
| `int` / `float` | число |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

Правила: ключ — **только строка**; комментариев нет; `set`, `datetime`,
объекты своих классов не сохраняются.

```python
import json

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)
```

- `json.dump` / `json.load` работают **с открытым файлом**.
  (`json.dumps` / `json.loads` — то же, но со строкой.)
- `ensure_ascii=False` — русские буквы остаются буквами, а не `\u043c`.
- `indent=2` — отступы, чтобы файл читался глазами.
- Ключ-число при сохранении станет строкой.

---

## 6. Comprehension

Короткая запись цикла, который что-то собирает. Читается справа налево.

```python
[n * n for n in range(5)]  # [0, 1, 4, 9, 16]      список
{n: n * n for n in range(5)}  # {0: 0, 1: 1, ...}     словарь
{n * n for n in range(5)}  # {0, 1, 4, 9, 16}      множество
[n for n in range(10) if n % 2 == 0]  # с условием: только чётные
```

Шаблон: `[что_положить for элемент in набор if условие]`
Словарь: `{ключ: значение for элемент in набор if условие}`

Это **выражение**, поэтому его можно сразу вернуть из функции,
без промежуточной переменной и без `append`.

### Счётчик через comprehension (задача letter_counts)

```python
return {ch: text.count(ch) for ch in text if ch.isalpha()}
```

Разбор слева направо:
- `ch` — **ключ**, буква из текста (переменная цикла, а не строка в кавычках);
- `text.count(ch)` — **значение**, сколько раз буква встречается;
- `for ch in text` — откуда берём буквы;
- `if ch.isalpha()` — фильтр: пробелы, `\n`, запятые и цифры отбрасываются.

Главная ловушка: если в левой части написать `{"a.txt": ...}` —
это литерал, ключ всегда один и тот же, словарь перезапишется сам собой
и останется **одна** пара. Ключом должна быть переменная цикла.

Порядок ключей в словаре не гарантирован, поэтому сверять результат
удобно так: `sorted(result.items())`.

---

## 7. Git и GitHub

```bash
git status                 # что изменено
git add .                  # проиндексировать всё (точка = текущая папка)
git add main.py            # или конкретный файл
git commit -m "текст"      # зафиксировать
git push                   # отправить на GitHub
git log --oneline          # история коммитов
git diff                   # что именно поменялось, построчно
```

- `git add` **без аргумента** ничего не индексирует — нужен файл или `.`
- Файл `.gitignore` — список того, что git не должен замечать:
  `.venv/`, `.directory`, `counts.json`, `stats.json`
- Скрытые файлы начинаются с точки: `.Conspect.txt` — скрытый, `Conspect.txt` — нет.
- Ветка называется `main` (переименование: `git branch -m main`).

### Первый раз в новой папке

```bash
git init
git remote add origin git@github.com:oxdir1415-blip/python-learn.git
git add .
git commit -m "первый коммит"
git push -u origin main
```

SSH-ключ лежит в `~/.ssh/id_ed25519`, проверка связи: `ssh -T git@github.com`
должна ответить `Hi oxdir1415-blip! You've successfully authenticated`.

Репозиторий: https://github.com/oxdir1415-blip/python-learn

---

## 8. Виртуальное окружение и fish

```bash
python3 -m venv .venv                      # создать
source .venv/bin/activate.fish             # активировать в fish
deactivate                                 # выйти
```

- В bash было бы `source .venv/bin/activate`, но у тебя **fish** —
  нужен именно файл `activate.fish`, иначе ошибка
  `'case' builtin not inside of switch block`.
- Признак активации — `(.venv)` в начале строки приглашения.
- Пакеты ставятся внутрь окружения: `.venv/bin/pip install ...`
  (или `pip install ...`, когда окружение активно) — в систему не лезут.
- `.venv/` обязана быть в `.gitignore`.
- Python в проекте: 3.14.10.

---

## 9. `*args` и аккумулятор

### Звёздочка в параметрах

```python
def show(*args):
    print(args)


show("a.txt")  # ('a.txt',)
show("a.txt", "b.txt")  # ('a.txt', 'b.txt')
show()  # ()
```

- `*args` в объявлении — «прими сколько угодно аргументов».
- Внутри функции `args` — **кортеж** (перебирать и считать `len` можно, менять нельзя).
- В вызове звёздочки нет: `show("a", "b")`, а не `show(*"a", "b")`.
- Если есть обычные параметры, `*args` идёт после них.
- Ноль аргументов — это нормально, цикл просто не выполнится.

### Аккумулятор

Паттерн «суммируй по мере перебора»:

```python
def total(*numbers):
    s = 0
    for n in numbers:
        s += n
    return s
```

Правила, на которых я спотыкался в `merge_stats`:
1. Счётчики заводятся **до** цикла.
2. Внутри цикла работу выполняет **результат вызова** функции,
   а не сама функция: `stats = file_stats(n)`, потом `if stats is None`.
3. `return` — **один раз в конце**, после цикла. `return` внутри цикла
   выкидывает из функции на первой итерации.
4. Прибавлять надо **числа из результата** (`stats["lines"]`),
   а не свои же счётчики (`files`).
5. Возвращается **новый** словарь:
   `return {"files": files, "missing": missing, ...}`.
   В квадратных скобках запятая означает кортеж-ключ, а не список ключей.

### Проверка результата

`print(f(...))` показывает, что реально вернула функция.
Если видишь `None` — значит `return` либо нет, либо он ничего не вернул.

---

## 10. Модули и импорты

Модуль — это просто файл `.py`. Имя модуля = имя файла без `.py`.
`textstats.py` → модуль `textstats`.

### Два способа импорта

```python
import textstats

print(textstats.file_stats("a.txt"))  # через точку

from textstats import file_stats

print(file_stats("a.txt"))  # напрямую
```

- `import textstats` — берём весь модуль, всё через `textstats.`.
- `from textstats import file_stats` — берём только одну функцию.
- Первый способ понятнее: сразу видно, откуда функция.

### Главная ловушка

`import textstats` **выполняет весь файл** сверху донизу один раз.
Если внизу файла стоит `print(...)`, этот print сработает при импорте.

Поэтому код-«программа» (вызовы, print) прячут за:

```python
if __name__ == "__main__":
    print(merge_stats("a.txt", "b.txt"))
```

- Запустил файл напрямую (`python main.py`) → `__name__ == "__main__"` → блок выполнился.
- Импортировал файл (`import main`) → `__name__ == "main"` → блок пропущен.

Функции при этом всё равно доступны — они объявлены до блока.

### Где Python ищет модули

1. Папка, из которой ты запускаешь файл.
2. Стандартная библиотека (`json`, `os`, `pathlib`...).
3. Установленные пакеты (в `.venv`).

Своего `textstats.py` достаточно положить рядом с `main.py`.

### Пакет

Папка с файлом `__init__.py` внутри — это пакет:

```
mypackage/
    __init__.py
    textstats.py
```

Импорт: `from mypackage import textstats`.
Пакеты понадобятся, когда функций станет много.


### Как проверить, что модуль чистый

```bash
python -c "import textstats; print('чисто')"
```

Если после этого что-то напечаталось — значит в модуле остались вызовы на уровне файла.

### `if __name__ == "__main__":`

- При `python main.py` переменная `__name__` равна `"__main__"` — блок выполняется.
- При `import main` из другого файла `__name__` равно `"main"` — блок НЕ выполняется.
- Нужен, когда файл должен работать и как программа, и как модуль.

## 11. ruff — линтер и форматтер

```bash
source .venv/bin/activate.fish     # активировать окружение (fish!)
python -m pip install ruff         # ставим внутрь venv

ruff check .          # найти проблемы
ruff check --fix .    # исправить автоматически то, что можно
ruff format .         # отформатировать (отступы, кавычки, переносы)
ruff format --check . # только проверить, не меняя файлы
```

Что ловит: неиспользуемые импорты (F401), неопределённые имена (F821),
синтаксические проблемы (E9xx). По умолчанию — базовый набор, без
проверки длины строк.

Главное: линтер не запускает код, он его читает.

## 12. pytest — автотесты

```bash
python -m pip install pytest     # в venv
pytest -v                        # запуск, -v подробно
pytest tests/test_file.py::test_name   # один тест
```

Правила:
- файлы: `test_*.py`, функции: `test_*`
- внутри функции обычный `assert`
- одна функция = одна ситуация
- `is None`, а не `== None`

Что показывает при провале: имя теста, строку, что ожидалось и что получилось.

## 13. ООП: классы и объекты

Класс — чертёж объекта. Объект — конкретная штука по чертежу.

```python
class Counter:
    def __init__(self):
        self.value = 0

    def add(self, n):
        self.value += n

    def reset(self):
        self.value = 0

c = Counter()      # создали объект, сам вызвался __init__
c.add(5)           # self = c, n = 5
print(c.value)     # 5
```

- `__init__` — запускается сам при `Counter()`, заводит поля объекта.
- `self` — сам объект, через него доступны поля (`self.value`) и методы.
- В объявлении метода `self` пишется первым, в вызове — не пишется.
- `c.value` — поле (без скобок), `c.add(5)` — метод (со скобками).
- У каждого объекта свои данные: два `Counter()` независимы.
- Строки `type`, `str`, `list` — тоже классы, их методы ты уже использовал (`text.lower()`, `items.append()`).

### Класс с данными при создании

```python
class Dog:
    def __init__(self, name, age=1):
        self.name = name
        self.age = age

dog = Dog("Шарик", 3)   # name="Шарик", age=3
pup = Dog("Рекс")       # age=1 (значение по умолчанию)
```

Метод может проверять условие через обычный `if` и менять поле только если можно.

### Специальные методы (dunder)

`__str__` — что показать при `print(объект)`. Обязан вернуть строку:

```python
def __str__(self):
    return f"{self.owner}: {self.balance}"
```

Вызывать самому не нужно: `print(a)` и `str(a)` сделают это за тебя.

### dataclass

```python
from dataclasses import dataclass

@dataclass
class Item:
    name: str
    price: float
    count: int = 1

    def total(self):
        return self.price * self.count
```

`@dataclass` сам создаёт `__init__`, `__repr__`, `__eq__`. Поля пишутся с типом,
без `self`. Методы можно добавлять как обычно.

### Композиция

Объект может хранить другие объекты (список объектов):

```python
class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def total(self):
        return sum(item.total() for item in self.items)
```

`for item in self.items` перебирает товары, у каждого вызывается его `total()`.

### Наследование

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return f"{self.name}: гав"

class Puppy(Dog):
    pass
```

- `class Dog(Animal):` — `Dog` получает всё от `Animal`, включая `__init__`.
- Свой `speak` в ребёнке заменяет родительский (переопределение).
- `Puppy(Dog)` без своего `__init__`/`speak` берёт их у родителей по цепочке.
- `isinstance(p, Animal)` → `True` для наследника любого уровня.

### super() и переопределение __init__

Если у ребёнка свой `__init__`, родительский сам не вызывается. Его вызывают явно:

```python
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)   # выполнит Animal.__init__ -> self.name
        self.breed = breed       # свои поля добавляются после
```

- `super()` — «родитель этого класса».
- Порядок важен: сначала родительские поля, потом свои.
- Родитель не должен знать про поля наследников: `Animal.speak` не имеет права
  обращаться к `self.breed`, потому что у `Animal` такого поля нет.

### П2, шаг 1: FileStats

Класс сам читает файл в `__init__`, хранит поля `path`, `ok`, `lines`, `words`, `chars`.
`to_dict()` отдаёт словарь для JSON, `__str__` — строку для print.
Файла нет → `try/except FileNotFoundError` → `ok=False` и нули.

### Композиция на практике: StatsReport

```python
class StatsReport:
    def __init__(self):
        self.files = []

    def add(self, path):
        self.files.append(FileStats(path))

    def totals(self):
        total_lines = 0
        missing = 0
        for f in self.files:
            if not f.ok:
                missing += 1
            else:
                total_lines += f.lines
        return {'files': len(self.files), 'missing': missing, 'lines': total_lines, ...}

    def save(self, path="stats.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.totals(), f, ensure_ascii=False, indent=2)
```

- Объект хранит список других объектов, методы ходят по нему циклом.
- `totals()` сначала копит суммы в переменных, потом одним `return` отдаёт словарь.
- `save()` — тот же `json.dump`, что в П1, но данные берёт из `self.totals()`.

### Защита `if __name__ == "__main__"` в проекте

Проверочный код внизу модуля выполняется при импорте — отсюда мусор в выводе.
Оборачиваем весь блок (создание объектов, принты, save) в guard:

```python
if __name__ == "__main__":
    r = StatsReport()
    r.add("a.txt")
    print(r.totals())
```

При импорте `StatsReport` блок молчит, при запуске файла — выполняется.
Порядок важен: сначала `add`, потом `print(totals())`, в конце `save`.

## П2, шаг 4: CLI на классах (P2/cli.py)

```python
def main():
    parser = argparse.ArgumentParser(prog="stats", description="Статистика файлов")
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--out", default="stats.json")
    parser.add_argument("--version", action="version", version="stats 2.0")
    args = parser.parse_args()
    report = StatsReport()
    for p in args.paths:
        report.add(p)
    print(report.totals())
    if args.json:
        report.save(args.out)
```

- `for p in args.paths:` — `p` новая переменная (очередной путь), `args.paths` список путей.
- `report.add(p)` — внутри цикла; `print` и `save` — после цикла, на уровне `for`.

## П2, шаг 5: тесты классов (P2/tests/test_stats.py)

```python
import textstats
from stats import StatsReport

def test_file_stats_counts():
    f = textstats.FileStats("a.txt")
    assert f.ok
    assert f.lines == 4

def test_report_two_files():
    r = StatsReport()
    r.add("a.txt")
    r.add("b.txt")
    assert r.totals() == {"files": 2, "missing": 0, "lines": 6, "words": 7, "chars": 41}
```

Проверяем не функции, а объекты: создали, вызвали методы, сравнили поля/словарь.
5 тестов зелёные, ruff чистый.
