# 13. Деревья: обход в глубину (DFS) и в ширину (BFS)

**Зачем:** деревья — одна из самых частых тем на собеседованиях в Amazon. Почти каждая задача на дерево — это
один из двух обходов плюс немного логики. В нашем vision agent дерево — это UI Automation: окно, внутри панели,
внутри кнопки.

## Дерево

```
        3
       / \
      9   20
         /  \
        15   7
```

- **Узел** хранит значение и ссылки на детей (`left`, `right` у бинарного дерева).
- **Корень** — верхний узел (3). **Лист** — узел без детей (9, 15, 7).
- **Глубина / высота** — сколько уровней (здесь 3).
- Каждый узел — корень своего **поддерева**. Поэтому деревья так хорошо решаются рекурсией.

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
```

## DFS рекурсией: главный шаблон

«Если я знаю ответ для левого и правого поддерева, как получить ответ для всего дерева?»

```python
def max_depth(node):
    if node is None:                 # базовый случай: пустое дерево
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))

def count(node):
    if node is None:
        return 0
    return 1 + count(node.left) + count(node.right)
```

Почти все задачи: **сначала `if node is None`, потом рекурсия в левое и правое, потом собрать ответ.**

## Три порядка DFS

```python
def inorder(node, out):          # левое, корень, правое
    if node:
        inorder(node.left, out)
        out.append(node.val)
        inorder(node.right, out)
```

- **preorder** (корень, левое, правое) — копировать / сериализовать дерево.
- **inorder** (левое, корень, правое) — у дерева поиска даёт значения **по возрастанию**.
- **postorder** (левое, правое, корень) — когда ответ узла зависит от ответов детей (как `max_depth`).

## Передавать информацию вниз

Иногда узлу нужно знать что-то о пути от корня — передавай это параметром:

```python
def has_path_sum(node, remaining):
    if node is None:
        return False
    remaining -= node.val
    if node.left is None and node.right is None:    # лист
        return remaining == 0
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)
```

## BFS: обход по уровням, очередью

Признак: **«по уровням»**, «ближайший», «самый короткий путь», «вид справа».

```python
from collections import deque

def level_order(root):
    if root is None:
        return []
    levels, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):          # ровно столько, сколько узлов на ЭТОМ уровне
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        levels.append(level)
    return levels                         # [[3], [9, 20], [15, 7]]
```

`for _ in range(len(q))` — ключевой трюк: длина очереди замеряется **до** цикла, поэтому дети следующего уровня
в этот проход не попадут.

## Дерево поиска (BST)

У каждого узла: всё слева **меньше**, всё справа **больше**. Поиск идёт в одну сторону, как бинарный поиск
(урок 14): O(высота). Проверять «является ли деревом поиска» нужно **границами** (min, max), передаваемыми вниз, а
не только сравнением с детьми — это классическая ловушка.

## Сложность

Обход посещает каждый узел один раз: O(n) по времени. Память: DFS — O(высота) на стек вызовов, BFS — O(ширина)
на очередь.

## Проверь себя

- С какой строки начинается почти каждая рекурсивная функция на дереве и почему?
- Какой порядок обхода даёт значения дерева поиска по возрастанию?
- Зачем в BFS `for _ in range(len(q))`?
- Почему для проверки BST мало сравнить узел с его детьми? Нарисуй пример.

## Упражнения

`python course/13_exercises.py`
