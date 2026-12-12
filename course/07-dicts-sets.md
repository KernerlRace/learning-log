# 07. Словари и множества

**Зачем:** самый частый трюк на собеседовании — заменить вложенный цикл O(n²) на один проход со словарём или
множеством, O(n). Two Sum, Contains Duplicate, Valid Anagram, Group Anagrams из `practice/` решаются именно так.

## Словарь (dict): ключ → значение

```python
age = {"ann": 25, "bob": 31}
age["ann"]               # 25
age["cat"] = 19          # добавить или перезаписать
"bob" in age             # True — проверка КЛЮЧА, за O(1)
del age["bob"]           # удалить
len(age)                 # 2
age["zzz"]               # KeyError: такого ключа нет
age.get("zzz")           # None — без ошибки
age.get("zzz", 0)        # 0 — значение по умолчанию
```

Ключ — что-то **неизменяемое**: число, строка, кортеж. Список ключом быть не может (TypeError: unhashable).

## Почему O(1)

Словарь считает от ключа **хэш** (число) и по нему сразу знает, в какой ячейке лежит значение. Не нужно перебирать
все элементы, как в `x in list`. Подробнее — в [заметке про хэш-таблицу](../notes/algorithms/hash-table.md).

## Обход

```python
for name in age:                    # по ключам
    print(name)
for name, years in age.items():     # пары ключ-значение — используется чаще всего
    print(name, years)
list(age.keys()), list(age.values())
```

С Python 3.7 словарь **помнит порядок добавления**.

## Шаблон 1: подсчёт

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
# {'b': 1, 'a': 3, 'n': 2}
```

То же готовым инструментом:

```python
from collections import Counter
Counter("banana")                  # Counter({'a': 3, 'n': 2, 'b': 1})
Counter("banana").most_common(1)   # [('a', 3)]
Counter("listen") == Counter("silent")   # True — это и есть Valid Anagram
```

На собеседовании сначала покажи, что умеешь руками через `get`, потом можно `Counter`.

## Шаблон 2: группировка

```python
from collections import defaultdict
groups = defaultdict(list)          # если ключа нет, создаёт пустой список сам
for word in ["ab", "c", "de", "f"]:
    groups[len(word)].append(word)
# {2: ['ab', 'de'], 1: ['c', 'f']}
```

Без `defaultdict`: `groups.setdefault(key, []).append(word)` или проверка `if key not in groups`.

## Шаблон 3: «видел ли я это раньше» (Two Sum)

```python
seen = {}                     # значение -> его индекс
for i, x in enumerate(nums):
    if target - x in seen:    # пара нашлась среди уже пройденных
        return [seen[target - x], i]
    seen[x] = i
```

## Множество (set): только уникальные значения

```python
s = {3, 1, 3, 2}          # {1, 2, 3} — повторы исчезли, порядка нет
s.add(5)
s.discard(10)             # удалить, если есть (remove — с ошибкой, если нет)
2 in s                    # O(1)
empty = set()             # {} — это пустой СЛОВАРЬ, не множество!
set([1, 1, 2])            # {1, 2}
len(set(nums)) != len(nums)   # есть ли повторы — Contains Duplicate в одну строку
```

Операции как в математике:

```python
a, b = {1, 2, 3}, {2, 3, 4}
a & b     # {2, 3}       пересечение
a | b     # {1, 2, 3, 4} объединение
a - b     # {1}          разность
```

## Сложность (запомнить)

| Операция | list | dict / set |
|---|---|---|
| `x in ...` | O(n) | O(1) |
| добавить | `append` O(1) | O(1) |
| удалить по значению | O(n) | O(1) |

Цена: словарь и множество занимают больше памяти, O(n) дополнительно. Это обмен память → время, его стоит
проговорить на собеседовании.

## Проверь себя

- Почему `x in set` быстрее, чем `x in list`?
- Что вернёт `d["нет такого"]`, а что `d.get("нет такого")`?
- Чем `{}` отличается от `set()`?
- Почему список не может быть ключом словаря, а кортеж может?
- Как найти дубликат за один проход?

## Упражнения

`python course/07_exercises.py`. После урока можно решать задачи 01–05 в [practice/](../practice).
