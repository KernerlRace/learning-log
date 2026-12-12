# 12. Классы: свои типы, `class Solution`, узлы списка и дерева

**Зачем:** на LeetCode и HackerRank ответ часто пишется внутри `class Solution`, а связный список и дерево
приходят как объекты `ListNode` и `TreeNode`. В наших проектах почти всё — классы: `EventBus`, `Module`, `Event`.

## Класс — чертёж, объект — вещь по чертежу

```python
class Dog:
    def __init__(self, name, age):      # вызывается при создании объекта
        self.name = name                # атрибуты: данные этого конкретного объекта
        self.age = age

    def bark(self):                     # метод: функция, которая работает с объектом
        return f"{self.name}: woof"

rex = Dog("Rex", 3)       # создать объект: Python вызывает __init__(rex, "Rex", 3)
rex.name                  # 'Rex'
rex.bark()                # 'Rex: woof'
rex.age += 1              # атрибуты можно менять
```

## Что такое self

`self` — это **сам объект**, у которого вызвали метод. `rex.bark()` — то же, что `Dog.bark(rex)`. Поэтому
у каждого метода первый параметр `self`, и к своим данным метод обращается через `self.name`. Забыть `self.` —
частая ошибка: `name` без `self.` — это просто локальная переменная, после метода она исчезнет.

## Объект хранит состояние

```python
class Counter:
    def __init__(self):
        self.count = 0

    def tick(self):
        self.count += 1
        return self.count

c = Counter()
c.tick(); c.tick()        # 2 — объект помнит между вызовами, в отличие от функции
```

Задачи вида «спроектируй структуру данных» (MinStack, LRU Cache) — это класс со своим состоянием и методами.

## `__repr__`: как объект выглядит при печати

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

print(Point(1, 2))        # Point(1, 2), а не <__main__.Point object at 0x...>
```

Методы с двумя подчёркиваниями (`__init__`, `__repr__`, `__eq__`, `__len__`) Python вызывает сам в нужный момент.

## `class Solution` на LeetCode

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ...
```

Это просто обёртка: пиши функцию как обычно, только с `self` первым параметром. Вспомогательный метод вызывай как
`self.helper(...)`.

## Связный список

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next            # ссылка на следующий узел или None в конце

head = ListNode(1, ListNode(2, ListNode(3)))     # 1 -> 2 -> 3

node = head
while node:                         # обход: пока не дошли до None
    print(node.val)
    node = node.next
```

Доступа по индексу нет: чтобы дойти до 5-го узла, нужно пройти 4. Зато вставить узел после известного — O(1).

**Разворот списка** — классика, её нужно уметь написать с закрытыми глазами:

```python
def reverse(head):
    prev = None
    while head:
        nxt = head.next        # 1. запомнить, куда идти дальше
        head.next = prev       # 2. развернуть стрелку
        prev = head            # 3. сдвинуть оба указателя
        head = nxt
    return prev
```

Рисуй стрелки на бумаге: задачи на списки решаются рисунком, а не в голове.

**Быстрый и медленный указатели** (урок 09) здесь тоже работают: `slow` идёт на 1, `fast` на 2. Когда `fast`
дошёл до конца, `slow` — в середине. Если они встретились — в списке цикл.

## Узел дерева

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

Как с ним работать — урок 13.

## Проверь себя

- Что такое `self` и почему он первый параметр у каждого метода?
- Чем атрибут `self.count` отличается от локальной переменной `count` внутри метода?
- Почему у связного списка нет `head[3]`?
- Какие три шага внутри цикла разворота списка и в каком порядке?

## Упражнения

`python course/12_exercises.py`
